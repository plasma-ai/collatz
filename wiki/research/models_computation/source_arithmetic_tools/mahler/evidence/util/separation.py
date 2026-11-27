"""Exact real-separation bounds, common twists and finite repair witnesses.

The infinite conclusions use the written proofs. These checks retain complete
integer vectors and reconstruct every head, row and individual source content.
No lattice reduction or floating-point comparison is used in the replay.
"""

from __future__ import annotations

import itertools
import math
from fractions import Fraction as F

import flint

from .checks import require
from .quadratic import (
    CS,
    Z0,
    Z1,
    Q,
    R,
    comb,
    conductor,
    heads,
    kernel_image,
    primitive_pair,
    read,
    source,
    thue,
)
from .refinements import annihilates, introws, pair, tape, valuation


def tail_bound(m: int) -> F:
    """Return the proved rational upper bound for the actual real tail."""
    require(m >= 0, 'real-tail index')
    return 32 * Z1**m * Q ** comb(m) / (1 - Z1 * Q**m)


def twist(bits: list[int], length: int, smooth: bool) -> tuple:
    """Construct the specified first admissible lift at one fixed original."""
    require(len(bits) > length, 'common-twist next-bit coverage')
    base_h, _ = heads(bits, length + 1)
    base = [Q ** comb(k) * x for k, x in enumerate(base_h)]
    cumulative = list(itertools.accumulate(bits))
    original = 1895 if bits[0] == 0 else 8039
    tail = -F(27 * original + 35) / CS
    partial, mult, deposits = [F(0)], [], []
    eta = F(6, 2**21)
    for k in range(length):
        a = 10 * comb(k) + 38 * k + cumulative[k]
        b = 8 * comb(k) + 30 * k + cumulative[k] + 15
        delta = 10 * k + 38 + bits[k + 1]
        require(valuation(tail, 2) == a, 'same-source control tail valuation')
        y = tail / base[k]
        modulus = 1 << delta
        residue = y.numerator * pow(y.denominator, -1, modulus) % modulus
        require(residue % 2 == 1, 'common-twist odd residue')
        lower = (1 << (10 * k + 60)) if smooth else 0
        start = max(0, (lower - residue + modulus - 1) // modulus)
        candidates = [residue + s * modulus for s in range(start, start + 6)]
        m = next(
            (v for v in candidates if v > 0 and v % 3 and valuation(y - v, 2) == delta),
            None,
        )
        require(m is not None, 'six consecutive lifts suffice')
        if smooth:
            require(lower <= m < lower * (1 + eta), 'smooth multiplier interval')
        else:
            require(0 < m < 6 * modulus, 'small multiplier interval')
        deposit = m * base[k]
        require(math.gcd(m, 6) == 1 and deposit > 0, 'positive common twist')
        require(
            valuation(deposit, 2) == a and valuation(deposit, 3) == -b,
            'both exact deposit valuations',
        )
        denominator = deposit.denominator
        e2, e3 = valuation(denominator, 2), valuation(denominator, 3)
        require(denominator == 2**e2 * 3**e3, 'complete denominator support')
        deposits.append(deposit)
        mult.append(m)
        partial.append(partial[-1] + deposit)
        tail -= deposit
        require(valuation(tail, 2) == a + delta, 'next fixed-original tail')
    if smooth:
        lower_ratio = F(2187, 512) / (1 + eta) ** 2
        require(lower_ratio > 4, 'strict exact adjacent-ratio constant')
        for k in range(1, length - 1):
            require(
                deposits[k] ** 2 > lower_ratio * deposits[k - 1] * deposits[k + 1],
                'strong log-concavity of controlled deposits',
            )
    h = [x / Q ** comb(k) for k, x in enumerate(deposits)]
    return original, h, partial, mult


def replay_real() -> dict:
    """Check the vertical threshold and both kinds of positive-source form."""
    fixtures = read('common_root_fixtures.json')
    row = fixtures['U_only_does_not_preserve_kernel'].copy()
    row['bits'] = thue(100)
    u, v, mu = kernel_image(row, row['lambda'])
    require(u == 0 and v != 0, 'nonzero vertical fixture')
    nu, _, d3 = conductor(row)
    norm = max(map(abs, mu))
    bound = (row['d'] + 1) * tail_bound(row['J'] + row['n']) * norm
    integer = 3**d3 * CS * v
    require(integer.denominator == 1, 'binary valuation completes integrality')
    require(valuation(integer, 2) >= nu + 11, 'full vertical conductor')
    require(
        2 ** (nu + 11) <= abs(integer) <= 3**d3 * CS * bound,
        'exact vertical lower and real upper bounds',
    )
    require(F(2) ** nu <= F(3) ** (d3 - 7) * bound, 'vertical height threshold')

    zeros = read('zero_directions.json')
    for zero in zeros:
        zero['bits'] = thue(100)
        u, v, _ = kernel_image(zero, list(map(int, zero['lam'])))
        require(u == v == 0, 'joint-zero boundary of vertical implication')

    row = fixtures['true_source_negative_pair_counterexample'].copy()
    row.update(n=row['n'] + 1, d=row['d'] - 1, bits=thue(100))
    u, v, mu = kernel_image(row, row['output'])
    original = row['M']
    require(
        original > 0 and (27 * original + 35) * u + CS * v == 0,
        'actual-source rational form vanishes at this positive test value',
    )
    require(u != 0, 'positive-source zero form has nonzero first coordinate')
    norm = max(map(abs, mu))
    m = row['J'] + row['n']
    _, partial = heads(row['bits'], 80)
    tail = (row['d'] + 1) * tail_bound(m) * norm
    require(
        abs(u) * (partial[-1] + F(27 * original + 35) / CS) <= tail,
        'real slab with a rigorous lower bound for its positive denominator',
    )
    require(abs(u) <= CS * tail / 62, 'source-independent rational slab')
    require(
        primitive_pair(u, v)[:2] in [(1, -original), (-1, original)],
        'entire primitive pair of zero fixture',
    )

    escaped = 0
    for row in read('positive_forms.json'):
        u, v, mu = kernel_image(row, list(map(int, row['witness']['lam'])))
        a, b, _, _ = primitive_pair(u, v)
        require(a * b > 0, 'useful positive original pair')
        epsilon = (row['d'] + 1) * CS * tail_bound(row['J'] + row['n']) / 62
        if abs(u) > epsilon * max(map(abs, mu)):
            escaped += 1
    require(
        escaped == 16, 'all retained positive forms escape the source-independent slab'
    )
    return {
        'vertical': 1,
        'joint_zero': len(zeros),
        'positive_zero': 1,
        'positive_forms': 16,
        'slab_escapes': escaped,
    }


def replay_twists() -> dict:
    """Reconstruct the induction and the supplied full control directions."""
    for kind in ['thue', 'zero', 'one', 'random354']:
        bits = tape(kind, 82)
        for smooth in [False, True]:
            twist(bits, 80, smooth)

    rows = read('separation_witnesses.json')['control_bases']
    require(
        [row['kind'] for row in rows] == ['small', 'smooth'],
        'both common-twist basis inputs',
    )
    for row in rows:
        n, d, start, bits = row['n'], row['d'], row['J'], row['bits']
        require(
            (n, d, start) == (12, 20, 28) and bits == thue(len(bits)),
            'fixed complete control parameters',
        )
        original, h, partial, _ = twist(bits, len(bits) - 1, row['kind'] == 'smooth')
        require(original == 1895, 'same fixed original in every direction')
        vectors = [list(map(int, v)) for v in row['vectors']]
        require(
            len(vectors) == 9 and flint.fmpz_mat(vectors).rank() == 9,
            'nine supplied independent directions',
        )
        for i, vec in enumerate(vectors):
            annihilates(vec, h, n, start)
            u, v, _ = pair(vec, partial, start)
            a, b, _, _ = primitive_pair(u, v)
            require(
                (a * original + b == 0) == (i < 8),
                'eight zero-value directions and one nonzero direction',
            )
            if i < 8:
                require(
                    (a, b) in [(1, -original), (-1, original)],
                    'full individual content of a controlled zero form',
                )
    return {
        'tapes': 4,
        'choices': 2,
        'terms_per_choice': 80,
        'control_directions': 18,
        'zero_value_directions': 16,
    }


def component_rows(
    bits: list[int], mult: list[int], n: int, d: int, start: int
) -> list:
    """Separate the two original exponential components without dropping price."""
    cumulative = list(itertools.accumulate(bits))
    return [
        [
            Q ** (t * j)
            * R ** cumulative[start + t + j]
            * z ** (start + t + j)
            * mult[start + t + j]
            for j in range(d + 1)
        ]
        for t in range(n)
        for z in [Z0, Z1]
    ]


def determinant(rows: list) -> F:
    """Exact rational determinant, with no decimal conversion."""
    result = flint.fmpq_mat(
        [[flint.fmpq(x.numerator, x.denominator) for x in row] for row in rows]
    ).det()
    return F(int(result.p), int(result.q))


def replay_repairs() -> dict:
    """Replay finite failures of a coordinate proxy and component separation."""
    data = read('separation_witnesses.json')
    true = data['true_direction']
    bits = true['bits']
    u, v, mu = kernel_image(true, list(map(int, true['vector'])))
    norm = max(map(abs, mu))
    require(abs(u) > norm, 'actual useful direction has a large first image coordinate')
    epsilon = (true['d'] + 1) * CS * tail_bound(true['J'] + true['n']) / 62
    a, b, _, _ = primitive_pair(u, v)
    require(epsilon < 1 and a * b > 0, 'actual direction escapes with a positive pair')
    true_bottom = abs(F(int(true['vector'][0]))) / norm
    small = data['control_bases'][0]
    original, h, partial, _ = twist(small['bits'], len(small['bits']) - 1, False)
    vec = list(map(int, small['vectors'][0]))
    annihilates(vec, h, small['n'], small['J'])
    cu, cv, cmu = pair(vec, partial, small['J'])
    require((27 * original + 35) * cu + CS * cv == 0, 'proxy control is a zero form')
    require(
        true_bottom < abs(F(vec[0])) / max(map(abs, cmu)),
        'bottom-coordinate proxy is smaller in the useful actual direction',
    )

    expected = {(n, kind) for n in [4, 6, 8, 10] for kind in ['true', 'small']}
    require(
        {(x['n'], x['kind']) for x in data['components']} == expected,
        'complete separated-component first-test grid',
    )
    for row in data['components']:
        n, start, bits = row['n'], row['J'], row['bits']
        narrow, wide = (5 * n + 2) // 3, 2 * n
        if row['kind'] == 'true':
            h, partial = heads(bits, len(bits) - 1)
            mult = [1] * len(h)
        else:
            original, h, partial, mult = twist(bits, len(bits) - 1, False)
        require(
            flint.fmpz_mat(introws(component_rows(bits, mult, n, narrow, start))).rank()
            == narrow + 1,
            'separate components exhaust the narrow kernel',
        )
        rows = component_rows(bits, mult, n, wide, start)
        require(
            flint.fmpz_mat(introws(rows)).rank() == wide,
            'wide component kernel has dimension one',
        )
        vec = list(map(int, row['vector']))
        require(
            len(vec) == wide + 1 and math.gcd(*vec) == 1,
            'primitive separated-component witness',
        )
        for equation in rows:
            require(
                sum(x * y for x, y in zip(vec, equation)) == 0,
                'each separate component cancels',
            )
        annihilates(vec, h, n, start)
        u, v, _ = pair(vec, partial, start)
        a, b, _, _ = primitive_pair(u, v)
        val = row['valuation']
        if row['kind'] == 'true':
            modulus = 1 << (val + 1)
            require(
                (a * source(bits, val + 1) + b) % modulus == 1 << val,
                'true complete-source valuation with rigorous tail cutoff',
            )
        else:
            require(
                valuation(a * original + b, 2) == val,
                'controlled ordinary integer value valuation',
            )
        height = max(abs(a), abs(b)).bit_length()
        require(
            a * b > 0 and height == row['height'] and val < height,
            'same-sign wide form exceeds its available valuation price',
        )

    minors = 0
    for n in [4, 5, 6]:
        start, width = 12 * n // 5, (5 * n + 2) // 3
        bits = thue(start + n + width + 3)
        cumulative = list(itertools.accumulate(bits))
        true_h, _ = heads(bits, len(bits) - 1)
        _, control_h, _, control_mult = twist(bits, len(bits) - 1, False)
        for h, mult in [(true_h, [1] * len(true_h)), (control_h, control_mult)]:
            for cols in [
                list(range(n)),
                list(range(width - n + 1, width + 1)),
                [*range(n - 1), width],
            ]:
                det = determinant(
                    [[Q ** (t * j) * h[start + t + j] for j in cols] for t in range(n)]
                )
                reverse = list(reversed(cols))
                anti = math.prod(
                    Q ** (t * j) * h[start + t + j] for t, j in enumerate(reverse)
                )
                aligned = math.prod(
                    Q ** (t * j) * h[start + t + j] for t, j in enumerate(cols)
                )
                v2, v3 = valuation(det, 2), valuation(det, 3)
                require(
                    v2 == valuation(anti, 2) and v3 == valuation(aligned, 3),
                    'opposite exact local assignment minima',
                )
                aa = sum(t * j for t, j in enumerate(reverse))
                bb = sum(t * j for t, j in enumerate(cols))
                ea = sum(cumulative[start + t + j] for t, j in enumerate(reverse))
                eb = sum(cumulative[start + t + j] for t, j in enumerate(cols))
                units = []
                for t, j in enumerate(reverse):
                    k = start + t + j
                    raw = 7 * 2 ** (5 * k + 28) - 51 * 3 ** (3 * k + 15)
                    require(raw % 5 == 0, 'exact cancellation of the factor five')
                    numerator = raw // 5
                    require(
                        numerator > 0 and math.gcd(numerator, 6) == 1,
                        'complete reduced unit numerator',
                    )
                    units.append(numerator * mult[k])
                rest = abs(det) / F(2) ** v2 / F(3) ** v3
                require(
                    rest.denominator == 1 and math.gcd(rest.numerator, 6) == 1,
                    'entire prime-to-six part of the determinant',
                )
                require(
                    rest
                    == abs(det / anti)
                    * math.prod(units)
                    * F(3) ** (8 * (bb - aa) + eb - ea),
                    'three-place identity retains the unit product',
                )
                minors += 1
    return {
        'coordinate_proxy_counterexample': 1,
        'component_cases': 8,
        'three_place_minors': minors,
    }
