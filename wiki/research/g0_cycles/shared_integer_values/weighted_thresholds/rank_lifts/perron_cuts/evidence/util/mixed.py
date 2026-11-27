"""Exact Perron sign witnesses and the integer terminal rectangles."""

from fractions import Fraction
from math import gcd

from util.profiles import (
    CONTROLS,
    apply_A,
    certificate,
    cumulative,
    cycle,
    direct_lift,
    gap_numerators,
    need,
    ordinary,
    reduced,
    threshold,
)


def perron_interval(word, v):
    """Enclose Phi(v) by rational root brackets; exact algebraic zeros are separate."""
    K, E = len(word), sum(word)
    g = gcd(E, K)
    degree, exponent = K // g, E // g
    coefficients = [Fraction(0) for _ in range(degree)]
    S = 0
    for i, (e, x) in enumerate(zip(word, v)):
        shift = S - exponent * (i // degree)
        factor = Fraction(1 << shift) if shift >= 0 else Fraction(1, 1 << -shift)
        coefficients[i % degree] += x * factor
        S += e
    if not any(coefficients):
        return Fraction(0), Fraction(0)
    scale = 1 << 32
    low, high = scale, ((1 << max(word)) + 1) * scale
    power = (1 << E) * scale**K
    need(low**K < power < high**K, 'strict initial root bracket')
    while high - low > 1:
        mid = (low + high) // 2
        if mid**K < power:
            low = mid
        else:
            high = mid
    need(low**K <= power <= high**K, 'certified terminal root bracket')
    lr, ur = Fraction(low, scale), Fraction(high, scale)
    wl = wu = Fraction(1)
    lower = upper = Fraction(0)
    for e, x in zip(word, v):
        lower += x * (wl if x >= 0 else wu)
        upper += x * (wu if x >= 0 else wl)
        wl *= Fraction(1 << e) / ur
        wu *= Fraction(1 << e) / lr
    need(lower > 0 or upper < 0, 'root bracket decides nonzero sign')
    return lower, upper


def actions(lifts, M, order):
    """Return mixed vertex increments and quadratic threshold increments / M^2."""
    mixed = [
        a - b - c + d
        for a, b, c, d in zip(lifts[6], lifts[2], lifts[3], lifts[1])
    ]
    paths = []
    for end, start, factor in ((2, 1, 1), (6, 2, 2), (3, 1, 1), (6, 3, 3)):
        differences = [a - b for a, b in zip(lifts[end], lifts[start])]
        need(all(x % (factor * M) == 0 for x in differences), 'actual path division')
        paths.append(threshold([x // (factor * M) for x in differences], order))
    square = [a*a + 4*b*b - c*c - 9*d*d for a, b, c, d in zip(*paths)]
    return mixed, square


def sign_witnesses():
    """Reconstruct the two fixed deciding words; do not repeat their discovery search."""
    fixtures = (
        ([1, 1, 1, 1, 1, 2, 1, 1, 2, 1, 2, 3, 2, 1, 1, 1, 5],
         2, 5, (67, 68), (41, 42)),
        ([1, 1, 2, 5, 1, 1, 1, 4, 1, 2, 1, 1, 2, 1, 1, 1, 2, 3,
          1, 1, 2, 1, 2, 1, 1, 1, 1, 1, 3],
         12, 1738366812781, (-598, -597), (-24, -23)),
    )
    need(fixtures[0][0] == ordinary(187, 17, 3, 5)[0], 'offset-five word provenance')
    need(fixtures[1][0] == ordinary(903, 29)[0], 'ordinary-prefix word provenance')
    for word, M, q, linear_bounds, square_bounds in fixtures:
        n, denominator = reduced(*cycle(word))
        need(denominator == q and min(n) > 3*q, 'literal unit source domain')
        need(len(set(n)) == len(n), 'distinct connected source values')
        need(apply_A(word, n) == [q] * len(n), 'literal unit rows')
        order = sorted(range(len(n)), key=n.__getitem__)
        lifts = {p: direct_lift(n, q, order, p*M) for p in (1, 2, 3, 6)}
        need(
            all(certificate(n, q, p*M) is None for p in (1, 2, 3, 6)),
            'all four floor systems survive',
        )
        mixed, square = actions(lifts, M, order)
        B = gap_numerators(n, q, order, 3)
        d = M // 2
        residues = [x * pow(q, -1, d) % d for x in B]
        digits = [((x-q*r)//d)*pow(q, -1, 6) % 6 for x, r in zip(B, residues)]
        need(
            threshold(mixed, order) == [M*(x-x%2-x%3) for x in digits],
            'mixed six-digit formula at actual threshold jumps',
        )
        need(
            square == [(x%2)**2+4*(x//2)**2-(x%3)**2-9*(x//3)**2 for x in digits],
            'quadratic six-digit formula at actual path jumps',
        )
        low, high = perron_interval(word, mixed)
        need(linear_bounds[0] < low <= high < linear_bounds[1], 'stated mixed enclosure')
        low, high = perron_interval(word, cumulative(square, order))
        need(square_bounds[0] < low <= high < square_bounds[1], 'stated quadratic enclosure')

    n, q = reduced(*cycle([1, 1, 3]))
    h = direct_lift(n, q, [0, 1, 2], 4)
    need((n, q, h) == ([19, 31, 49], 5, [3, 7, 9]), 'scalar-loss witness')
    need(certificate(n, q, 4) == ('gap', 0, 1, 4), 'scalar witness failed floor')
    need([x-q*v for x, v in zip(n, h)] == [4, -4, 4], 'scalar witness exact deficit')
    need(perron_interval([1, 1, 3], [4, -4, 4])[0] > 0, 'strict positive scalar loss')


def control_checks():
    """Check both actual prime orders and terminal shapes on all eight controls."""
    terminal_moduli = {'trivial': 2, 'minus5': 2, 'minus17': 16,
                      'five13': 32, 'five17': 8, 'offset5_19': 16,
                      'offset5_187': 256, 'offset59': 128}
    signs = {
        'trivial': ({0}, {0}), 'minus5': ({-1, 0}, {0}),
        'minus17': ({-1, 0, 1}, {-1, 0, 1}),
        'five13': ({-1, 0, 1}, {-1, 0, 1}),
        'five17': ({-1, 0, 1}, {-1, 0, 1}),
        'offset5_19': ({-1, 0, 1}, {0, 1}),
        'offset5_187': ({-1, 0, 1}, {-1, 0, 1}),
        'offset59': ({-1, 0, 1}, {-1, 0, 1}),
    }
    for name, m, c, seed, K, _ in CONTROLS:
        word, actual = ordinary(seed, K, m, c)
        n, q = reduced(*cycle(word, m, c))
        need(actual[-1] == seed and q == 1 and n == actual[:-1], 'integer control')
        order = sorted(range(K), key=n.__getitem__)
        lower = 1 if name == 'trivial' else 3
        linear_signs, square_signs = set(), set()
        for M in (2, 4, 6, 12, 24, 36, 72, 144, 432, 864):
            lifts = {p: direct_lift(n, q, order, p*M, lower) for p in (1, 2, 3, 6)}
            for p in lifts:
                need(certificate(n, q, p*M, lower) is None, 'control floors')
                need(
                    all((x-c) % (p*M) == 0 for x in apply_A(word, lifts[p], m)),
                    'actual shared binary/ternary row residual',
                )
            mixed, square = actions(lifts, M, order)
            for v, found in ((mixed, linear_signs), (cumulative(square, order), square_signs)):
                low, high = perron_interval(word, v)
                found.add(1 if low > 0 else -1 if high < 0 else 0)
        need((linear_signs, square_signs) == signs[name], 'declared control signs')
        need(
            (((1 << sum(word))-m**K) % 3 == 0) == (m == 5),
            'ternary singularity of the two multiplier-five controls',
        )
        a = gap_numerators(n, 1, order, lower)
        need(min(a) >= 0, 'integer threshold cone')
        if max(a) == 0:
            need(name == 'trivial', 'zero initial profile')
            continue
        d = 1 << (max(a).bit_length()-1)
        M = 2*d
        need(M == terminal_moduli[name], 'stated last dyadic rectangle')
        lifts = {p: direct_lift(n, 1, order, p*M, lower) for p in (1, 2, 3, 6)}
        need(lifts[1] != n and lifts[2] == lifts[3] == lifts[6] == n, 'terminal rectangle')
        need(all(x//d in (0, 1) for x in a), 'zero/one terminal threshold digits')
        mixed, square = actions(lifts, M, order)
        need(mixed == [h-y for h, y in zip(lifts[1], n)], 'terminal minus-deficit identity')
        need(perron_interval(word, mixed)[1] < 0, 'strict negative terminal curvature')
        need(not any(square), 'terminal squared actions equal on actual paths')
