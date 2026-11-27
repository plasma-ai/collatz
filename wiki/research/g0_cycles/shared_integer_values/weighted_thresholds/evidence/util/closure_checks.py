"""Exact checks of context rectangles and coupled closure thresholds.

Called by the owning evidence/main.py. All decisions use integers or Fraction;
no cached output, floating comparison, or Python assert warrants a check.
"""

from __future__ import annotations

import itertools as it
import json
import math
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path

from tools import Checker

EVIDENCE = Path(__file__).resolve().parents[1]
ROOT = EVIDENCE.parents[5]


def need(condition: bool, label: str) -> None:
    """Fail an exact obligation even under optimized Python."""
    if not condition:
        raise ValueError(label)


def vp(value: int, prime: int) -> int:
    """Return the prime valuation of a nonzero integer."""
    value = abs(value)
    need(value != 0, 'valuation requires nonzero input')
    if prime == 2:
        return (value & -value).bit_length() - 1
    result = 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


def core(value: int) -> int:
    """Remove the dyadic and ternary parts of a nonzero integer."""
    return abs(value) // (2 ** vp(value, 2) * 3 ** vp(value, 3))


def carry(word: list[int], multiplier: int = 3) -> int:
    """Unroll a literal-unit exponent block into its integer carry."""
    result = total = 0
    for exponent in word:
        result = multiplier * result + (1 << total)
        total += exponent
    return result


