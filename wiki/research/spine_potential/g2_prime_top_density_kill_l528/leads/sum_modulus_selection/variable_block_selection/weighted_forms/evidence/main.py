"""Check finite arithmetic for L776, L777 and the weighted selection failures.

Domain: four interlaced schedules; simultaneous products of degrees 2n,
n=1,...,5 at three parameter tuples; every binary prefix of length 3r
for r=1,2,3; sixteen positive four-macro cylinders; exact Hankel defects;
and the retained failed-positivity/two-generator and saturated-plane
witnesses. --quick reduces
the declared grids. Arithmetic uses integers, Fraction and exact FLINT
rational matrices/polynomials. Run from the repository root with
uv run --no-sync python -O <this path>. Expected runtime is a few seconds.
No files are written. Inputs are assets/weighted_witnesses.json and
assets/normal_plane_obstruction.json.

Formal convolution is compared with the product identity before valuation
checks. Evaluated remainders have certified omitted tails. Wrong cross
counts, the quadratic undo exponent, denominator clearing and row scaling
must fail their intended identities. The canonical positivity assertion
must fail on its retained prefix. Its second integral row must restore a
nonzero monomial determinant within the actual finite forcing budget.
Infinite conclusions and all uniform bounds require the written proofs;
this driver does not prove the open uniform short-escape hypothesis.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, gcd, lcm
from pathlib import Path

from flint import fmpq, fmpq_mat, fmpq_poly

from tools import Checker, evidence_parser

X, T, C = F(512, 729), F(2, 3), F(217, 128)


def valuation(value: int | F) -> int:
    """Return a finite 2-adic valuation, refusing zero."""
    value = F(value)
    if not value:
        raise ValueError('valuation of zero')
    a, b = abs(value.numerator), value.denominator
    return (a & -a).bit_length() - (b & -b).bit_length()


def residue(value: int | F, bits: int) -> int:
    """Reduce an odd-denominator fraction modulo a power of two."""
    value = F(value)
    return value.numerator * pow(value.denominator, -1, 1 << bits) % (1 << bits)


def multiply(left: list, right: list) -> list[F]:
    """Convolve finite rational coefficient lists directly."""
    out = [F(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return out


def evaluate(poly: list) -> F:
    """Evaluate a finite polynomial at the exact rational point."""
    return sum((v * X**i for i, v in enumerate(poly)), F(0))


def counts(eta: list | tuple) -> list[int]:
    """Build exclusive cumulative counts, including the terminal count."""
    out = [0]
    for bit in eta:
        out.append(out[-1] + bit)
    return out


def matrix(rows: list[list]) -> fmpq_mat:
    """Convert exact rational rows to a FLINT matrix."""
    return fmpq_mat([[str(v) for v in row] for row in rows])


def determinant(rows: list[list]) -> F:
    """Compute an exact determinant independently of coefficient formulas."""
    return F(str(matrix(rows).det()))


def normalized_rows(s: list[int], r: int) -> list[list[int]]:
    """Form the integer matrix of L777."""
    return [
        [
            2 ** (s[j - k] - s[j - 2 * r]) * 3 ** (s[j] - s[j - k])
            for k in range(2 * r + 1)
        ]
        for j in range(2 * r + 1, 3 * r + 1)
    ]


def positive_anchor(eta: list | tuple) -> tuple[int, int, int]:
    """Invert the literal shortcut carry and choose a positive representative."""
    bits = [bit for e in eta for d in (2 + e, 2, 2) for bit in [1] * d + [0]]
    carry, odds = 0, 0
    for j, bit in enumerate(bits):
        carry = 3**bit * carry + bit * (1 << j)
        odds += bit
    modulus = 1 << len(bits)
    y = -carry * pow(3**odds, -1, modulus) % modulus
    return y + 1 + modulus, len(bits), odds


def check_schedules(checker: Checker, quick: bool) -> None:
    """Compare literal sorted unions, cross counts, endpoints and depth maps."""
    cases = [(2, 2, 1, 1, 0), (3, 3, 1, 1, 2), (3, 5, 2, 3, 0), (5, 6, 3, 4, 1)]
    if quick:
        cases = cases[:2]
    size = 3 if quick else 5
    for m, p, delta, b, h in cases:
        aa = [h + m * k * (k - 1) // 2 + p * k for k in range(size)]
        bb = [h + b + m * k * (k - 1) // 2 + (p + delta) * k for k in range(size)]
        events = sorted(aa + bb)
        checker.check(
            'strict interlacing',
            events == [j for pair in zip(aa, bb, strict=True) for j in pair],
        )
        eta = [int(j in events) for j in range(events[-1] + 1)]
        s = counts(eta)
        checker.check(
            'exclusive cross counts',
            all(s[a] == 2 * k and s[bb[k]] == 2 * k + 1 for k, a in enumerate(aa)),
        )
        psi = sum((X**j * T ** s[j] for j in range(1, len(eta) + 1)), F(0))
        ev = sum((X**j * T ** s[j] for j in events), F(0))
        reduced = X**h * sum(
            (
                X ** (m * k * (k - 1) // 2)
                * ((T**2 * X**p) ** k + T * X**b * (T**2 * X ** (p + delta)) ** k)
                for k in range(size)
            ),
            F(0),
        )
        wrong = X**h * sum(
            (
                X ** (m * k * (k - 1) // 2)
                * ((T * X**p) ** k + T * X**b * (T * X ** (p + delta)) ** k)
                for k in range(size)
            ),
            F(0),
        )
        checker.check(
            'finite endpoint identity',
            (1 - X) * psi == X + (T - 1) * X * ev - X ** (len(eta) + 1) * T ** s[-1],
        )
        checker.check('exact interlaced reduction', ev == reduced)
        checker.check('missing cross-count mutation fails', ev != wrong)
        spans = [events[k + 2] - events[k] for k in range(len(events) - 2)]
        checker.check('three-event spans are distinct', len(spans) == len(set(spans)))
        z0, clock, _ = positive_anchor(eta)
        z = F(z0)
        for e in eta:
            for depth in (2 + e, 2, 2):
                checker.check(
                    'literal depth and integrality',
                    z.denominator == 1 and valuation(z) == depth,
                )
                z = (3**depth * z + 2**depth) / 2 ** (depth + 1)
        checker.check(
            'literal macro telescope', z0 == X ** len(eta) * T ** s[-1] * z - C * psi
        )
        checker.check(
            'literal cylinder seed', residue(-C * psi, clock) == z0 % (1 << clock)
        )
    print(f'Checked {len(cases)} interlaced schedules with literal cumulative counts.')


def common_pair(n: int, m: int, p: int, delta: int, *, wrong: bool = False) -> tuple:
    """Construct the common product and its direct convolutions."""
    q = X**m
    points = [T**2 * X**p, T**2 * X ** (p + delta)]
    roots = [F(1)]
    for u in points:
        for s in range(2 * n + 1, 3 * n + 1):
            roots = multiply(roots, [1, -u * q**s])
    qq = [
        a * q ** (-k * (k + 1) // 2 + (k if wrong else 0)) for k, a in enumerate(roots)
    ]
    conv = [
        multiply(qq, [q ** (j * (j - 1) // 2) * u**j for j in range(3 * n + 5)])[
            : 3 * n + 5
        ]
        for u in points
    ]
    return q, points, qq, conv


def check_pairs(checker: Checker, quick: bool) -> None:
    """Check simultaneous order, exact clearing, norms and evaluated valuation."""
    levels = range(1, 3 if quick else 6)
    cases = 0
    for n, (m, p, delta, b) in product(
        levels, [(2, 2, 1, 1), (3, 5, 2, 3), (5, 6, 3, 4)]
    ):
        q, us, qq, conv = common_pair(n, m, p, delta)
        dd = 3 * m * n * n + (2 * p + delta) * n
        lam = 3 ** (4 * n) * 729**dd
        pp = [cc[: 2 * n + 1] for cc in conv]
        checker.check(
            'common formal zero window',
            all(v == 0 for cc in conv for v in cc[2 * n + 1 : 3 * n + 1]),
        )
        checker.check(
            'all denominators clear',
            all((lam * v).denominator == 1 for poly in [qq, *pp] for v in poly),
        )
        checker.check(
            'exact top denominator',
            qq[-1] == T ** (4 * n) * X**dd and qq[-1].denominator == lam,
        )
        checker.check(
            'unscaled coefficient norms',
            sum(map(abs, qq)) < 2 ** (2 * n)
            and all(sum(map(abs, poly)) < 2 ** (2 * n + 1) for poly in pp),
        )
        db, eb = 3 * 729**b, 2 * 512**b
        qhat = [db * lam * v for v in qq]
        phat = [lam * (db * a + eb * z) for a, z in zip(*pp, strict=True)]
        checker.check(
            'combined integral height',
            all(v.denominator == 1 for v in qhat + phat)
            and sum(map(abs, qhat + phat)) < (3 * db + 2 * eb) * 2 ** (2 * n) * lam,
        )
        checker.check('odd denominator evaluation', valuation(sum(qhat)) == 0)
        vv = 9 * m * n * (7 * n + 1) // 2 + (2 + 9 * p) * (3 * n + 1) + 9 * delta * n
        for i in (0, 1):
            checker.check(
                'first component valuation',
                valuation(conv[i][3 * n + 1]) == vv + i * 9 * delta * (n + 1),
            )
            for ell in range(2 * n, 3 * n + 5):
                rhs = q ** (ell * (ell - 1) // 2) * us[i] ** ell
                for u in us:
                    for s in range(2 * n + 1, 3 * n + 1):
                        rhs *= 1 - (u / us[i]) * q ** (s - ell)
                checker.check('literal convolution versus product', conv[i][ell] == rhs)
        combined = [a + T * X**b * z for a, z in zip(*conv, strict=True)]
        checker.check(
            'combined least coefficient', valuation(combined[3 * n + 1]) == vv
        )
        checker.check(
            'later coefficients have larger valuation',
            all(valuation(combined[j]) > vv for j in range(3 * n + 2, 3 * n + 5)),
        )
        precision = vv + 8
        remainders = []
        for i, u in enumerate(us):
            theta, j = 0, 0
            while 9 * m * j * (j - 1) // 2 + (2 + 9 * (p + i * delta)) * j < precision:
                theta += residue(q ** (j * (j - 1) // 2) * u**j, precision)
                j += 1
            checker.check(
                'certified omitted series tail',
                valuation(q ** (j * (j - 1) // 2) * u**j) >= precision,
            )
            remainders.append(
                (residue(sum(qq), precision) * theta - residue(sum(pp[i]), precision))
                % (1 << precision)
            )
        rem = (
            db * lam * (remainders[0] + residue(T * X**b, precision) * remainders[1])
        ) % (1 << precision)
        checker.check(
            'cleared evaluated remainder nonzero', rem != 0 and valuation(rem) == vv
        )
        margin = F(3 * m, 2) * n * n + (F(9 * m, 2) + 7 * p - delta - 4) * n + 2 + 9 * p
        checker.check(
            'exact positive height margin',
            vv - (10 * dd + 10 * n) == margin and margin > 0,
        )
        cases += 1
    _, _, _, wrong = common_pair(1, 2, 2, 1, wrong=True)
    _, _, correct, _ = common_pair(1, 2, 2, 1)
    checker.check('wrong quadratic undo fails', any(cc[3] for cc in wrong))
    checker.check(
        'missing t denominator fails', (729**11 * correct[-1]).denominator == 3**4
    )
    checker.check('declared pair coverage', cases == (6 if quick else 15))
    print(f'Checked {cases} simultaneous pairs and certified evaluated remainders.')


def check_uniform(checker: Checker, quick: bool) -> None:
    """Check all declared normalized rows and finite positive forcing forms."""
    cases = 0
    for r in range(1, 3 if quick else 4):
        for eta in product((0, 1), repeat=3 * r):
            s = counts(eta)
            rows = normalized_rows(s, r)
            w = max(s[j] - s[j - 2 * r] for j in range(2 * r + 1, 3 * r + 1))
            for j, row in zip(range(2 * r + 1, 3 * r + 1), rows, strict=True):
                for k, value in enumerate(row):
                    checker.check(
                        'exact integer row normalization',
                        value == F(3 ** s[j], 2 ** s[j - 2 * r]) * T ** s[j - k]
                        and 1 <= value <= 3**w,
                    )
            cases += 1
    checker.check('declared prefix coverage', cases == (72 if quick else 584))
    s = counts([1, 1, 1])
    wrong = [3 ** s[3] * T ** s[3 - k] for k in range(3)]
    checker.check(
        'omitted row denominator fails the entry bound',
        max(wrong) > 3**2 and max(normalized_rows(s, 1)[0]) <= 3**2,
    )
    for eta in product((0, 1), repeat=4):
        s = counts(eta)
        row = normalized_rows(s, 1)[0]
        common = gcd(row[0], row[1])
        qq = [F(row[1] // common), F(-row[0] // common), F(0)]
        conv = multiply(qq, [T**v for v in s])
        delta = 3 ** s[2]
        qhat, phat = [delta * v for v in qq], [delta * v for v in conv[:3]]
        w = s[3] - s[1]
        budget = 3**2 * 4 * 3 ** (w + s[2])
        checker.check(
            'short vector, order and integral norm',
            max(map(abs, qq)) <= 3 * 3**w
            and conv[3] == 0
            and all(v.denominator == 1 for v in qhat + phat)
            and sum(map(abs, qhat + phat)) <= budget,
        )
        z0, _, _ = positive_anchor(eta)
        z = F(z0)
        for e in eta:
            for depth in (2 + e, 2, 2):
                checker.check(
                    'finite realizer literal depth',
                    z.denominator == 1 and valuation(z) == depth,
                )
                z = (3**depth * z + 2**depth) / 2 ** (depth + 1)
        aa = 217 - 128 * z0
        integer = 729**2 * (aa * evaluate(qhat) - 217 * evaluate(phat))
        checker.check(
            'finite forcing valuation and integrality',
            integer.denominator == 1
            and (integer == 0 or valuation(integer) >= 36 + s[2]),
        )
        checker.check(
            'finite forcing height',
            abs(integer) <= (abs(aa) + 217) * 729**2 * sum(map(abs, qhat + phat)),
        )
    checker.check('uniform exponential budget comparison', 3**16 < 2**26 < 2**27)
    print(f'Checked {cases} arbitrary prefixes and 16 literal positive finite forms.')


def check_dimension_limit(checker: Checker) -> None:
    """Check exact denominator and valuation exponents at three and four streams."""
    for streams, n in product((3, 4), (1, 2)):
        m, p = streams, streams
        q = X**m
        points = [T**streams * X ** (p + i) for i in range(streams)]
        roots = [F(1)]
        for u in points:
            for s in range(streams * n + 1, (streams + 1) * n + 1):
                roots = multiply(roots, [1, -u * q**s])
        qq = [a * q ** (-k * (k + 1) // 2) for k, a in enumerate(roots)]
        ell = (streams + 1) * n + 1
        conv = multiply(
            qq, [q ** (j * (j - 1) // 2) * points[0] ** j for j in range(ell + 1)]
        )
        dd = m * streams * (streams + 1) * n * n // 2 + n * sum(
            p + i for i in range(streams)
        )
        vv = (
            9 * m * ((streams * streams + streams + 1) * n * n + n) // 2
            + (streams + 9 * p) * ell
            + 9 * n * sum(range(streams))
        )
        checker.check(
            'multistream common zero window',
            all(v == 0 for v in conv[streams * n + 1 : ell]),
        )
        checker.check('multistream first valuation', valuation(conv[ell]) == vv)
        checker.check(
            'multistream exact top denominator',
            qq[-1].denominator == 3 ** (streams * streams * n) * 729**dd,
        )
    checker.check('three-stream margin positive', 3**72 < 2**117)
    checker.check('four-stream margin negative', 3**120 > 2**189)


def check_hankel(checker: Checker, quick: bool) -> None:
    """Check delayed-defect determinants and the exact escape functional."""
    defects = 0
    for m, delay in product(range(1, 3 if quick else 4), range(3 if quick else 5)):
        size = m + delay + 1
        values = [sum(a**j for a in range(1, m + 1)) for j in range(2 * size - 1)]
        values[2 * m + delay] += 1
        hmat = [[values[i + j] for j in range(m)] for i in range(m)]
        coeffs = matrix(hmat).solve(matrix([[values[i + m]] for i in range(m)]))
        cc = [F(str(coeffs[k, 0])) for k in range(m)]
        residual = [
            values[j + m] - sum(cc[k] * values[j + k] for k in range(m))
            for j in range(m + delay + 1)
        ]
        checker.check(
            'exact delayed first defect',
            all(v == 0 for v in residual[:-1]) and residual[-1] == 1,
        )
        expected = (
            (-1) ** (delay * (delay + 1) // 2)
            * determinant(hmat)
            * residual[-1] ** (delay + 1)
        )
        checker.check(
            'Hankel defect determinant identity',
            determinant([[values[i + j] for j in range(size)] for i in range(size)])
            == expected
            != 0,
        )
        defects += 1
    eta = list(map(int, '00101101100010'))
    ss = counts(eta)
    escapes = 0
    for r in range(1, 5):
        d, aa = 2 * r, 217 - 128 * 4
        bs = [T**v for v in ss]
        gs = [
            X ** (-j) * (217 * sum((bs[k] * X**k for k in range(j + 1)), F(0)) - aa)
            for j in range(3 * r + 1)
        ]
        hh = determinant([[gs[i + j] for j in range(r + 1)] for i in range(r + 1)])
        if hh == 0:
            continue
        rows = normalized_rows(ss, r)
        pivot = next(
            cols
            for cols in combinations(range(d + 1), r)
            if determinant([[row[k] for k in cols] for row in rows])
        )
        base = [[row[k] for k in pivot] for row in rows]
        det = determinant(base)
        found = False
        for free in (k for k in range(d + 1) if k not in pivot):
            qq = [F(0)] * (d + 1)
            qq[free] = det
            for i, k in enumerate(pivot):
                modified = [row[:] for row in base]
                for j in range(r):
                    modified[j][i] = rows[j][free]
                qq[k] = -determinant(modified)
            pp = multiply(qq, bs)[: d + 1]
            form = aa * evaluate(qq) - 217 * evaluate(pp)
            convg = multiply(qq, gs)
            checker.check(
                'cofactor vector integral and in kernel',
                all(v.denominator == 1 for v in qq)
                and all(
                    sum(v * qv for v, qv in zip(row, qq, strict=True)) == 0
                    for row in rows
                ),
            )
            w = max(ss[j] - ss[j - d] for j in range(d + 1, 3 * r + 1))
            checker.check(
                'actual cofactor height bound',
                max(map(abs, qq)) <= factorial(r) * 3 ** (w * r),
            )
            checker.check(
                'evaluation is augmented coefficient', convg[d] == -(X ** (-d)) * form
            )
            checker.check(
                'augmented row recurrence',
                all(convg[j] == convg[j - 1] / X for j in range(d + 1, 3 * r + 1)),
            )
            integer = 729**d * 3 ** ss[d] * form
            checker.check(
                'escape functional clears integrally', integer.denominator == 1
            )
            found |= bool(form)
        checker.check('nonzero Hankel level has an escaping integer direction', found)
        escapes += 1
    checker.check('Hankel escape examples executed', escapes > 0)
    print(f'Checked {defects} delayed Hankel defects and {escapes} escaping levels.')


def reduced_rows(bs: list[F]) -> list[list[list[int]]]:
    """Reduce the rational two-row module, then clear primitive integer rows."""
    order = len(bs)
    ff = fmpq_poly([fmpq(v.numerator, v.denominator) for v in bs])
    rows = [[fmpq_poly([0] * order + [1]), fmpq_poly([0])], [ff, fmpq_poly([1])]]

    def pivot(row: list) -> tuple[int, int]:
        degrees = [int(poly.degree()) for poly in row]
        return max(degrees), int(degrees[1] >= degrees[0])

    while pivot(rows[0])[1] == pivot(rows[1])[1]:
        d0, pos = pivot(rows[0])
        d1, _ = pivot(rows[1])
        high, low = (0, 1) if d0 >= d1 else (1, 0)
        dh, _ = pivot(rows[high])
        dl, _ = pivot(rows[low])
        multiplier = fmpq_poly(
            [0] * (dh - dl) + [rows[high][pos][dh] / rows[low][pos][dl]]
        )
        old_measure = 2 * dh + pos
        rows[high] = [
            a - multiplier * b for a, b in zip(rows[high], rows[low], strict=True)
        ]
        new_degree, new_pos = pivot(rows[high])
        if 2 * new_degree + new_pos >= old_measure:
            raise ValueError('polynomial row reduction failed to descend')
    out = []
    for row in rows:
        coeffs = [[F(str(v)) for v in poly] for poly in row]
        den = lcm(*(v.denominator for poly in coeffs for v in poly))
        ints = [[int(v * den) for v in poly] for poly in coeffs]
        content = gcd(*(v for poly in ints for v in poly))
        out.append([[v // content for v in poly] for poly in ints])
    return out


def check_normal_pairs(checker: Checker, quick: bool) -> None:
    """Check the source-only adjugate pairs, clearing, and primitive determinant."""
    ss = counts(list(map(int, '00101101100010')))
    bs = [T**v for v in ss]
    cases = 0
    for size in range(1, 5 if quick else 8):
        den = 3 ** ss[2 * size - 1]
        rows = [[den * bs[size + i - k] for k in range(size)] for i in range(size)]
        det = determinant(rows)
        if det == 0:
            continue
        checker.check(
            'normal-index matrix integral',
            all(v.denominator == 1 for row in rows for v in row),
        )
        rhs = [
            [-den * bs[i] for i in range(size)],
            [F(den * int(i == 0)) for i in range(size)],
        ]
        qa, qb = [], []
        for out, column in zip((qa, qb), rhs, strict=True):
            for k in range(size):
                replaced = [row[:] for row in rows]
                for i in range(size):
                    replaced[i][k] = column[i]
                out.append(determinant(replaced))
        qa.append(det)
        ca, cb = multiply(qa, bs), multiply(qb, bs)
        pa, pb = ca[:size], cb[: size + 1]
        checker.check(
            'adjugate pairs have full order',
            all(v == 0 for v in ca[size : 2 * size])
            and cb[size] == det
            and all(v == 0 for v in cb[size + 1 : 2 * size]),
        )
        delta = 3 ** ss[size]
        integral = []
        for numerator, denominator in ((pa, qa), (pb, qb)):
            row = [[delta * v for v in numerator], [delta * v for v in denominator]]
            checker.check(
                'normal pair clears all numerator coefficients',
                all(v.denominator == 1 for poly in row for v in poly),
            )
            ints = [[int(v) for v in poly] for poly in row]
            bound = (size + 1) * (size + 2) * factorial(size) * den**size * delta
            checker.check(
                'explicit normal-pair height loss',
                sum(abs(v) for poly in ints for v in poly) <= bound,
            )
            content = gcd(*(v for poly in ints for v in poly))
            integral.append([[v // content for v in poly] for poly in ints])
        (pa, qa), (pb, qb) = integral
        monomial = fmpq_poly(pa) * fmpq_poly(qb) - fmpq_poly(pb) * fmpq_poly(qa)
        checker.check(
            'primitive normal-pair determinant',
            monomial.degree() == 2 * size
            and all(monomial[i] == 0 for i in range(2 * size))
            and monomial[2 * size] != 0,
        )
        aa = 217 - 128 * 4
        checker.check(
            'normal pairs cannot both fail evaluation escape',
            aa * evaluate(qa) != 217 * evaluate(pa)
            or aa * evaluate(qb) != 217 * evaluate(pb),
        )
        if size >= 5:
            r = (size + 1) // 2
            checker.check(
                'normal-pair degree and order interface',
                max(len(poly) for row in integral for poly in row) - 1 <= 2 * r
                and 2 * size >= 3 * r + 1,
            )
        cases += 1
    checker.check('normal-index construction executed', cases > 0)
    print(f'Checked {cases} source-only normal-index integral pair constructions.')


def bezout(a: int, b: int) -> tuple[int, int, int]:
    """Return the positive gcd and an exact pair of Bezout coefficients."""
    old_r, rr, old_s, ss, old_t, tt = a, b, 1, 0, 0, 1
    while rr:
        quotient = old_r // rr
        old_r, rr = rr, old_r - quotient * rr
        old_s, ss = ss, old_s - quotient * ss
        old_t, tt = tt, old_t - quotient * tt
    if old_r < 0:
        old_r, old_s, old_t = -old_r, -old_s, -old_t
    return old_r, old_s, old_t


def check_normal_plane(checker: Checker, quick: bool) -> None:
    """Replay the one retained saturated-plane obstruction, with no search."""
    if quick:
        print('Quick mode omits the degree-256 saturated-plane replay.')
        return
    path = Path(__file__).parent / 'assets' / 'normal_plane_obstruction.json'
    witness = json.loads(path.read_text())
    size = witness['s']
    eta = list(map(int, witness['eta_prefix']))
    checker.check('plane witness length', size == 256 and len(eta) == 2 * size - 1)
    ss = counts(eta)
    checker.check('plane witness cumulative count', ss[size] == witness['count_at_s'])
    bs = [T**v for v in ss]
    rows = reduced_rows(bs)
    ff = fmpq_poly([fmpq(v.numerator, v.denominator) for v in bs])
    for pp, qq in rows:
        remainder = fmpq_poly(qq) * ff - fmpq_poly(pp)
        checker.check(
            'plane row order', all(remainder[j] == 0 for j in range(2 * size))
        )
        checker.check('plane row degree', max(len(pp), len(qq)) - 1 == size)
    (pa, qa), (pb, qb) = rows
    determinant_poly = fmpq_poly(pa) * fmpq_poly(qb) - fmpq_poly(pb) * fmpq_poly(qa)
    checker.check(
        'full order-module determinant',
        determinant_poly.degree() == 2 * size
        and all(determinant_poly[j] == 0 for j in range(2 * size))
        and determinant_poly[2 * size] != 0,
    )
    flat = [
        [value for poly in row for value in poly + [0] * (size + 1 - len(poly))]
        for row in rows
    ]
    uu, vv = flat
    checker.check(
        'literal primitive row norms',
        [sum(abs(value) for value in row) for row in flat]
        == witness['primitive_row_norms'],
    )
    common, pairing = 0, 0
    for u_i, v_i in zip(uu, vv, strict=True):
        common, cc, dd = bezout(common, u_i)
        pairing = cc * pairing + dd * v_i
    checker.check('primitive first row', common == 1)
    difference = [v_i - pairing * u_i for u_i, v_i in zip(uu, vv, strict=True)]
    index = gcd(*difference)
    checker.check('exact saturation index', index == witness['saturation_index'])
    pairing %= index
    difference = [v_i - pairing * u_i for u_i, v_i in zip(uu, vv, strict=True)]
    checker.check(
        'integral saturation', all(value % index == 0 for value in difference)
    )
    ww = [value // index for value in difference]
    square_area = (
        sum(value**2 for value in uu) * sum(value**2 for value in ww)
        - sum(u_i * w_i for u_i, w_i in zip(uu, ww, strict=True)) ** 2
    )
    checker.check(
        'saturated area certificate',
        square_area == witness['saturated_area_squared'] and square_area > 0,
    )
    checker.check('area size', square_area.bit_length() == 9558)
    checker.check(
        'full two-row forcing budget impossible at this index',
        square_area * 729 ** (4 * size) > 2 ** (4 * (18 * size + ss[size])),
    )
    anchor, _, _ = positive_anchor(eta)
    for bit in eta:
        for depth in (2 + bit, 2, 2):
            checker.check(
                'height witness literal finite depth', valuation(anchor) == depth
            )
            anchor = F(3**depth * anchor + 2**depth, 2 ** (depth + 1))
            checker.check(
                'height witness positive integer anchor',
                anchor > 0 and anchor.denominator == 1,
            )
    print('Checked the retained degree-256 saturated-plane height obstruction.')


def check_periodic_seeds(checker: Checker) -> None:
    """Compare finite-prefix geometric seeds with their exact 2-adic truncations."""
    precision = 160
    for prefix in ((), (1, 0, 1)):
        for period in ((0,), (1,), (0, 1), (0, 1, 1)):
            initial_counts = counts(prefix)
            period_counts = counts(period)
            initial = sum(
                (X**j * T ** initial_counts[j] for j in range(len(prefix))), F(0)
            )
            block = sum(
                (X**j * T ** period_counts[j] for j in range(len(period))), F(0)
            )
            ratio = X ** len(period) * T ** period_counts[-1]
            value = initial + X ** len(prefix) * T ** initial_counts[-1] * block / (
                1 - ratio
            )
            checker.check('periodic seed is negative', F(217, 128) * (1 - value) < 0)
            checker.check(
                'geometric tail converges in both norms',
                0 < ratio < 1 and valuation(ratio) > 0,
            )
            eta = list(prefix) + list(period) * 20
            ss = counts(eta)
            cutoff = next(j for j in range(len(ss)) if 9 * j + ss[j] >= precision)
            truncated = sum((X**j * T ** ss[j] for j in range(cutoff)), F(0))
            checker.check(
                'periodic rational evaluation matches 2-adic sum',
                residue(value - truncated, precision) == 0,
            )
    print('Checked eight eventually periodic source seeds, all negative.')


def check_witnesses(checker: Checker) -> None:
    """Replay both literal witnesses, including the failed selector and its repair."""
    data = json.loads(
        (Path(__file__).parent / 'assets' / 'weighted_witnesses.json').read_text()
    )
    wit = data['interlaced']
    eta = [int(j in wit['events']) for j in range(wit['prefix_length'])]
    m, p, delta, b, h = (wit[key] for key in ('m', 'p', 'delta', 'b', 'h'))
    expected = sorted(
        [h + m * k * (k - 1) // 2 + p * k for k in range(4)]
        + [h + b + m * k * (k - 1) // 2 + (p + delta) * k for k in range(4)]
    )
    checker.check(
        'literal interlaced event witness',
        wit['events'] == expected and wit['prefix_length'] < h + 6 * m + 4 * p,
    )
    z0, clock, odds = positive_anchor(eta)
    checker.check(
        'literal interlaced witness clocks',
        clock == wit['clock'] and odds == wit['odd_steps'],
    )
    _, _, qq, conv = common_pair(wit['degree'], m, p, delta)
    checker.check(
        'base simultaneous polynomial',
        qq == [1, -(T**2) * X**6 * (1 + X), T**4 * X**11],
    )
    lam = 3**4 * 729 ** wit['x_clearing_exponent']
    db, eb = 3 * 729**b, 2 * 512**b
    iq = db * lam * sum(qq)
    ip = lam * (db * sum(conv[0][:3]) + eb * sum(conv[1][:3]))
    integer = 3 * 729**h * (z0 + 4) * iq - 4 * 512**h * ip
    checker.check(
        'finite interlaced integer form',
        integer.denominator == 1
        and integer != 0
        and valuation(integer) == wit['remainder_valuation'] + 9 * h + 2,
    )
    wit = data['positivity']
    eta = list(map(int, wit['eta']))
    ss = counts(eta)
    bs = [T**v for v in ss]
    qq, pp = wit['q'], wit['p']
    q2, p2 = wit['second_q'], wit['second_p']
    r, order = wit['level'], wit['order']
    checker.check(
        'canonical normalized system nonsingular',
        determinant([[bs[j - k] for k in range(1, 8)] for j in range(8, 15)]) != 0,
    )
    checker.check(
        'positivity witness coprime', fmpq_poly(pp).gcd(fmpq_poly(qq)).degree() == 0
    )
    checker.check(
        'literal real evaluations',
        evaluate(qq) == F(*wit['q_at_x']) < 0 < evaluate(pp) == F(*wit['p_at_x']),
    )
    checker.check(
        'negative quotient is not a forced integer seed',
        (217 * (1 - evaluate(pp) / evaluate(qq)) / 128).denominator != 1,
    )
    checker.check(
        'canonical pair fails sufficient real separation',
        abs(evaluate(qq)) <= sum(map(abs, qq)) * X ** (3 * r),
    )
    for pair, norm in zip(((pp, qq), (p2, q2)), wit['norms'], strict=True):
        numerator, denominator = pair
        conv = multiply(denominator, bs)
        checker.check(
            'retained pair exact formal order',
            conv[: len(numerator)] == numerator
            and all(v == 0 for v in conv[len(numerator) : order]),
        )
        checker.check(
            'retained pair degree and height',
            max(len(numerator), len(denominator)) - 1 <= 2 * r
            and sum(map(abs, numerator + denominator)) == norm <= wit['budget'],
        )
    w = max(ss[j] - ss[j - 2 * r] for j in range(2 * r + 1, 3 * r + 1))
    checker.check(
        'actual weighted budget',
        (2 * r + 1) ** 2 * (2 * r + 2) * 3 ** (w + ss[2 * r]) == wit['budget'],
    )
    dd = fmpq_poly(pp) * fmpq_poly(q2) - fmpq_poly(p2) * fmpq_poly(qq)
    checker.check(
        'primitive integral monomial determinant',
        dd == fmpq_poly([0] * order + [wit['determinant_coefficient']]),
    )
    checker.check(
        'exact two-generator reduction', reduced_rows(bs) == [[pp, qq], [p2, q2]]
    )
    bad = pp[:]
    bad[0] += 1
    checker.check('numerator mutation fails order', multiply(qq, bs)[0] != bad[0])
    print(
        'Checked the interlaced witness and canonical-positivity failure with its two-row repair.'
    )


def main() -> int:
    """Run the declared exact coverage, preserving failure under python -O."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    check_schedules(checker, args.quick)
    check_pairs(checker, args.quick)
    check_uniform(checker, args.quick)
    check_dimension_limit(checker)
    check_hankel(checker, args.quick)
    check_normal_pairs(checker, args.quick)
    check_normal_plane(checker, args.quick)
    check_periodic_seeds(checker)
    check_witnesses(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
