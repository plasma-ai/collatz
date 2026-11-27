"""Reconstruct the centered-grid certificates and finite repair witnesses."""

from __future__ import annotations

from fractions import Fraction

from flint import fmpq

from . import (
    centered,
    centered_borders,
    centered_bounds,
    centered_certificates,
    centered_derivatives,
    centered_formal,
    centered_packets,
    centered_rates,
    formal,
    valued,
)
from .exact import require


def check_geometry(checker):
    require(2 % 2 == 0 and (2 * 2) % 16 != 0, 'Taylor residue counterexample')
    for D in (3, 5, 101):
        a_min = min(
            abs(2 * c) + abs(D * b) for c in (-3, -1, 1, 3) for b in range(-3, 4)
        )
        b_min = min(
            abs(2 * D * c) + abs(b) for c in (-3, -1, 1, 3) for b in range(-3, 4)
        )
        require((a_min, b_min) == (2, 2 * D), 'same-index coset minima')
    for t in (3, 4, 6, 8):
        D = 2**t
        minima = [
            min(
                2 * abs(c) + min((u * c) % D, (-u * c) % D)
                for c in range(-D, D + 1)
                if c % 2
            )
            for u in (1, D // 2 - 1)
        ]
        require(minima == [3, D // 2 + 1], 'odd-saturated coset minima')
    checker.check('L3655 residue witness and both coset families', True)
    P = [
        Fraction(centered_packets.G(i)) - Fraction(3, 20) * i * i - Fraction(18, 5) * i
        for i in range(10)
    ]
    require(all(P[(6 - i) % 10] == P[i] for i in range(10)), 'reflection')
    require(P.index(min(P)) == 3 and P.count(min(P)) == 1, 'unique least Fourier term')
    require(P[5] - P[0] != P[6] - P[1], 'no period-five quadratic gauge')
    for p, nodes, expected in (
        (10, 2, Fraction(507, 463)),
        (10, 1, Fraction(133, 111)),
        (5, 2, Fraction(157, 133)),
        (5, 1, Fraction(43, 31)),
    ):
        v, u = Fraction(p + 1), Fraction(1, nodes)
        require(
            (v * v + (v + u) * u) / (v * v - (v - u) * u) == expected,
            'source threshold',
        )
    require(3**7 > 2**11 and Fraction(110, 91) > Fraction(133, 111), 'failed window')
    checker.check('twist symmetry and sufficient-threshold arithmetic', True)


def check_rates(checker):
    R = centered_rates.R
    algebra, c = centered_rates.s, centered_rates.c
    t = algebra.Symbol('t')
    z = t / 2
    w = c - 11 + 11 * t
    cut = 2 * (11 - c) / 21
    cost = lambda x: R(13, 10) * (11 - c - 11 * t) * x + R(13, 20) * x * x
    integrals = (
        (R(1, 4), algebra.integrate(cost(z), (t, 0, 1))),
        (
            R(2),
            algebra.integrate(cost(z), (t, 0, cut))
            + algebra.integrate(cost(w), (t, cut, 1)),
        ),
        (R(12), algebra.integrate(cost(w), (t, 0, 1))),
    )
    for point, integral in integrals:
        T, _, _, _ = centered_rates.expressions(point)
        require(algebra.expand(T - integral) == 0, 'tropical rate integral')
    cut = 2 * (1 - c) / 3
    cost = lambda x: x * (1 - c + 9 * t) - R(21, 2) * x * x
    l = (1 - c + 9 * t) / 21
    integrals = (
        (
            R(1, 2),
            algebra.integrate(cost(t / 2), (t, 0, cut))
            + algebra.integrate(cost(l), (t, cut, 1)),
        ),
        (R(2), algebra.integrate(cost(l), (t, (c - 1) / 9, 1))),
    )
    for point, integral in integrals:
        _, Q, _, _ = centered_rates.expressions(point)
        require(algebra.expand(Q - integral) == 0, 'content rate integral')
    checker.check('exact integrals for the tropical and formal-content rates', True)
    require(3**12 > 2**19, 'rational lower bound for log2(3)')
    for j in range(44):
        lo, hi = R(j, 4), R(j + 1, 4)
        _, _, B, U = centered_rates.expressions((lo + hi) / 2)
        require(
            max(centered_rates.bernstein(B, lo, hi)) < 0, 'negative alpha coefficient'
        )
        require(
            max(centered_rates.bernstein(U + R(3, 2), lo, hi)) < 0,
            'negative sufficient rate',
        )
    N, c = centered_rates.N, centered_rates.c
    require(N.subs(c, 11) == R(121, 3), 'tail value')
    require(centered_rates.s.diff(N, c).subs(c, 11) > 0, 'increasing tail')
    require(R(19, 12) * (R(5, 27) - N.subs(c, 11) / 2) < -R(3, 2), 'tail rate')
    checker.check('44 rational Bernstein intervals and the unbounded tail', True)


def check_formal(checker, quick):
    for n in (2,) if quick else (2, 3):
        rows = formal.gens(n)
        before = [formal.inspect(row) for row in rows]
        K = max(r['rawV'] for r in before)
        rows = [
            [p * fmpq(2) ** (K - r['rawV']) for p in row]
            for row, r in zip(rows, before)
        ]
        _, _, steps = valued.reduce(rows, [1] * len(rows))
        checker.check(
            f'n={n}: unshifted dyadically safe reduction is stationary', steps == 0
        )

        rows, labels = centered_formal.generators(n, [0, -3 * n, -6 * n])
        before = [formal.inspect(row) for row in rows]
        K = max(r['rawV'] for r in before)
        rows = [
            [p * fmpq(2) ** (K - r['rawV']) for p in row]
            for row, r in zip(rows, before)
        ]
        rows, ell, steps = valued.reduce(rows, [1] * len(rows))
        after = []
        for row, parity in zip(rows, ell):
            require(formal.lead(row)[0] >= 0, 'retained formal generator')
            rec = formal.inspect(row)
            require(rec['rawV'] >= K, 'safe reduction preserves value ideal')
            require((rec['rawV'] == K) == bool(parity), 'safe reduction character')
            after.append(rec)
        require(steps == {2: 10, 3: 185}[n], 'centered reduction count')
        require(K == {2: 112, 3: 289}[n], 'aligned centered valuation')
        require(max(r['margin'] for r in before) == {2: -9, 3: -37}[n], 'best before')
        require(max(r['margin'] for r in after) == {2: -9, 3: -37}[n], 'best after')
        target = {'shift': 0, 'J': (0, 3)} if n == 2 else {'shift': -18, 'J': (2, 4, 5)}
        i = labels.index(target)
        require(
            (before[i]['margin'], after[i]['margin'])
            == ((-152, -146) if n == 2 else (-249, -232)),
            'improved selected margin',
        )
        require(
            max(before[i]['formal_degrees']) - max(after[i]['formal_degrees'])
            == (10 if n == 2 else 33),
            'formal degree reduction',
        )
        if n == 3:
            require(
                after[i]['degree'] == 2 and sum(ell) == 59,
                'degree and character witness',
            )
        checker.check(
            f'n={n}: centered formal reduction and all character values', True
        )
    # These explicit small polynomials show why degree alone is insufficient.
    for coeffs, height in (([-5629, 5586944], 23), ([-1, 1024], 11)):
        value = centered.evalmod(coeffs, centered.bank(3, 1, 10, 256), 1 << 256)
        require(value % 2 == 1, 'small formal polynomial has odd value')
        require(
            sum(abs(x) for x in coeffs).bit_length() == height, 'small formal height'
        )
    checker.check('small formal polynomials have valuation zero', True)
    if not quick:
        reduced, steps = formal.popov(formal.gens(2))
        records = [formal.inspect(row) for row in reduced]
        require(steps == 6690, 'unrestricted formal reduction count')
        require(
            sorted(formal.lead(row)[0] for row in reduced) == [0, 1, 165],
            'unrestricted final formal degrees',
        )
        linears = [r for r in records if r['degree'] == 1]
        require(
            sorted((r['V'], r['H']) for r in linears) == [(0, 11), (0, 23)],
            'unrestricted formal reduction loses precision',
        )
        checker.check(
            'unrestricted formal reduction reproduces the failed linear repair', True
        )


def run(checker, quick=False):
    check_geometry(checker)
    checker.check(
        'L3656 finite real certificate and root radius',
        centered_certificates.real_certificate() == fmpq(129, 40),
    )
    checker.check(
        '576 exact source identities with both controls',
        centered_certificates.operator_certificate() == 576,
    )
    check_rates(checker)
    orders = (4, 8) if quick else (4, 8, 12, 16, 20)
    for n in orders:
        for shift in (0, -3 * n):
            rec = centered_bounds.check(n, shift)
            require(rec['actual_a_order'] >= rec['q_bound'], 'priced odd denominators')
            if shift and n in (16, 20):
                require(
                    (
                        rec['odd_content_bits'],
                        rec['cyclotomic_bits'],
                        rec['extra_odd_bits'],
                    )
                    == ((1307, 1186, 122) if n == 16 else (2533, 2326, 207)),
                    'complete odd-content quotient witness',
                )
            checker.check(
                f'n={n},s={shift}: both divisors and full raw norm bounds', True
            )
    for a, eta in ((3, -1), (5, 1), (5, -1)):
        for shift in (-24, 0, 8):
            centered_bounds.check(8, shift, a, eta)
        if a == 5:
            aa, bb = centered.extension(-40, 0, a, eta)
            require(
                max(abs(bb[m] / aa[m]) for m in range(-40, 1)) > 800_000_000,
                'multiplier-five normalized terms exceed the real bound',
            )
        checker.check(
            f'a={a},eta={eta}: negative and positive center content controls', True
        )
    expected = {
        8: (286, 3),
        12: (611, 9),
        16: (1028, 27),
        20: (1521, 81),
        40: (4393, 19683),
    }
    for n in (8, 12) if quick else expected:
        minimum, count, nodes = centered_packets.least(n, -3 * n)
        bound, extra = centered_packets.packet(n, -3 * n, nodes)
        require((minimum, count) == expected[n], 'tropical minimum and tie count')
        require(bound == minimum, 'independent assignment comparison')
        if n == 12:
            raw = centered.shifted(n, -3 * n)
            require(
                raw['V'] + raw['c2'] - raw['den2'] == 616, 'raw determinant valuation'
            )
            require(minimum + extra == 617, 'chosen packet cancellation witness')
        checker.check(f'n={n}: centered least packet and tie count', True)
    for n, expected_margin in (
        ((8, -808),) if quick else ((8, -808), (12, -2536), (16, -6008), (20, -11781))
    ):
        for shift in (0, -3 * n):
            rec = centered_derivatives.test(n, shift)
            require(
                rec['best']['k'] == 0, 'derivatives fail to improve margin per degree'
            )
            if shift:
                require(
                    rec['best']['margin'] == expected_margin,
                    'centered primitive margin',
                )
        checker.check(f'n={n}: all derivative orders with full content removal', True)
    for N in (8,) if quick else (8, 12):
        base = None
        for k in sorted({0, 1, N // 8, N // 4, N // 3}):
            results = [
                centered_borders.bordered(N, k, which, shift=-3 * N)
                for which in (('first',) if k == 0 else ('first', 'last', 'middle'))
            ]
            best = max(results, key=lambda r: Fraction(r['margin'], r['degree']))
            if k == 0:
                base = Fraction(best['margin'], best['degree'])
            else:
                require(
                    Fraction(best['margin'], best['degree']) < base,
                    'border does not improve',
                )
            if N == 12:
                require(
                    best['margin'] == {0: -2536, 1: -7273, 3: -13857, 4: -15926}[k],
                    'centered border witness',
                )
        checker.check(
            f'N={N}: partial homogeneous borders and interpolation checks', True
        )
    check_formal(checker, quick)
    for n, margin in ((4, -135),) if quick else ((4, -135), (8, -499), (12, -1376)):
        rec = centered.shifted(n, -2 * n, step=5, rowstep=2)
        checker.check(f'n={n}: two-spacing centered grid', rec['margin'] == margin)
