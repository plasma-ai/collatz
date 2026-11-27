"""Exact affine coupling, boundary-pool and literal-unit completion checks.

Called by the owning main.py. Inputs are mathematical witnesses in
assets/coupling_words.json and the eight literal controls in cases.json.
The large shadows use a closed tail formula, never stored search output.
"""

from __future__ import annotations

import itertools as it
import json
import math
from collections import Counter, defaultdict
from collections.abc import Sequence
from fractions import Fraction as F

from tools import Checker

from .closure_checks import EVIDENCE, cycle, need, vp


def ordinary(seed: int, length: int) -> tuple[list[int], list[int]]:
    """Return exactly length ordinary odd rows and all endpoint values."""
    word, values = [], [seed]
    for _ in range(length):
        z = 3 * values[-1] + 1
        e = vp(z, 2)
        word.append(e)
        values.append(z >> e)
    return word, values


def forward(
    word: list[int], anchor: int, length: int, m: int = 3, d: int = 1
) -> tuple[list[F], list[F]]:
    """Affine maps at all positions of a prescribed forward arc."""
    slopes, carries = [F(1)], [F(0)]
    for j in range(length):
        scale = 1 << word[(anchor + j) % len(word)]
        slopes.append(m * slopes[-1] / scale)
        carries.append((m * carries[-1] + d) / scale)
    return slopes, carries


def form(
    c: dict[int, int], word: list[int], anchor: int, m: int = 3, d: int = 1
) -> tuple[F, F]:
    """Use each cyclic vertex once in the anchor's forward coordinates."""
    slopes, carries = forward(word, anchor, len(word) - 1, m, d)
    return tuple(
        sum(
            coefficient * values[(i - anchor) % len(word)]
            for i, coefficient in c.items()
        )
        for values in (slopes, carries)
    )


def dot(c: dict[int, int], values: Sequence[int | F]) -> int | F:
    """Evaluate a finite coefficient dictionary."""
    return sum(coefficient * values[i] for i, coefficient in c.items())


def combine(c: dict[int, int], d: dict[int, int], weight: int = 1) -> dict[int, int]:
    """Add integer-weighted cuts, cancelling zero coordinates."""
    result = c.copy()
    for i, coefficient in d.items():
        result[i] = result.get(i, 0) + weight * coefficient
        if result[i] == 0:
            del result[i]
    return result


def support(record: dict) -> dict[int, int]:
    """Validate and recover one balanced simple cut."""
    pos, neg = record['positive'], record['negative']
    need(
        len(pos) == len(neg) and len(set(pos + neg)) == len(pos + neg), 'simple support'
    )
    return dict.fromkeys(pos, 1) | dict.fromkeys(neg, -1)


def histogram(word: list[int], record: dict) -> dict[int, int]:
    """Check both incidences separately, without imposing joint labels."""
    c = support(record)
    for shift in (-1, 0):
        need(
            Counter(word[(i + shift) % len(word)] for i in record['positive'])
            == Counter(word[(i + shift) % len(word)] for i in record['negative']),
            'separate incidence histogram',
        )
    need(record['M'] == 3 * 2 ** (min(word[i] for i in c) + 1), 'histogram modulus')
    return c


def determinant_test(
    c: dict[int, int],
    d: dict[int, int],
    word: list[int],
    values: Sequence[int | F],
    m: int = 3,
    offset: int = 1,
) -> None:
    """Check reanchoring and determinant recurrences at every anchor."""
    size = len(word)
    rho = F(m**size, 2 ** sum(word))
    fc, fd = dot(c, values), dot(d, values)
    cf = [form(c, word, a, m, offset) for a in range(size)]
    df = [form(d, word, a, m, offset) for a in range(size)]
    determinants = []
    for a in range(size):
        ac, bc = cf[a]
        ad, bd = df[a]
        need(ac * values[a] + bc == fc and ad * values[a] + bd == fd, 'anchored values')
        h = ac * fd - ad * fc
        need(h == ac * bd - ad * bc, 'affine determinant')
        following = (a + 1) % size
        gain = F(m, 2 ** word[a])
        need(
            gain * cf[following][0] - ac == (rho - 1) * c.get(a, 0), 'slope recurrence'
        )
        hn = cf[following][0] * fd - df[following][0] * fc
        need(
            gain * hn - h == (rho - 1) * (c.get(a, 0) * fd - d.get(a, 0) * fc),
            'determinant recurrence',
        )
        determinants.append(h)
    independent = any(
        c.get(i, 0) * d.get(j, 0) != c.get(j, 0) * d.get(i, 0)
        for i in range(size)
        for j in range(size)
    )
    if independent and rho != 1:
        need(any(determinants) == bool(fc or fd), 'all-anchor rank equivalence')