def cycle(word: list[int]) -> tuple[list[int], int]:
    """Reconstruct, check and reduce the positive rational unit cycle."""
    need(bool(word) and all(type(e) is int and e > 0 for e in word), 'word domain')
    denominator = (1 << sum(word)) - 3 ** len(word)
    need(denominator > 0, 'positive forcing contraction')
    first = value = carry(word)
    values = []
    for exponent in word:
        values.append(value)
        value, remainder = divmod(3 * value + denominator, 1 << exponent)
        need(remainder == 0 and value % 2 == 1, 'literal rational odd row')
    need(value == first, 'rational closure')
    divisor = math.gcd(denominator, *values)
    values = [value // divisor for value in values]
    q = denominator // divisor
    need(math.gcd(q, 6) == 1, 'common denominator prime to six')
    return values, q


def primitive(word: list[int]) -> bool:
    """Test every possible proper period of the finite word."""
    return all(
        word != word[:length] * (len(word) // length)
        for length in range(1, len(word))
        if len(word) % length == 0
    )


def agreement(word: list[int], i: int, j: int, backwards: bool = False) -> int:
    """Measure the common cyclic past or future of two positions."""
    count, size = 0, len(word)
    while count < size:
        offset = -count - 1 if backwards else count
        if word[(i + offset) % size] != word[(j + offset) % size]:
            return count
        count += 1
    return count


def rectangles(word: list[int], values: list[int], q: int) -> list[tuple]:
    """Complete binary simple-context rectangles at conservative scale.

    Maximal common windows suffice: lengthening a binary future window
    multiplies 3^f / 2^abs(s-s') by at least 3/2. No cell is discarded.
    """
    need(set(word) <= {1, 2}, 'binary maximal-window enumeration')
    size = len(word)
    fw = [[agreement(word, i, j) for j in range(size)] for i in range(size)]
    bw = [[agreement(word, i, j, True) for j in range(size)] for i in range(size)]
    spread = F(max(values) - min(values), q)
    result = []
    for i, j, k, ell in it.combinations(range(size), 4):
        for (a, c), (b0, d0) in (
            ((i, j), (k, ell)),
            ((i, k), (j, ell)),
            ((i, ell), (j, k)),
        ):
            for b, d in ((b0, d0), (d0, b0)):
                h, f = min(bw[a][b], bw[c][d]), min(fw[a][c], fw[b][d])
                if h <= bw[a][c] or f <= fw[a][b]:
                    continue
                sa = sum(word[(a + t) % size] for t in range(f))
                sb = sum(word[(b + t) % size] for t in range(f))
                if 3 ** (h + f) <= (1 << abs(sa - sb)) * spread:
                    continue
                mismatch = vp(values[a] - values[c], 2) != vp(
                    values[b] - values[d], 2
                ) or vp(values[a] - values[b], 3) != vp(values[c] - values[d], 3)
                result.append(((a, b, c, d), h, f, mismatch))
    return result


def affine(
    word: list[int], multiplier: int = 3, offset: int = 1
) -> list[tuple[int, int, int]]:
    """Return integer prefix coefficients before each literal row."""
    rows, a, b, total = [], 1, 0, 0
    for exponent in word:
        rows.append((a, b, total))
        b = multiplier * b + offset * (1 << total)
        a *= multiplier
        total += exponent
    return rows


def height_phases(word: list[int], multiplier: int = 3) -> list[int]:
    """Find every phase whose nonempty incoming segment gains are below one."""
    rr, tt = 1 << sum(word), multiplier ** len(word)
    need(rr > tt, 'height requires contraction')
    prefixes, value = [], rr
    for exponent in word:
        prefixes.append(value)
        value = (value * multiplier) >> exponent
    need(value == tt, 'exact scaled prefix gains')
    suffix = [0] * len(word)
    smallest = prefixes[-1]
    for i in reversed(range(len(word))):
        smallest = min(smallest, prefixes[i])
        suffix[i] = smallest
    phases, smallest = [], None
    for i, value in enumerate(prefixes):
        if (smallest is None or value < smallest) and (
            i == len(word) - 1 or tt * value < rr * suffix[i + 1]
        ):
            phases.append(i)
        smallest = value if smallest is None else min(smallest, value)
    need(bool(phases), 'at least one homogeneous record phase')
    return phases


def height(word: list[int], multiplier: int = 3, offset: int = 1) -> F:
    """Return the exact closed height bound at a homogeneous record phase."""
    return F(
        offset * len(word) * (1 << sum(word)),
        multiplier * ((1 << sum(word)) - multiplier ** len(word)),
    )


def residue(
    word: list[int],
    phase: int,
    forward: int,
    backward: int,
    multiplier: int = 3,
    offset: int = 1,
) -> tuple[int, int]:
    """Combine outgoing parity and incoming multiplier-power residues by CRT."""
    cc, total, power = 0, 0, 1
    for j in range(forward):
        cc = multiplier * cc + (1 << total)
        total += word[(phase + j) % len(word)]
        power *= multiplier
    modulus2 = 1 << (total + 1)
    r2 = ((1 << total) - offset * cc) * pow(power, -1, modulus2) % modulus2
    modulus3, r3, total = multiplier**backward, 0, 0
    for j in range(1, backward + 1):
        total += word[(phase - j) % len(word)]
        r3 += offset * multiplier ** (j - 1) * pow(1 << total, -1, modulus3)
    r3 %= modulus3
    result = r2 + modulus2 * ((r3 - r2) * pow(modulus2, -1, modulus3) % modulus3)
    return result, modulus2 * modulus3


def least_candidate(low: F, residue_value: int, modulus: int) -> int:
    """Find the first integer in the class at or above the interval bound."""
    return residue_value + modulus * math.ceil((low - residue_value) / modulus)


def transported_scan(word: list[int]) -> tuple[int, int, int]:
    """Check every phase/window; a wide interval contains every residue class."""
    bound = height(word)
    budget = 0
    while 1 << budget < bound:
        budget += 1
    budget += 2
    rows = []
    for phase, (a, b, total) in enumerate(affine(word)):
        low, high = F(a + b, 1 << total), F(a * bound + b, 1 << total)
        width_floor = (a * (bound.numerator - bound.denominator)) // (
            bound.denominator << total
        )
        rows.append((phase, low, high, width_floor))
    examined = narrow = 0
    for depth in range(2, budget + 1):
        for forward in range(1, depth):
            backward = depth - forward
            for phase, low, high, width_floor in rows:
                total = sum(word[(phase + j) % len(word)] for j in range(forward))
                modulus = (1 << (total + 1)) * 3**backward
                examined += 1
                if modulus <= width_floor:
                    continue
                narrow += 1
                r, actual_modulus = residue(word, phase, forward, backward)
                need(modulus == actual_modulus, 'CRT modulus')
                candidate = least_candidate(low, r, modulus)
                need(
                    low <= candidate < high,
                    'every transported interval has a representative',
                )
                need(candidate - modulus < low, 'least representative')
    need(
        examined == len(word) * budget * (budget - 1) // 2,
        'complete phase/window domain',
    )
    return budget, examined, narrow


def coupled(
    word: list[int], multiplier: int = 3, offset: int = 1
) -> tuple[int, list[int], F | None]:
    """Select endpoint candidates and compare their full-prefix pullbacks."""
    phase = height_phases(word, multiplier)[0]
    word = word[phase:] + word[:phase]
    bound = height(word, multiplier, offset)
    h = 1
    while multiplier**h < bound:
        h += 1
    rows = affine(word, multiplier, offset)
    selected, pullbacks, empties = [], [], []
    for phase in (0, len(word) - 1):
        a, b, total = rows[phase]
        low, high = F(a + b, 1 << total), F(a * bound + b, 1 << total)
        r, modulus = residue(word, phase, 1, h, multiplier, offset)
        need(modulus > high - low, 'at most one endpoint candidate')
        candidate = least_candidate(low, r, modulus)
        empties.append(candidate >= high)
        selected.append(candidate)
        pullbacks.append(F(candidate * (1 << total) - b, a))
    if any(empties):
        return h, selected, None
    numerator = multiplier * selected[-1] + offset
    need(numerator % (1 << word[-1]) == 0, 'last edge integral')
    end = numerator >> word[-1]
    need(0 < end < bound and end % 2 == 1, 'last endpoint returns within height')
    need((end - selected[0]) % multiplier**h == 0, 'same incoming residue at return')
    need(end == selected[0], 'last edge joins endpoint candidates')
    return h, selected, pullbacks[-1] - pullbacks[0]


def longest_repeat(word: list[int]) -> int:
    """Find the greatest length of an equal pair of cyclic substrings."""
    doubled, low, high = word + word, 0, len(word)
    while high - low > 1:
        middle = (low + high) // 2
        if len({tuple(doubled[i : i + middle]) for i in range(len(word))}) < len(word):
            low = middle
        else:
            high = middle
    return low


def repeated_block_form(word: list[int]) -> bool:
    """Check every cyclic anchor and admissible A^r B^r decomposition."""
    size = len(word)
    for ell in range(1, size // 4 + 1):
        if size % (2 * ell):
            continue
        count = size // (2 * ell)
        for phase in range(size):
            rotated = word[phase:] + word[:phase]
            a, b = rotated[:ell], rotated[size // 2 : size // 2 + ell]
            if a != b and sum(a) == sum(b) and rotated == a * count + b * count:
                return True
    return False


def check_context(check: Checker, data: dict) -> None:
    """Check the mismatch counterexample, affine repair and open-path control."""
    word = data['mismatch17']['word']
    values, q = cycle(word)
    need(
        primitive(word) and min(values) > q and q == 5077565, 'mismatch witness domain'
    )
    need(
        rectangles(word, values, q) == [((6, 7, 11, 13), 1, 5, False)],
        'unique at-scale rectangle lacks mismatch',
    )
    value = values[6] - values[7] - values[11] + values[13]
    need(
        value == -718725120 and (vp(value, 2), vp(value, 3)) == (13, 1),
        'mismatch witness value',
    )
    need(F(core(value), q) == F(5849, 1015513) < 1, 'nonzero small core')
    rows = affine(word)
    alpha = sum(
        F(sign * rows[i][0], 1 << rows[i][2])
        for i, sign in ((6, 1), (7, -1), (11, -1), (13, 1))
    )
    beta = sum(
        F(sign * rows[i][1], 1 << rows[i][2])
        for i, sign in ((6, 1), (7, -1), (11, -1), (13, 1))
    )
    need(
        (alpha, beta) == (F(-1315845, 524288), F(-1137381, 524288)),
        'positive-path affine nonzero repair',
    )
    lift = [51168412113125023]
    for exponent in word:
        numerator = 3 * lift[-1] + 1
        need(vp(numerator, 2) == exponent, 'open lift exact exponent')
        lift.append(numerator >> exponent)
    need(lift[-1] == 49232669776232095, 'open lift return defect')
    modulus = 2**16 * 3**8
    need(
        all((q * x - y) % modulus == 0 for x, y in zip(lift, values)),
        'open lift residue preservation',
    )
    need(
        sorted(range(17), key=values.__getitem__)
        == sorted(range(17), key=lift.__getitem__),
        'open lift full ranks',
    )
    difference = lift[6] - lift[7] - lift[11] + lift[13]
    need(core(difference) == 5225472403457, 'open lift fails size floor')
    check.check('context mismatch refutation, affine repair, and exact open lift', True)


def check_blocks(check: Checker, data: dict) -> None:
    """Check exact zeros, block exclusions and the finite power-gap reduction."""
    word = data['zero12']['word']
    values, q = cycle(word)
    need(
        primitive(word)
        and q == 1753
        and values[1] + values[7] == values[4] + values[10] == 21036,
        'binary exact zero',
    )
    need(repeated_block_form(word), 'AABB zero witness')
    word = data['complement30']['word']
    values, q = cycle(word)
    need(
        primitive(word) and q == 47903339 and min(values) > q,
        'complement witness domain',
    )
    need(not repeated_block_form(word), 'no repeated-pair representation at any anchor')
    need(values[0] + values[15] == values[3] + values[18] == 12 * q, 'complement zero')
    a, b = [1, 2, 2], [2, 2, 1]
    need((carry(a), carry(b)) == (23, 37), 'literal equal-gain block carries')
    need(
        [(32 - cc) * pow(27, -1, 64) % 64 for cc in (23, 37)] == [43, 33],
        'block residues exclude unit interval',
    )
    counts = []
    for cc in (23, 37):
        low, high = F(1753 * 23, 5), F(1753 * 37, 5)
        r = (32 - 1753 * cc) * pow(27, -1, 64) % 64
        first = least_candidate(low, r, 64)
        counts.append(max(0, math.floor((high - first) / 64) + 1))
    need(counts == [76, 76], 'offset clearing defeats unique block candidate')
    cases = 0
    for ell in range(2, 9):
        for a, b in it.combinations(it.product((1, 2), repeat=ell), 2):
            if sum(a) != sum(b):
                continue
            rr, tt = 1 << sum(a), 3**ell
            ca, cb = carry(list(a)), carry(list(b))
            need(0 < abs(ca - cb) < rr * tt < rr**2 + tt**2, 'carry separation')
            for count in (2, 3, 4):
                full = list(a * count + b * count)
                expected = F(
                    tt**count * ca + rr**count * cb, (rr - tt) * (rr**count + tt**count)
                )
                actual = F(carry(full), (1 << sum(full)) - 3 ** len(full))
                need(
                    expected == actual and actual.denominator > 1,
                    'repeated-block fixed point and nonintegrality',
                )
                cases += 1
    need(cases == 25599, 'complete repeated-block test domain')
    minimum = min(
        F((1 << (ell + 1)) * ((1 << (3**ell).bit_length()) - 3**ell), 3**ell)
        for ell in range(1, 128)
    )
    need(minimum == F(4, 3), 'finite power-gap range')
    need(2**128 > 256**14 and 129**14 < 2 * 128**14, 'power-gap tail induction')
    check.check(
        'exact zero counterexamples, repeated-block exclusion and finite part of compression bound',
        True,
    )


def check_thresholds(check: Checker, data: dict) -> None:
    """Check all three threshold counterexamples and their coupled repairs."""
    expectations = {
        'coarse37': (37, 59, 4, [23, 61], 1),
        'patch306': (306, 485, 11, [31, 41], -1),
        'bridge1277': (1277, 2024, 12, [159487, 850597], 1),
    }
    for name, (
        size,
        total,
        expected_h,
        expected_candidates,
        sign,
    ) in expectations.items():
        word = data[name]['word']
        values, q = cycle(word)
        need(
            (len(word), sum(word)) == (size, total) and primitive(word),
            'threshold witness word',
        )
        need(
            height_phases(word) == [0] and min(values) == values[0] > q > 1,
            'unique record phase and positive nontrivial rational source',
        )
        need(F(values[0], q) < height(word), 'closed height bound')
        h, candidates, delta = coupled(word)
        need(
            h == expected_h and candidates == expected_candidates and delta is not None,
            'coupled endpoint candidates',
        )
        need((delta > 0) - (delta < 0) == sign, 'both signs of endpoint discrepancy')
    word = data['coarse37']['word']
    bound = height(word)
    for forward in range(1, 38):
        r, _ = residue(word, 0, forward, 0)
        need(r <= 27 < bound, 'one-period forward overflow fails')
    r, modulus = residue(word, 0, 2, 2)
    need(
        (r, modulus) == (59, 144) and r >= bound,
        'two-incidence repair of coarse height',
    )
    word = data['patch306']['word']
    bound = height(word)
    for forward in range(1, 31):
        for backward in range(1, 31):
            r, modulus = residue(word, 0, forward, backward)
            need(
                r == 31 % modulus and r < bound,
                '900 short windows retain the ordinary anchor',
            )
    need(
        residue(word, 0, 30, 30) == (31, 905518775176123833957482496),
        'large two-sided residue cell',
    )
    values, q = cycle(word)
    need(
        q.bit_length() == 476 and longest_repeat(word) == 17,
        'patch size and longest repeat',
    )
    need(
        all(core(a - b) > q for a, b in it.combinations(values, 2)),
        'all 46665 pairs survive the integer floor test',
    )
    spread = F(max(values) - min(values), q)
    eligible = [
        (h, f) for h in range(1, 18) for f in range(1, 18) if 3 ** (h + f) > spread
    ]
    need(eligible == [(17, 17)], 'only possible conservative window size')
    graph = defaultdict(set)
    for phase in range(len(word)):
        past = tuple(word[(phase - j) % len(word)] for j in range(1, 18))
        future = tuple(word[(phase + j) % len(word)] for j in range(17))
        graph[past].add(future)
    need(
        all(len(a & b) < 2 for a, b in it.combinations(graph.values(), 2)),
        'no simple context C4 at eligible size',
    )
    a, b, total = affine(word)[30]
    low, high = F(a + b, 1 << total), F(a * bound + b, 1 << total)
    r, modulus = residue(word, 30, 1, 14)
    candidate = least_candidate(low, r, modulus)
    need(
        candidate == 9569015 and candidate >= high,
        'transported interval repairs short-window counterexample',
    )
    word = data['bridge1277']['word']
    need(
        transported_scan(word) == (20, 242630, 3558),
        'complete independent transported-threshold refutation',
    )
    values, q = cycle(word)
    repeat = longest_repeat(word)
    need(
        repeat == 28 and 3 ** (2 * repeat) < F(max(values) - min(values), q),
        'high bridge outside conservative rectangle class',
    )
    for key, reverse in (('ordinary_future', False), ('ordinary_ancestors', True)):
        path = data['bridge1277'][key]
        need(
            path[0] == 159487 and len(path) == (101 if reverse else 32),
            'ordinary path input domain',
        )
        actual = []
        for x, y in it.pairwise(path):
            if reverse:
                x, y = y, x
            exponent = vp(3 * x + 1, 2)
            need((3 * x + 1) >> exponent == y, 'ordinary patch row')
            actual.append(exponent)
        need(
            actual[::-1] == word[-100:] if reverse else actual == word[:31],
            'patch exponents equal bridge endpoints',
        )
    check.check(
        'coarse, local and independent-phase supplier counterexamples; coupled repairs',
        True,
    )


def check_controls_and_fixtures(check: Checker) -> None:
    """Recheck all literal controls and four retained hard rational words."""
    data = json.loads((EVIDENCE / 'assets/cases.json').read_text())
    need(len(data['controls']) == 8, 'all literal controls')
    for control in data['controls']:
        values, m, c = control['values'], control['m'], control['c']
        word = []
        for i, x in enumerate(values):
            exponent = vp(m * x + c, 2)
            need(
                (m * x + c) >> exponent == values[(i + 1) % len(values)],
                'control shared integer row',
            )
            word.append(exponent)
        if c < 0:
            need(
                (1 << sum(word)) < m ** len(word),
                'negative controls are not positive-forcing contractions',
            )
            continue
        phases = height_phases(word, m)
        bound = height(word, m, c)
        for phase in phases:
            for f in range(1, len(word) + 2):
                for h in range(1, len(word) + 2):
                    r, modulus = residue(word, phase, f, h, m, c)
                    need(
                        (values[phase] - r) % modulus == 0
                        and r <= values[phase] < bound,
                        'integer control retains both incidences and height',
                    )
        _, _, delta = coupled(word, m, c)
        need(delta == 0, 'integer control coupled consistency')
    small = data['witnesses'][0]['word']
    large = json.loads(
        (EVIDENCE.parent.parent / data['witnesses'][1]['word_path']).read_text()
    )
    far_data = json.loads(
        (
            ROOT
            / 'wiki/research/g0_cycles/integer_cycle_divisibility/evidence/assets/spacing_controls.json'
        ).read_text()
    )
    bits = list(map(int, far_data['far_all_pairs']['word']))
    ones = [i for i, bit in enumerate(bits) if bit]
    far = [
        (ones[(i + 1) % len(ones)] - ones[i]) % len(bits) or len(bits)
        for i in range(len(ones))
    ]
    z = json.loads(
        (
            ROOT
            / 'wiki/theory/g0_cycles/L1057_uniform_weighted_pair_certificate/evidence/assets/word.json'
        ).read_text()
    )
    for i, j in ((155, 147), (149, 145), (185, 135), (154, 183), (184, 173)):
        z[i], z[j] = z[j], z[i]
    for word, phase, h, expected_r, expected_record in (
        (small, 12, 4, 199, True),
        (far, 13, 5, 811, False),
        (z, 169, 10, 169795, True),
        (large, 0, 17, 416953079, True),
    ):
        values, q = cycle(word)
        need(phase in height_phases(word), 'specified homogeneous record phase')
        r, modulus = residue(word, phase, 1, h)
        need(
            r == expected_r and r >= height(word),
            'small two-sided certificate for retained hard fixture',
        )
        need(
            (values[phase] - q * r) % modulus == 0,
            'rational residue formula matches actual shared value',
        )
        need(coupled(word)[2] is None, 'empty endpoint interval on hard fixture')
        total = sum(word)
        tt, power = 3 ** len(word), 1
        record = True
        for _ell in range(1, len(word)):
            power *= 3
            if (power << total) >= (tt << power.bit_length()):
                record = False
                break
        need(record == expected_record, 'all proper-length contraction comparison')
        if len(word) == 17:
            ordered = sorted(values)
            products = [d * c - b * a for a, b, c, d in it.combinations(ordered, 4)]
            need(
                len(products) == 2380
                and all(core(value) >= q * q for value in products),
                'full small rank-separated quadratic family fails',
            )
            quad = (0, 3, 10, 9)
            need(
                values[0] - values[3] - values[10] + values[9] != 0,
                'nonzero form needing more than the affine sign test',
            )
            for anchor in range(len(word)):
                rows = affine(word[anchor:] + word[:anchor])
                alpha = beta = F(0)
                for index, sign in zip(quad, (1, -1, -1, 1)):
                    a, b, exponent_sum = rows[(index - anchor) % len(word)]
                    alpha += F(sign * a, 1 << exponent_sum)
                    beta += F(sign * b, 1 << exponent_sum)
                need(alpha * beta < 0, 'positive zero root at every cyclic anchor')
        if len(word) == 15601:
            positive, negative = (8, 9, 15598), (0, 1, 15600)
            matching = tuple(
                max(
                    min(
                        vp(values[a] - values[b], prime) for a, b in zip(positive, perm)
                    )
                    for perm in it.permutations(negative)
                )
                for prime in (2, 3)
            )
            combination = sum(values[i] for i in positive) - sum(
                values[i] for i in negative
            )
            need(
                matching == (3, 2)
                and (vp(combination, 2), vp(combination, 3)) == (18, 4),
                'pair matching misses collective tuple carries',
            )
    check.check('all literal controls and four retained hard fixtures', True)


def run(check: Checker) -> None:
    """Run the complete retained closure-threshold evidence domain."""
    data = json.loads((EVIDENCE / 'assets/closure_words.json').read_text())
    need(
        set(data)
        == {
            'mismatch17',
            'zero12',
            'complement30',
            'coarse37',
            'patch306',
            'bridge1277',
        },
        'closure witness coverage',
    )
    check_context(check, data)
    check_blocks(check, data)
    check_thresholds(check, data)
    check_controls_and_fixtures(check)
