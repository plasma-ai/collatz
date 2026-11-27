"""Rebuild partial Taylor, cofactor and centered derivative evidence.

No cached polynomials or lattices are inputs. All arithmetic is exact.
Full coverage includes the period-twenty comparisons; quick omits those
large determinants and uses only degree four in the module experiments.
"""

from __future__ import annotations

from itertools import combinations
from math import comb, gcd, lcm

from flint import fmpq, fmpq_mat, fmpz, fmpz_mat

from . import centered, core, rectangular
from .affine_norm import require, v2


def primitive(coefficients):
    denominator = lcm(*(int(fmpq(x).denominator) for x in coefficients))
    integers = [int(x * denominator) for x in coefficients]
    content = gcd(*integers)
    require(content != 0, 'zero polynomial is not a primitive witness')
    result = [x // content for x in integers]
    while result[-1] == 0:
        result.pop()
    return result, denominator, content


def value(poly, rho, precision):
    modulus = fmpz(1) << precision
    answer = fmpz(0)
    for coefficient in reversed(poly):
        answer = (answer * rho + coefficient) % modulus
    require(answer != 0, 'dyadic working precision exhausted')
    order = v2(answer)
    require(order < precision - 30, 'insufficient spare precision')
    return order


def divided_derivative(poly, order):
    return [comb(j, order) * poly[j] for j in range(order, len(poly))]


def centered_polynomial(aa, bb, n, center, shift):
    am = fmpq_mat(
        [[aa[center + i + 10 * (shift + j)] for j in range(n)] for i in range(n)]
    )
    bm = fmpq_mat(
        [[bb[center + i + 10 * (shift + j)] for j in range(n)] for i in range(n)]
    )
    return primitive(list((-am.solve(bm)).charpoly()))[0]


def inspect(poly, rho, precision):
    pp, denominator, content = primitive(poly)
    vv = value(pp, rho, precision)
    hh = sum(map(abs, pp)).bit_length()
    return dict(
        degree=len(pp) - 1,
        V=vv,
        H=hh,
        margin=vv - hh,
        denominator_v2=v2(denominator),
        content_v2=v2(content),
    )


def hnf(rows):
    return fmpz_mat(rectangular.hermite_basis(rows))


def rows_of(matrix):
    return [
        [int(matrix[i, j]) for j in range(matrix.ncols())]
        for i in range(matrix.nrows())
    ]


def reduce_module(matrix, kk, rho, precision):
    require(matrix.rank() == matrix.ncols(), 'coefficient lattice not full rank')
    reduced, transform = matrix.lll(transform=True)
    require(transform * matrix == reduced, 'LLL transformation equation')
    require(abs(int(transform.det())) == 1, 'LLL transformation not unimodular')
    margins, odd_margins = [], []
    for row in rows_of(reduced):
        pp, denominator, content = primitive(row)
        require(denominator == 1, 'integer lattice denominator')
        vv = value(pp, rho, precision)
        require(vv >= kk - v2(content), 'aligned value divisibility')
        margin = kk - v2(content) - sum(map(abs, pp)).bit_length()
        margins.append(margin)
        if vv + v2(content) == kk:
            odd_margins.append(margin)
    require(bool(odd_margins), 'no odd-character vector found')
    return min(margins), max(odd_margins)


def check_partial_jets(checker, quick):
    count = 0
    for n in (2, 3, 4, 6) if quick else (2, 3, 4, 6, 8):
        precision = rectangular.clocks(n)(tuple(range(n, 2 * n))) + 256
        rho = fmpz(core.bank(3, 1, 10, precision))
        aa, bb = core.sequence(3, 1, 10, 21 * n + 20)
        tuples = (
            combinations(range(2 * n), n)
            if n <= 4
            else (tuple(range(s, s + n)) for s in range(n + 1))
        )
        cache = {(): 0}
        for jj in tuples:
            pp = rectangular.primitive_minor(aa, bb, n, jj)
            require(pp[-1] % 2 == 1, 'nonnegative primitive leading coefficient')
            for ell in range(n + 1):
                prefix = jj[:ell]
                if prefix not in cache:
                    cache[prefix] = value(
                        rectangular.primitive_minor(aa, bb, ell, prefix), rho, precision
                    )
                actual = value(divided_derivative(pp, n - ell), rho, precision)
                require(
                    actual == cache[prefix], 'finite partial-prefix value comparison'
                )
                count += 1
    checker.check(
        f'{count} partial Taylor comparisons; other residues remain finite tests',
        count == (497 if quick else 578),
    )

    def gg(i):
        b, s = divmod(i, 10)
        return 15 * b * b + (36 + 3 * s) * b + (0, 4, 8, 12, 17, 22, 27, 33, 39, 45)[s]

    def ss(i):
        return i * (i + 19) // 2

    def rr(i):
        return ss(i) + gg(i)

    def ee(i, r):
        k = (r + 1) // 2
        return gg(i + k) - gg(i) + ss(i + k + (r % 2 == 0)) - ss(i)

    for jj, expected_gap in (
        (list(range(21)), 289),
        (list(range(21, 42)), 562),
        ([2 * j for j in range(21)], 549),
    ):
        costs = []
        for ai in range(21):
            uu = [i for i in range(21) if i != ai]
            for ac in range(21):
                vv = [jj[j] for j in range(21) if j != ac]
                middle = sum(ee(i, 19 - k) for k, i in enumerate(uu))
                node = sum(
                    (13 * ((r + 1) // 2) + (10 if r % 2 == 0 else 0)) * vv[19 - r]
                    for r in range(20)
                )
                costs.append((10 - rr(ai + 10 * jj[ac]) + middle + node, ai, ac))
        least = min(costs)
        require(least[1:] == (20, 20), 'mixed-block prefix minimizer')
        other = min(z[0] for z in costs if z[1:] != (20, 20))
        require(
            other - least[0] - 10 == expected_gap,
            'mixed-block separation from exact prefix',
        )
    checker.check('all 1323 mixed blocks at l=20,n=21 in three shapes', True)


def check_cofactors(checker, quick):
    for a in (3, 5):
        aa, _ = core.sequence(a, 1, 10, 130)
        xx = fmpq(2**13, a**10)
        for n in (1, 2, 4, 6):
            for r in (1, 2, 3):
                for s in (0, 1, 3):

                    def det(ii, jj):
                        return fmpq_mat(
                            [[aa[i + 10 * (s + j)] for j in jj] for i in ii]
                        ).det()

                    actual = (
                        det(range(n), range(n))
                        * det(range(n, n + r), range(n, n + r))
                        / det(range(n + r), range(n + r))
                    )
                    expected = fmpq(1)
                    for i in range(1, n + 1):
                        for j in range(1, r + 1):
                            expected /= 1 - xx ** (i + j - 1)
                    require(actual == expected, 'homogeneous prefix cofactor identity')
    checker.check('72 exact homogeneous cofactor products', True)
    cases = [(n, 3, 1) for n in (1, 2, 4, 6, 8)] + [(4, 3, -1), (4, 5, 1)]
    if not quick:
        cases.append((20, 3, 1))
    for n, a, eta in cases:
        aa, bb = core.sequence(a, eta, 10, 12 * n + 40)
        precision = rectangular.clocks(n)(tuple(range(1, n + 1))) + 4096
        rho = fmpz(core.bank(a, eta, 10, precision))
        for s in (0, 1):
            pp = rectangular.primitive_minor(aa, bb, n, tuple(range(s, s + n)))
            qq = rectangular.primitive_minor(aa, bb, n + 1, tuple(range(s, s + n + 1)))
            dd = divided_derivative(qq, 1)
            raw = [pp[-1] * dd[j] - dd[-1] * pp[j] for j in range(n + 1)]
            result = inspect(raw, rho, precision)
            tt = 65 * s * s + 141 * s
            require(
                result['degree'] == n - 1 and result['content_v2'] == tt,
                'cofactor degree and complete even content',
            )
            if n == 20:
                vv = rectangular.clocks(n)(tuple(range(s, s + n))) + n // 2
                require(
                    value(pp, rho, precision) == vv,
                    'order-twenty exact complete-tail value',
                )
                require(
                    value(dd, rho, precision) == vv, 'order-twenty partial Taylor value'
                )
                require(
                    result['V'] == vv + v2(n) - tt, 'primitive cofactor value formula'
                )
                require(
                    result['H'] == (295432 if s == 0 else 334972),
                    'reported primitive cofactor norm',
                )
        checker.check(
            f'n={n},a={a},eta={eta}: primitive adjacent-order cancellation', True
        )


def module_generators(n, a=3, eta=1, centers=(0,)):
    aa, bb = centered.extension(min(centers), 23 * n + 40, a, eta)
    precision = 200000
    rho = fmpz(core.bank(a, eta, 10, precision))
    generators, comparisons, normalization = [], [], []
    for center in centers:
        baseline = {}
        for r in (0, 1):
            for s in range(n + 1):
                pp = centered_polynomial(aa, bb, n + r, center, s)
                raw = divided_derivative(pp, r)
                raw_value = value(raw, rho, precision)
                monic_value = raw_value - v2(pp[-1])
                if r == 0:
                    baseline[s] = monic_value
                else:
                    comparisons.append(monic_value == baseline[s])
                dd, _, content = primitive(raw)
                generators.append((dd, raw_value - v2(content)))
                normalization.append(
                    (center, r, s, v2(pp[-1]), raw_value, v2(content), monic_value)
                )
    require(all(comparisons), 'finite centered monic prefix comparisons')
    return generators, rho, precision, normalization


def check_modules(checker, quick):
    for n in (4,) if quick else (4, 6):
        generators, rho, precision, _ = module_generators(n)
        kk = max(v for _, v in generators)
        dm = hnf([[c << (kk - v) for c in pp] for pp, v in generators])
        lower, odd = reduce_module(dm, kk, rho, precision)
        require(lower >= (5259 if n == 4 else 17086), 'derivative finite basis margin')
        require(
            odd >= (5260 if n == 4 else 17086), 'derivative finite odd-coset margin'
        )
        aa, bb = core.sequence(3, 1, 10, 22 * n + 20)
        tuples = {tuple(range(s, s + n)) for s in range(n + 1)}
        tuples |= {
            tuple(range(u)) + tuple(range(v, v + n - u))
            for u in range(1, n)
            for v in range(u, n + u + 1)
        }
        require(len(tuples) == n * n + 1, 'one-gap generator count')
        rows = []
        for jj in sorted(tuples):
            pp = rectangular.primitive_minor(aa, bb, n, jj)
            vv = value(pp, rho, precision)
            require(vv <= kk, 'one-gap alignment precision')
            rows.append([c << (kk - vv) for c in pp])
        om = hnf(rows)
        union = hnf(rows_of(om) + rows_of(dm))
        determinants = [abs(int(mm.det())) for mm in (om, dm, union)]
        expected = (25316, 128) if n == 4 else (113055, 522)
        require(v2(determinants[2]) == expected[0], 'union dyadic determinant')
        for det in determinants[:2]:
            require(
                det % determinants[2] == 0 and det > determinants[2],
                'proper inclusion in union',
            )
        require(
            v2(determinants[0] // determinants[2]) == expected[1],
            'new dyadic directions',
        )
        lower, odd = reduce_module(union, kk, rho, precision)
        require(
            lower >= (6328 if n == 4 else 21105) and odd >= (6329 if n == 4 else 21106),
            'finite union norm and odd character',
        )
        checker.check(
            f'n={n}: derivative and one-gap modules, proper union, full primitive margins',
            True,
        )

        generators, rho, precision, normalization = module_generators(
            n, centers=(0, -n, -2 * n, -3 * n)
        )
        kk = max(v for _, v in generators)
        mm = hnf([[c << (kk - v) for c in pp] for pp, v in generators])
        lower, odd = reduce_module(mm, kk, rho, precision)
        require(
            lower >= (6530 if n == 4 else 20884) and odd >= (6531 if n == 4 else 20886),
            'finite center-augmented norm and odd character',
        )
        if n == 4:
            witness = [row for row in normalization if row[:3] == (-4, 1, 0)][0]
            require(
                witness[3:] == (46, 1642, 2, 1596),
                'negative-center primitive normalization counterexample',
            )
        checker.check(
            f'n={n}: center-augmented modules and monic prefix comparisons', True
        )
    for a, eta, threshold in ((3, -1, 6530), (5, 1, 6403)):
        gen, rho, precision, _ = module_generators(4, a, eta, (0, -4, -8, -12))
        kk = max(v for _, v in gen)
        mm = hnf([[c << (kk - v) for c in pp] for pp, v in gen])
        require(
            reduce_module(mm, kk, rho, precision)[0] >= threshold,
            'sign or multiplier module control',
        )
        checker.check(f'a={a},eta={eta}: centered derivative module control', True)


def check_centered_twenty(checker):
    aa, bb = centered.extension(-60, 240)
    precision = 500000
    rho = fmpz(core.bank(3, 1, 10, precision))
    for center, expected in (
        (-20, (176066, 150, 225881)),
        (-40, (128972, 295, 169038)),
        (-60, (91039, 434, 124808)),
    ):
        for r in (0, 1):
            pp = centered_polynomial(aa, bb, 20 + r, center, 0)
            dd = divided_derivative(pp, r)
            raw_value = value(dd, rho, precision)
            require(
                raw_value - v2(pp[-1]) == expected[0],
                'period-compatible centered monic value',
            )
            require(
                v2(pp[-1]) == expected[1], 'centered primitive leading normalization'
            )
            result = inspect(dd, rho, precision)
            require(result['content_v2'] == 0, 'order-twenty derivative content')
            if r == 1:
                require(
                    result['H'] == expected[2], 'order-twenty centered derivative norm'
                )
        checker.check(
            f'center={center}: exact centered prefix value at degree twenty', True
        )


def run(checker, quick):
    check_partial_jets(checker, quick)
    check_cofactors(checker, quick)
    check_modules(checker, quick)
    if not quick:
        check_centered_twenty(checker)