def near_repairs(check: Checker, data: dict) -> None:
    """Replay seven retained certificates and the nonzero determinant branch."""
    need(
        len(data['unequal_weight_repairs']) == 4
        and len(data['collective_repairs']) == 3,
        'seven inputs',
    )
    for kind in ('unequal_weight_repairs', 'collective_repairs'):
        for record in data[kind]:
            word, _ = ordinary(record['seed'], record['K'])
            nums, q = cycle(word)
            need(
                sum(word) == record['E'] and q == record['q'],
                'resolved source dimensions',
            )
            values = [F(n, q) for n in nums]
            need(
                min(values) > 1 and len(set(values)) == len(word),
                'distinct positive source',
            )
            need(math.gcd(len(word), sum(word)) == 1, 'coprime period')
            cuts = record.get('cuts', [record])
            weights = record.get('weights', [1])
            combined, coefficients = {}, []
            for item, weight in zip(cuts, weights, strict=True):
                c = histogram(word, item)
                value = dot(c, values)
                need(
                    value.numerator % item['M'] == 0 and 0 < abs(value) < item['M'],
                    'strict congruent cut',
                )
                combined = combine(combined, c, weight)
                coefficients.append(c)
            a, b = form(combined, word, record['anchor'])
            u, v, exponent = record['form']
            need(
                (a, b) == (F(u, 2**exponent), F(v, 2**exponent)),
                'displayed affine coefficients',
            )
            need(a * b >= 0 and (a or b), 'same-sign weighted form')
            need(
                a * values[record['anchor']] + b == dot(combined, values),
                'weighted affine identity',
            )
            if len(coefficients) == 2:
                determinant_test(*coefficients, word, values)
    check.check(
        'seven collective and unequal-weight repairs with all-anchor identities', True
    )


def boundary_profile(
    word: list[int], path: list[int], slopes: list[F], max_size: int
) -> list[int]:
    """Exhaust adjacent levels through exact extremal slopes in every bin."""
    groups = defaultdict(dict)
    count = 0
    for r in range(1, max_size + 1):
        for indices in it.combinations(range(1, len(word)), r):
            past = tuple(sorted(word[i - 1] for i in indices))
            future = tuple(sorted(word[i] for i in indices))
            modulus = 3 * 2 ** (min(future) + 1)
            value, slope = (
                sum(path[i] for i in indices),
                sum(slopes[i] for i in indices),
            )
            level = groups[(r, past, future, modulus)].setdefault(
                value, [slope, slope, 0]
            )
            level[0], level[1], level[2] = (
                min(level[0], slope),
                max(level[1], slope),
                level[2] + 1,
            )
            count += 1
    levels = collided = adjacent = negative = positive = 0
    for key, bins in groups.items():
        modulus = key[-1]
        levels += len(bins)
        for value, (low, high, multiplicity) in bins.items():
            collided += multiplicity > 1
            upper = bins.get(value + modulus)
            if upper is not None:
                adjacent += 1
                negative += upper[0] < high
                positive += upper[1] > low
    return [count, levels, collided, adjacent, negative, positive]


def unit_cut(word: list[int], m: int = 3) -> tuple[dict[int, int], int] | None:
    """A balanced combination of two rows with labels straddling m."""
    low = next((i for i, e in enumerate(word) if 2**e < m), None)
    high = next((i for i, e in enumerate(word) if 2**e > m), None)
    if low is None or high is None:
        return None
    a, b = word[low], word[high]
    left = combine({low: -m}, {(low + 1) % len(word): 2**a})
    right = combine({high: -m}, {(high + 1) % len(word): 2**b})
    result = combine({i: (2**b - m) * v for i, v in left.items()}, right, m - 2**a)
    need(sum(result.values()) == 0, 'unit cut balance')
    return result, 2**b - 2**a


