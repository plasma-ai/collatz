"""Exact finite evidence for the weighted-threshold construction.

From the repository root:
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/main.py

Checks the retained separated tuples, primitive word reconstruction, every
proper-length record comparison, all ranks and exact integer lift rows,
residue correlations with real windows, return corrections, fixed-transport
failures, semigroup constructions, centre masking, switch triples, paired
histories, crossing-only failures, local carry lifts, the bounded offset
graph, context mismatch and zero witnesses, equal-gain block tests, and the
complete transported-threshold counterexample with coupled endpoint repairs.
It also checks collective cuts, amplified residues, integral-root prefix
rigidity, a closed 3242308-point affine antichain, and exact continuation of
10236 freshly selected cuts. It checks seven coupling repairs, exhaustive
simple boundary bins, two compact long shadows and literal-unit completions.
Inputs are assets/cases.json, assets/closure_words.json,
assets/affine_words.json, assets/coupling_words.json, the declared sibling
adaptive_arity/evidence/assets/word.json, and the existing L1105 and Z306
fixture inputs identified in the evidence page. Integer and
Fraction arithmetic decide all mathematical inequalities; displayed switch
qualities are descriptive floating logarithms. Runtime is normally under
four minutes, memory below 2 GiB. No finite check proves a universal supplier
or verifies the published Rhin proposition used by the block compression.
"""

from __future__ import annotations

import itertools
import json
import math
from fractions import Fraction as F
from pathlib import Path

from util.affine_checks import run as check_affine_roots
from util.closure_checks import run as check_closure_thresholds
from util.coupling_checks import run as check_cut_coupling

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
SHARED = HERE.parent.parent


def require(condition: bool, message: str) -> None:
    """Fail an exact obligation, including under optimized Python."""
    if not condition:
        raise ValueError(message)


def valuation(value: int, prime: int) -> int:
    """Return the valuation of a nonzero integer at the given prime."""
    if not value:
        raise ValueError('zero valuation')
    value = abs(value)
    if prime == 2:
        return (value & -value).bit_length() - 1
    result = 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


def core(value: int) -> int:
    """Remove every factor of two and three from a nonzero integer."""
    value = abs(value)
    value >>= valuation(value, 2)
    while value % 3 == 0:
        value //= 3
    return value


def bezout(a: int, b: int) -> tuple[int, int, int]:
    """Return the positive gcd and two integer Bezout coefficients."""
    r0, r1, s0, s1, t0, t1 = a, b, 1, 0, 0, 1
    while r1:
        quotient = r0 // r1
        r0, r1 = r1, r0 - quotient * r1
        s0, s1 = s1, s0 - quotient * s1
        t0, t1 = t1, t0 - quotient * t1
    return r0, s0, t0