def closed_shadows(check: Checker, record: dict) -> None:
    """Rebuild both long words by their compact exact tail parameters."""
    word, path = ordinary(record['seed'], record['length'])
    slopes, carries = forward(word, 0, len(word))
    need(
        boundary_profile(word, path, slopes, record['max_subset_size'])
        == record['profile'],
        'complete boundary profile',
    )
    eta = 6 / sum(sorted(slopes[1:-1], reverse=True)[:3])
    need(eta == F(4398046511104, 168610433279157), 'finite-pool size bound')
    c, h = histogram(word, record['C']), histogram(word, record['H'])
    need(
        dot(c, path) == 0 and dot(h, path) == 12, 'ordinary zero and neighboring level'
    )
    repaired = combine(h, c, -record['weight'])
    ac, ar = dot(c, slopes), dot(repaired, slopes)
    need(ac > 0 and ar < 0, 'integer weights reverse the slope')
    j, constant = unit_cut(word)
    need(max(j) < len(word) and dot(j, path) == constant == 2, 'local balanced unit')
    for item in record['shadows']:
        r, b = item['tail_ones'], item['last_exponent']
        need(b > max(word) and b > 1, 'unique last label proves primitivity')
        size, total = len(word) + r + 1, sum(word) + r + b
        need(
            (size, total, math.gcd(size, total)) == (item['K'], item['E'], item['gcd']),
            'word dimensions',
        )
        lam = F(3 ** (r + 1), 2 ** (r + b))
        need(lam * slopes[-1] < 1, 'contracting closure')
        x = (lam * (carries[-1] + 1) - F(2, 2**b)) / (1 - lam * slopes[-1])
        need(0 < x - record['seed'] < eta, 'positive-side shadow')
        q = x.denominator
        need(
            q.bit_length() == item['denominator_bits'] and math.gcd(q, 6) == 1,
            'reduced denominator',
        )
        values = [a * x + z for a, z in zip(slopes, carries, strict=True)]
        need(min(values) > 1, 'positive prefix')
        need(
            all((q * v).denominator == 1 and int(q * v) % 2 == 1 for v in values),
            'odd prefix numerators',
        )
        tail_end = F(3**r, 2**r) * (values[-1] + 1) - 1
        need((3 * tail_end + 1) / 2**b == x, 'literal closing row')
        need(
            vp(int(q * (values[-1] + 1)), 2) >= r + 1,
            'every appended row has exponent one',
        )
        fc, fr = dot(c, values), dot(repaired, values)
        need(0 < fc < 12 and 0 < fr < 12, 'strict weighted pair')
        need(fc.numerator % 12 == fr.numerator % 12 == 0, 'two congruences')
        need(ac * fr - ar * fc == 12 * ac, 'positive determinant')
        need(
            dot(j, values) == constant and 0 < constant * fc < 12 * constant,
            'unit completion',
        )
        complement = 12 * dot(j, values) - constant * fc
        need(0 < complement < 12 * constant, 'strict complement')
    need(
        12 * dot(j, path) - constant * dot(c, path) == 12 * constant,
        'zero-input boundary failure',
    )
    check.check(
        'exhaustive simple boundary obstruction and both weighted closed-source repairs',
        True,
    )


def literal_controls(check: Checker, data: dict) -> None:
    """Keep both signs, both multipliers, the unit exception and offset clearings."""
    controls = json.loads((EVIDENCE / 'assets/cases.json').read_text())['controls']
    completions = {row['name']: row for row in data['completions']}
    need(len(controls) == 8 and len(completions) == 3, 'control coverage')
    for record in controls:
        values, m, d = record['values'], record['m'], record['c']
        word = [vp(m * x + d, 2) for x in values]
        need(
            all(
                (m * x + d) // 2 ** word[i] == values[(i + 1) % len(values)]
                for i, x in enumerate(values)
            ),
            'literal integer control',
        )
        pair = unit_cut(word, m)
        if pair is None:
            need(
                record['name'] == 'trivial',
                'only trivial control has no straddling pair',
            )
            continue
        j, constant = pair
        need(dot(j, values) == constant * d, 'literal signed-offset constant')
        if len(values) >= 3:
            c = {0: values[1], 1: -values[0]}
            z = {1: values[2], 2: -values[1]}
            need(
                dot(c, values) == dot(z, values) == 0, 'zero-value determinant controls'
            )
            determinant_test(c, z, word, values, m, d)
        if record['name'] not in completions:
            continue
        item = completions[record['name']]
        need(constant == item['L'], 'completion constant')
        c, modulus = support(item), item['M']
        # This check uses the actual integer clearing, including the coarser
        # residue pair on the three-state word, not a claimed histogram lift.
        need(dot(c, values) % modulus == 0, 'actual collective residue')
        unit = [F(x, d) for x in values]
        f1 = constant * dot(c, unit)
        f2 = modulus * dot(j, unit) - f1
        need(
            [f1, f2] == [F(x) for x in item['unit_values']],
            'resolved normalized witnesses',
        )
        need(
            0 < f1 < constant * modulus and 0 < f2 < constant * modulus,
            'unit strictness',
        )
        for value in (d * f1, d * f2):
            need(
                value.denominator == 1
                and value >= constant * modulus
                and int(value) % (constant * modulus) == 0,
                'clearing loses strictness',
            )
    check.check(
        'eight literal controls, zero determinant branch and three offset completions',
        True,
    )


def run(check: Checker) -> None:
    """Run every new coupling obligation from retained mathematical inputs."""
    data = json.loads((EVIDENCE / 'assets/coupling_words.json').read_text())
    near_repairs(check, data)
    closed_shadows(check, data['boundary'])
    literal_controls(check, data)