def positive_representation(
    generators: list[int], target: int | None = None
) -> tuple[int, list[int], int]:
    """Construct a smooth target using the explicit conductor argument."""
    require(bool(generators) and min(generators) > 0, 'positive generators')
    divisor, coefficients = generators[0], [1]
    for item in generators[1:]:
        divisor, u, v = bezout(divisor, item)
        coefficients = [u * c for c in coefficients] + [v]
    scaled = [g // divisor for g in generators]
    require(sum(a * b for a, b in zip(coefficients, scaled)) == 1, 'Bezout')
    modulus = scaled[0]
    bound = (modulus - 1) * sum(scaled[1:])
    steps = 0
    if target is None:
        t = 1 << max(1, bound.bit_length())
    else:
        require(target > 0 and target % divisor == 0, 'target in gcd module')
        t = target // divisor
        while t < bound:
            t *= 3
            steps += 1
    weights = [0] + [(t * c) % modulus for c in coefficients[1:]]
    remainder = t - sum(a * b for a, b in zip(weights, scaled))
    require(remainder >= 0 and remainder % modulus == 0, 'conductor remainder')
    weights[0] = remainder // modulus
    value = divisor * t
    require(sum(a * b for a, b in zip(weights, generators)) == value, 'sum')
    return value, weights, steps


def word_cycle(word: list[int]) -> tuple[list[int], int]:
    """Reconstruct and reduce a positive rational unit cycle exactly."""
    require(bool(word) and all(type(e) is int and e >= 1 for e in word), 'word')
    numerator, total = 0, 0
    for e in word:
        numerator = 3 * numerator + (1 << total)
        total += e
    denominator = (1 << total) - 3 ** len(word)
    require(denominator > 0, 'positive cycle denominator')
    values, value = [], numerator
    for e in word:
        values.append(value)
        value, remainder = divmod(3 * value + denominator, 1 << e)
        require(remainder == 0 and value % 2 == 1, 'exact odd row')
    require(value == numerator, 'closure')
    divisor = math.gcd(denominator, *values)
    values = [v // divisor for v in values]
    q = denominator // divisor
    require(math.gcd(*values) == 1 and math.gcd(q, 6) == 1, 'primitive unit')
    require(all(math.gcd(v, q) == 1 for v in values), 'common denominator')
    return values, q


def prefixes(word: list[int]) -> tuple[list[int], list[int], list[int]]:
    """Return the integer slope numerators, offsets and binary exponents."""
    powers, offsets, totals = [1], [0], [0]
    for e in word:
        powers.append(3 * powers[-1])
        offsets.append(3 * offsets[-1] + (1 << totals[-1]))
        totals.append(totals[-1] + e)
    return powers, offsets, totals


def chamber(
    values: list[int],
    q: int,
    powers: list[int],
    offsets: list[int],
    totals: list[int],
) -> tuple[F, F | None, list[int]]:
    """Intersect every adjacent rank comparison and the positivity bounds."""
    order = sorted(range(len(values)), key=values.__getitem__)
    lower, upper = F(1), None
    for i in order:
        lower = max(lower, F((1 << totals[i]) - offsets[i], powers[i]))
    for i, j in itertools.pairwise(order):
        slope = (powers[j] << totals[i]) - (powers[i] << totals[j])
        offset = (offsets[j] << totals[i]) - (offsets[i] << totals[j])
        require(slope != 0, 'distinct prefix slopes')
        bound = F(-offset, slope)
        if slope > 0:
            lower = max(lower, bound)
        else:
            upper = bound if upper is None else min(upper, bound)
    require(lower < F(values[0], q), 'cycle in rank chamber')
    require(upper is None or F(values[0], q) < upper, 'chamber upper bound')
    return lower, upper, order


def tuple_buckets(
    values: list[int], ids: list[int], a: int, modulus: int
) -> tuple[dict[int, list[int]], list[int]]:
    """Enumerate all distinct index tuples in the specified residue buckets."""
    buckets: dict[int, list[int]] = {}
    sums = []
    for indices in itertools.combinations(ids, a):
        value = sum(values[i] for i in indices)
        sums.append(value)
        buckets.setdefault(value % modulus, []).append(value)
    return buckets, sums


def convolution(
    values: list[int], q: int, order: list[int], case: dict
) -> tuple[list[int], int]:
    """Check the complete finite residue correlation and its real window."""
    a, cut, width, modulus = (case[k] for k in ('arity', 'cut', 'width', 'M'))
    low, ls = tuple_buckets(values, order[:cut], a, modulus)
    high, hs = tuple_buckets(values, order[cut:width], a, modulus)
    gaps = [
        h - low_sum for r, hh in high.items() for h in hh for low_sum in low.get(r, ())
    ]
    require(all(g > 0 and g % modulus == 0 for g in gaps), 'separated congruence')
    require([len(ls), len(hs)] == case['tuple_counts'], 'exact tuple coverage')
    require([len(low), len(high)] == case['support_counts'], 'residue supports')
    main = F(len(ls) * len(hs), modulus)
    e_low = modulus * sum(len(v) ** 2 for v in low.values()) - len(ls) ** 2
    e_high = modulus * sum(len(v) ** 2 for v in high.values()) - len(hs) ** 2
    error2 = F(e_low * e_high, modulus**2)
    require((len(gaps) - main) ** 2 <= error2, 'Fourier Cauchy bound')
    require(main**2 < error2, 'generic bound insufficient')
    require(len(low) + len(high) < modulus, 'pigeonhole density insufficient')
    return gaps, sum(g < q * modulus for g in gaps)


def transport(values: list[int], word: list[int], q: int, case: dict) -> None:
    """Check affine transport and the first failures of mass and rank cones."""
    plus, minus = case['plus'], case['minus']
    coeff = dict.fromkeys(plus, 1) | dict.fromkeys(minus, -1)
    original = sum(values[i] for i in plus) - sum(values[i] for i in minus)
    order = sorted(range(len(values)), key=values.__getitem__)
    constant, first_mass, first_order, first_tail = 0, None, None, None
    for phase in range(min(len(values), 20)):
        mass = sum(coeff.values())
        positive = [i for i, c in coeff.items() if c > 0]
        negative = [i for i, c in coeff.items() if c < 0]
        separated = min(values[i] for i in positive) > max(values[i] for i in negative)
        tail, smallest = 0, 0
        for i in reversed(order):
            tail += coeff.get(i, 0)
            smallest = min(smallest, tail)
        if mass and first_mass is None:
            first_mass = phase
        if not separated and first_order is None:
            first_order = phase
        if smallest < 0 and first_tail is None:
            first_tail = phase
        value = sum(c * values[i] for i, c in coeff.items()) + constant * q
        require(value == 3**phase * original, 'affine coefficient transport')
        constant = 3 * constant - mass
        coeff = {(i + 1) % len(values): c * (1 << word[i]) for i, c in coeff.items()}
    require(first_mass == case['first_mass_loss'], 'first mass failure')
    require(first_order == case['first_order_loss'], 'first order failure')
    require(first_tail == case['first_tail_loss'], 'first tail failure')


def check_witness(check: Checker, case: dict) -> tuple[list[int], list[int], int]:
    """Check a complete source, its detector and its ordinary integer lift."""
    word = case.get('word')
    if word is None:
        word = json.loads((SHARED / case['word_path']).read_text())
    values, q = word_cycle(word)
    k, e = len(word), sum(word)
    require((k, e) == (case['K'], case['E']), 'word dimensions')
    require(len(set(values)) == k and min(values) > q, 'primitive distinct cycle')
    require(math.gcd(k, e) == 1 and q.bit_length() == case['q_bits'], 'dimensions')
    require('q' not in case or q == case['q'], 'small denominator pin')
    powers, offsets, totals = prefixes(word)
    lower, upper, order = chamber(values, q, powers, offsets, totals)
    require(upper is None, 'unbounded rank chamber')
    best, previous = None, None
    for length in range(1, k):
        p = powers[length]
        s = p.bit_length()
        require((powers[k] << s) > (p << e), 'strict upper record')
        if best is None or (best[0] << s) < (p << best[1]):
            best, previous = (p, s), [length, s]
    require(previous == case['previous_record'], 'previous record coverage')
    plus, minus = case['plus'], case['minus']
    rank = {i: j for j, i in enumerate(order)}
    require([rank[i] for i in plus] == case['plus_ranks'], 'positive ranks')
    require([rank[i] for i in minus] == case['minus_ranks'], 'negative ranks')
    require(min(values[i] for i in plus) > max(values[i] for i in minus), 'cut')
    value = sum(values[i] for i in plus) - sum(values[i] for i in minus)
    require(
        (valuation(value, 2), valuation(value, 3)) == (case['v2'], case['v3']),
        'valuations',
    )
    lo, hi = map(F, case['core_interval'])
    require(lo < F(core(value), q) < hi < 1, 'strict detector')
    histories = []
    for i, j in zip(plus, minus):
        length, exponent_sum, backward = 0, 0, 0
        while word[(i + length) % k] == word[(j + length) % k]:
            exponent_sum += word[(i + length) % k]
            length += 1
            require(length < k, 'distinct forward histories')
        while word[(i - backward - 1) % k] == word[(j - backward - 1) % k]:
            backward += 1
            require(backward < k, 'distinct backward histories')
        v2, v3 = (
            valuation(values[i] - values[j], 2),
            valuation(values[i] - values[j], 3),
        )
        require(
            v2 == exponent_sum + min(word[(i + length) % k], word[(j + length) % k]),
            'exact forward-history valuation',
        )
        require(v3 >= backward, 'backward-history divisibility')
        histories.append((length, exponent_sum, backward, v2, v3))
    expected_histories = (
        [(5, 6, 0, 7, 0), (5, 6, 1, 7, 1)]
        if case['name'] == 'small'
        else [(3, 3, 0, 4, 2), (2, 2, 1, 3, 3), (0, 0, 2, 3, 2)]
    )
    require(histories == expected_histories, 'paired-history table')
    gaps, count = convolution(values, q, order, case)
    require(len(gaps) == count == 1 and gaps[0] == value, 'unique window witness')
    transport(values, word, q, case)
    ids = order[: case['width']]
    generators = [values[ids[-1]] - values[i] for i in ids[:-1]]
    repaired, weights, steps = positive_representation(generators, value)
    require(
        repaired == value * 3**steps and core(repaired) == core(value), 'repair core'
    )
    require(steps == case['repair_powers_three'], 'repair waiting time')
    require(
        max(weights).bit_length() == case['repair_coefficient_bits'], 'repair weights'
    )
    check.check(f'{case["name"]}: source, records, tuple, transport, semigroup', True)

    modulus = case['M']
    r, s = valuation(modulus, 2), valuation(modulus, 3)
    cylinder = (1 << (e + r + 1)) * 3**s
    root = values[0] * pow(q, -1, cylinder) % cylinder
    threshold = max(lower, F(values[0], q))
    first = root + cylinder * ((threshold - root) // cylinder + 1)
    lifted, x = [], first
    for exponent in word:
        lifted.append(x)
        require(x > 1 and valuation(3 * x + 1, 2) == exponent, 'integer lift row')
        x = (3 * x + 1) >> exponent
    require(x < first, 'nonclosure')
    require(
        all(lifted[i] < lifted[j] for i, j in itertools.pairwise(order)), 'all ranks'
    )
    require(
        all(
            (x > lifted[i]) == (first > lifted[i]) and x != lifted[i]
            for i in range(1, k)
        ),
        'closing rank gap',
    )
    require(
        all((q * v - n) % modulus == 0 for v, n in zip(lifted, values)), 'all residues'
    )
    lifted_gaps, count = convolution(lifted, 1, order, case)
    require(len(lifted_gaps) == 1 and count == 0, 'same collision, failed real window')
    require(
        (lifted_gaps[0] // modulus).bit_length() == case['lift_gap_quotient_bits'],
        'lift size',
    )
    alpha = sum((F(powers[i], 1 << totals[i]) for i in plus), F(0))
    alpha -= sum((F(powers[i], 1 << totals[i]) for i in minus), F(0))
    rho = F(powers[k], 1 << e)
    corrected = F(value, q)
    require(alpha > 0 and corrected.denominator > 1, 'correction not integer')
    require(
        lifted_gaps[0] == corrected + alpha * (first - x) / (1 - rho),
        'return correction',
    )
    j, remainder = divmod(q * first - values[0], cylinder)
    require(j > 0 and remainder == 0, 'positive closure index')
    require(
        first - x == ((1 << e) - powers[k]) // q * (1 << (r + 1)) * 3**s * j,
        'quantized return defect',
    )
    weights_cut = [1 if v % 4 == 1 else -1 for v in lifted]
    row_terms = [a * (3 * v + 1) for a, v in zip(weights_cut, lifted)]
    defect = weights_cut[-1] * (1 << word[-1]) * (x - first)
    lhs, rhs, includes_start = 0, 0, False
    for i in order:
        prev = (i - 1) % k
        lhs += row_terms[i] - weights_cut[prev] * (1 << word[prev]) * lifted[i]
        rhs += row_terms[i] - row_terms[prev]
        includes_start |= i == 0
        require(lhs - rhs == defect * includes_start, 'weighted cut boundary')
    if case['name'] == 'small':
        require(
            (first, x, lifted_gaps[0])
            == (case['lift_start'], case['lift_end'], case['lift_gap']),
            'exact lift pin',
        )
        require(value == case['corrected_numerator'], 'corrected numerator pin')
    check.check(
        f'{case["name"]}: all integer lift rows, ranks, windows and defects', True
    )
    return values, word, q


def prime_factors(value: int) -> set[int]:
    """Factor the small positive integers appearing in the control triples."""
    value = abs(value)
    result, prime = set(), 2
    while prime * prime <= value:
        if value % prime == 0:
            result.add(prime)
            while value % prime == 0:
                value //= prime
        prime = 3 if prime == 2 else prime + 2
    if value > 1:
        result.add(value)
    return result


def switches(values: list[int], word: list[int], m: int, c: int) -> list[float]:
    """Check every signed switch equation and return descriptive abc qualities."""
    starts = [i for i in range(len(word)) if word[i - 1] != word[i]]
    if not starts:
        return []
    runs = []
    for index, i in enumerate(starts):
        end = starts[(index + 1) % len(starts)]
        length = (end - i) % len(word)
        b = word[i]
        coordinate = ((1 << b) - m) * values[i] - c
        free, rem = divmod(coordinate, 1 << (b * length))
        require(rem == 0, 'run divisibility')
        require(((1 << b) - m) * values[end] - c == m**length * free, 'run endpoint')
        runs.append((b, length, free))
    qualities = []
    for index, (b, length, free) in enumerate(runs):
        a, previous_length, previous_free = runs[index - 1]
        x = ((1 << b) - m) * m**previous_length * previous_free
        y = -((1 << a) - m) * (1 << (b * length)) * free
        z = c * ((1 << a) - (1 << b))
        require(x + y == z and x * y * z != 0, 'switch unit equation')
        divisor = math.gcd(x, y, z)
        triple = [abs(v // divisor) for v in (x, y, z)]
        require(2 * max(triple) == sum(triple), 'positive abc triple')
        require(
            all(math.gcd(a, b) == 1 for a, b in itertools.combinations(triple, 2)),
            'primitive abc',
        )
        radical = math.prod(set().union(*(prime_factors(v) for v in triple)))
        qualities.append(math.log(max(triple)) / math.log(radical))
    return qualities


def check_small(
    check: Checker, controls: list[dict], small: tuple[list[int], list[int], int]
) -> None:
    """Check literal controls, every cut, semigroup minima and centre masking."""
    items = []
    for case in controls:
        values, m, c = case['values'], case['m'], case['c']
        require(
            all(type(n) is int and n > 0 and n % 2 for n in values), 'control vertices'
        )
        word = [valuation(m * n + c, 2) for n in values]
        require(
            all(
                (m * n + c) >> word[i] == values[(i + 1) % len(values)]
                for i, n in enumerate(values)
            ),
            'literal control closure',
        )
        items.append((case['name'], m, c, values, word))
    values, word, q = small
    items.append(('small', 3, q, values, word))
    mask_expected = {
        'offset5_17': (5077565, 145, 5077565, 0),
        'offset5_3': (5, 5, 5, 0),
        'offset59': (295, 5, 5, 115),
        'small': (5077565, 61, 1, 3388086),
    }
    quality_expected = {
        'minus5': (0.61315, 0.77371),
        'minus17': (0.47506, 0.89152),
        'five13': (0.67018, 1.01290),
        'five17': (0.66935, 0.85760),
        'offset5_17': (0.44746, 0.76650),
        'offset5_3': (0.77371, 1.22630),
        'offset59': (0.36888, 0.45206),
        'small': (0.36943, 0.41354),
    }
    for name, m, c, values, word in items:
        if len(values) == 1:
            continue
        ordered = sorted(values)
        g = math.gcd(*values)
        h = math.gcd(*(v - values[0] for v in values[1:]))
        for cut in range(1, len(values)):
            differences = [a - b for a in ordered[cut:] for b in ordered[:cut]]
            balanced, _, _ = positive_representation(differences)
            unbalanced, _, _ = positive_representation(differences + ordered[cut:])
            require(
                core(balanced) == core(h) and core(unbalanced) == core(g), 'cut minima'
            )
        lam = [1 if n % 4 == 1 else -1 for n in values]
        prefixes_signed, lhs = [], 0
        for i in sorted(range(len(values)), key=values.__getitem__)[:-1]:
            lhs += (
                lam[i] * (m * values[i] + c)
                - lam[i - 1] * (1 << word[i - 1]) * values[i]
            )
            rhs = sum(
                lam[j]
                * (m * values[j] + c)
                * (
                    int(values[j] <= values[i])
                    - int(values[(j + 1) % len(values)] <= values[i])
                )
                for j in range(len(values))
            )
            require(lhs == rhs, 'closed weighted cut')
            prefixes_signed.append(lhs)
        expected_negative = m == 3 and c > 0 and c % 4 == 1 and min(values) > c
        require(
            all(v < 0 if expected_negative else v > 0 for v in prefixes_signed),
            'prefix signs',
        )
        qualities = switches(values, word, m, c)
        lo, hi = quality_expected[name]
        require(
            abs(min(qualities) - lo) < 0.00001 and abs(max(qualities) - hi) < 0.00001,
            'switch quality table',
        )
        if m == 3 and c > 0:
            d = (1 << sum(word)) - 3 ** len(word)
            centre = math.lcm(*(abs((1 << a) - 3) for a in word))
            total, prefix = 0, 0
            for i, a in enumerate(word):
                coefficient = centre // ((1 << word[i - 1]) - 3) - centre // (
                    (1 << a) - 3
                )
                total += 3 ** (len(word) - i) * (1 << prefix) * coefficient
                prefix += a
            require(
                total
                == d
                // c
                * (centre * values[0] - c * (centre // ((1 << word[-1]) - 3))),
                'turning identity',
            )
            require(
                math.gcd(d, total) == d // c * math.gcd(c, centre), 'denominator mask'
            )
            require(
                (d, centre, math.gcd(d, total), total % d) == mask_expected[name],
                'mask table',
            )
        check.check(f'{name}: controls, all cuts, semigroups, switches and mask', True)


def local_carries(check: Checker, small: tuple[list[int], list[int], int]) -> None:
    """Construct ordinary integer paths with enhanced tuple carry precision."""
    _, word, _ = small
    powers, offsets, totals = prefixes(word)
    plus, minus = [16, 3], [11, 13]
    slope = sum((F(powers[i], 1 << totals[i]) for i in plus), F(0))
    slope -= sum((F(powers[i], 1 << totals[i]) for i in minus), F(0))
    offset = sum((F(offsets[i], 1 << totals[i]) for i in plus), F(0))
    offset -= sum((F(offsets[i], 1 << totals[i]) for i in minus), F(0))
    den = math.lcm(slope.denominator, offset.denominator)
    a, b = int(den * slope), int(den * offset)
    require(a % 2 == 1, 'odd tuple slope')
    for r, expected_v, expected_core in [
        (40, 40, 1374126385),
        (80, 81, 707974451),
        (160, 161, 670194137),
    ]:
        modulus = den * (1 << r)
        first = (-b * pow(a, -1, modulus)) % modulus + 10 * modulus
        vals, x = [], first
        for e in word:
            vals.append(x)
            require(valuation(3 * x + 1, 2) == e, 'local carry word')
            x = (3 * x + 1) >> e
        require(
            x < first and min(vals[i] for i in plus) > max(vals[i] for i in minus),
            'local order',
        )
        difference = sum(vals[i] for i in plus) - sum(vals[i] for i in minus)
        require(
            valuation(difference, 2) == expected_v
            and core(difference) == expected_core,
            'carry pin',
        )
        require(
            valuation(vals[16] - vals[11], 2) == valuation(vals[3] - vals[13], 2) == 7,
            'pair valuations',
        )
    check.check(
        'three ordinary carry lifts with exact words and failed detectors', True
    )


def crossing_failures(check: Checker, small: tuple[list[int], list[int], int]) -> None:
    """Exhaust all small-fixture cuts for the failed crossing-only suppliers."""
    values, word, q = small
    k = len(values)
    ordered = sorted(values)
    cut_cores, pair_cores, four_cores, determinant_cores = [], [], [], []
    drops = [core(values[i] - values[(i + 1) % k]) for i in range(k)]
    for cut in range(1, k):
        threshold = ordered[cut]
        up, down, ends = [], [], set()
        for i in range(k):
            left, right = values[i], values[(i + 1) % k]
            if (left < threshold) == (right < threshold):
                continue
            ends.update((left, right))
            (up if left < threshold else down).append(i)
        require(len(up) == len(down) and bool(up), 'connected crossing counts')
        gap = sum(values[i] for i in down) - sum(values[i] for i in up)
        cut_cores.append(core(gap))
        for i in up:
            for j in down:
                pair_cores.append(core(values[j] - values[i]))
                determinant = (
                    values[i] * values[(j + 1) % k] - values[j] * values[(i + 1) % k]
                )
                numerator = 3 * values[i] * values[j] * (
                    (1 << word[i]) - (1 << word[j])
                ) + q * ((1 << word[i]) * values[i] - (1 << word[j]) * values[j])
                require(
                    numerator == determinant << (word[i] + word[j]),
                    'quadratic identity',
                )
                if determinant:
                    determinant_cores.append(core(determinant))
        low, high = (
            [v for v in ends if v < threshold],
            [v for v in ends if v >= threshold],
        )
        for negative in itertools.combinations(low, 2):
            for positive in itertools.combinations(high, 2):
                four_cores.append(core(sum(positive) - sum(negative)))
    require(
        min(cut_cores) > q and min(pair_cores) > q and min(drops) > q,
        'linear cut and drop suppliers miss small fixture',
    )
    require(
        min(four_cores) == 16582003,
        f'crossing four-value failure: {F(min(four_cores), q)}',
    )
    require(
        F('3.95') < F(min(determinant_cores), q * q) < F('3.96'),
        f'quadratic failure: {F(min(determinant_cores), q * q)}',
    )
    check.check(
        'every small-fixture cut: crossing endpoints and determinants fail', True
    )


def six_runs(check: Checker) -> None:
    """Check adaptive pairs outside the original prefixes of three six-run words."""
    for k, e, expected_v, expected_ranks in [
        (100, 159, 32, [21, 25]),
        (306, 485, 118, [20, 24]),
        (1000, 1585, 406, [20, 24]),
    ]:
        n, m = 2 * k - e - 9, e - k - 9
        word = [1] * 8 + [2] + [1] * n + [2] * m + [1] + [2] * 8
        values, q = word_cycle(word)
        require(len(word) == k and sum(word) == e and min(values) > q, 'six-run source')
        order = sorted(range(k), key=values.__getitem__)
        difference = values[10] - values[9]
        require(
            difference > 0
            and valuation(difference, 2) == expected_v
            and core(difference) < q,
            'adaptive pair',
        )
        require([order.index(9), order.index(10)] == expected_ranks, 'adaptive ranks')
    check.check('three six-run outside-prefix pair repairs', True)


def offset_census(check: Checker) -> None:
    """Visit every vertex of the stated finite collection of offset graphs."""
    bound, size, count, worst, witness = 100001, 50001, 0, F(0), None
    for c in range(1, 200, 2):
        if c % 3 == 0:
            continue
        seen = bytearray(size)
        for start in range(size):
            if seen[start]:
                continue
            positions, path, index = {}, [], start
            while 0 <= index < size and not seen[index]:
                seen[index] = 1
                positions[index] = len(path)
                path.append(index)
                value = 3 * (2 * index + 1) + c
                index = ((value >> valuation(value, 2)) - 1) // 2
            if index not in positions:
                continue
            values = [2 * i + 1 for i in path[positions[index] :]]
            if len(values) <= 1 or min(values) <= c or math.gcd(c, values[0]) != 1:
                continue
            require(
                max(values) <= bound and math.gcd(*values) == 1,
                'bounded primitive cycle',
            )
            h = math.gcd(*(v - values[0] for v in values[1:]))
            ratio = F(core(h), c)
            require(ratio < 1, 'bounded balanced core test')
            count += 1
            if ratio > worst:
                worst, witness = ratio, (c, h, sorted(values))
    require(count == 44 and worst == F(7, 13), 'complete bounded graph count')
    require(witness == (13, 14, [211, 323, 491, 743, 1121]), 'bounded graph witness')
    check.check(
        'all bounded offset graphs: 44 primitive cycles, exact worst witness', True
    )


def main() -> int:
    """Run all retained finite evidence and return the combined checker status."""
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    try:
        data = json.loads((HERE / 'assets/cases.json').read_text())
        require(
            len(data['controls']) == 8 and len(data['witnesses']) == 2, 'input coverage'
        )
        results = [check_witness(check, case) for case in data['witnesses']]
        check_small(check, data['controls'], results[0])
        local_carries(check, results[0])
        crossing_failures(check, results[0])
        six_runs(check)
        offset_census(check)
        check_closure_thresholds(check)
        check_affine_roots(check)
        check_cut_coupling(check)
    except (
        ValueError,
        TypeError,
        KeyError,
        IndexError,
        OSError,
        ZeroDivisionError,
    ) as exc:
        check.check('exact evidence obligation', False, str(exc))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
