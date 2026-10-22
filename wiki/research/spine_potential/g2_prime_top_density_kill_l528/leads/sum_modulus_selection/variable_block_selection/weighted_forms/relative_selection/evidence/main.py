"""Exact finite checks for relative quotient selection and reciprocal controls.

Integer, Fraction and exact FLINT arithmetic; one FLINT thread. From the
repository root: uv run --no-sync python -O <this path>. Expected runtime
a few seconds. No files are written. --quick reduces the row-bound and
binary-prefix grids, preserving all named failure witnesses. Required
helpers are the sibling jet_selection and root_division evidence modules.
No finite grid proves uniform selection or an infinite positive realizer.
"""

from __future__ import annotations

from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from math import comb, gcd
from pathlib import Path

from flint import ctx, fmpq, fmpq_mat, fmpq_poly, fmpz_poly

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[1] / 'jet_selection' / 'evidence' / 'main.py'
SPEC = spec_from_file_location('relative_selection_jet_helpers', SOURCE)
if SPEC is None or SPEC.loader is None:
    raise ImportError(f'cannot load declared helper {SOURCE}')
jet = module_from_spec(SPEC)
SPEC.loader.exec_module(jet)
ev = jet.ev
ctx.threads = 1


def norm(v):
    return max(map(abs, v), default=0)


def coordinates(q, lift):
    ev.require(q.degree() < len(lift), 'coordinate degree overflow')
    ev.require(all(int(q[k]) % z == 0 for k, z in enumerate(lift)), 'nonintegral lift')
    return [int(q[k]) // z for k, z in enumerate(lift)]


def nearest(z):
    return (2 * z.numerator + z.denominator) // (2 * z.denominator)


def one_event(r, s):
    x = fmpz_poly([0, 1])
    bq, bp = 3 * (1 - x), 3 - x**s
    tq, tp = 2 * x**s - 3, fmpz_poly([-3] * s)
    bits = tuple(int(j == s - 1) for j in range(3 * r))
    data = ev.centered_data(bits, r)
    ev.require(
        data[1] == [3 if k <= r else 2 for k in range(2 * r + 1)], 'one-event factors'
    )
    return x, (bq, bp), (tq, tp), data, bits


def check_rows(checker, quick):
    count = 0
    upper = 65 if quick else 257
    for r in range(9, upper):
        n, d, a = 2 * r + 1, 2 * r, 2 * r + (r + 1) // 2
        good = True
        for e in range(1, (r - 1) // 8 + 1):
            sigma = r * r // 4 + e * ((r + 1) // 2) + e * (e - 1) // 2
            g = F(r, 4) + F(e, 2) + F(e * e, 2 * r)
            good = good and (
                sigma == sum(abs(j - a) for j in range(d - e + 1, 3 * r + 1))
                and sigma <= r * g
                and 4 * g >= r + e
                and g < F(41 * r, 128)
                and 3211**e * n**4 * 3**r < n**8 * 3 ** (2 * r)
            )
            count += 1
        checker.check(f'low-space count and paid inclusion r={r}', good)
    checker.check(
        'row-bound parameter coverage',
        count == sum((r - 1) // 8 for r in range(9, upper)),
    )
    for r in (9, 17):
        for bits in ((0,) * (3 * r), (1,) * (3 * r), ev.source_prefix()[: 3 * r]):
            counts, lift, b, _, a, m, _ = ev.centered_data(bits, r)
            e, top = (r - 1) // 8, 2 * r - (r - 1) // 8
            rows = []
            for j in range(top + 1, 3 * r + 1):
                z = j - a
                scale = (
                    F(3 ** (m + z), 2 ** counts[a])
                    if z >= 0
                    else F(2) ** (-counts[a] - z) * 3**m
                )
                row = []
                for k in range(top + 1):
                    t = counts[j - k] - counts[a - k]
                    entry = 2**t * 3 ** (z - t) if z >= 0 else 2 ** (-z + t) * 3 ** (-t)
                    checker.check(
                        'actual added-row normalization',
                        entry == scale * lift[k] * b[j - k],
                    )
                    row.append(entry)
                rows.append(row)
            # These primitive rational generators are not asserted saturated.
            for vshort in ev.nullspace(rows, top + 1):
                v = vshort + [0] * e
                q, p = ev.pair(v, lift, b)
                checker.check(
                    'all numerator degree equations retained',
                    all(z == 0 for z in p[top + 1 :]),
                )
                u = v
                for _ in range(e):
                    u = jet.banded_once(u, lift)
                qu, pu = ev.pair(u, lift, b)
                multiplier = fmpz_poly([-1024, 1458]) ** e
                checker.check(
                    'exact low-space multiplication',
                    fmpz_poly(qu) == multiplier * fmpz_poly(q)
                    and fmpz_poly(pu) == multiplier * fmpz_poly(p),
                )
                checker.check(
                    'banded multiplication norm', norm(u) <= 3211**e * norm(v)
                )


def check_relative_repairs(checker):
    for h, e in ((8, 1), (62, 1), (8, 2), (32, 2)):
        r, s = 2 * h + 2 * e + 1, 3 * h + 3 * e + 2
        x, (bq, bp), (tq, tp), data, _ = one_event(r, s)
        lift, c = data[1], 729 * x - 512
        if e == 1:
            correction = fmpz_poly([729**i * 512 ** (h - 1 - i) for i in range(h)])
            divisor = 512**h
            vq, vp = correction * bq - divisor * tq, correction * bp - divisor * tp
            wq, wp = -tq, -tp
        else:
            alpha, modulus = 1 + x**h, 729**h + 512**h
            f = fmpz_poly(
                [
                    729**h * (729**h + (h + 1) * 512**h),
                    -h * 512 ** (h - 1) * 729 ** (h + 1),
                ]
            )
            correction, rem = divmod(modulus**2 - f * alpha, c**2)
            checker.check('integral interpolation remainder', not rem)
            divisor = 729**h
            reduced = fmpz_poly([int(z) // divisor for z in f])
            checker.check('relative divisor is exact', divisor * reduced == f)
            vq, vp = correction * bq - 4 * f * tq, correction * bp - 4 * f * tp
            wq, wp = -4 * reduced * tq, -4 * reduced * tp
        v, w = coordinates(vq, lift), coordinates(wq, lift)
        rounded = fmpz_poly([nearest(F(int(z), divisor)) for z in correction])
        rq, rp = wq + rounded * bq, wp + rounded * bp
        vr = coordinates(rq, lift)
        checker.check(
            'integral relative class identity',
            vq - divisor * wq == correction * bq
            and vp - divisor * wp == correction * bp,
        )
        checker.check('naive scalar division rejected', any(z % divisor for z in v))
        checker.check(
            'whole vector primitive',
            gcd(*v) == 1 and gcd(*(int(z) for z in vq), *(int(z) for z in vp)) == 1,
        )
        for k in range(correction.degree() + 1):
            checker.check(
                'short correction generator', norm(coordinates(x**k * bq, lift)) == 1
            )
        bound = F(norm(v), divisor) + F(correction.degree() + 1, 2)
        h4 = (2 * r + 1) ** 16 * 3 ** (4 * r)
        checker.check(
            'integral rounded lift meets paid height',
            norm(vr) <= bound <= h4 and norm(w) <= h4,
        )
        ell_v, ell_w, ell_r = bq * vp - bp * vq, bq * wp - bp * wq, bq * rp - bp * rq
        checker.check(
            'functional scales and rounding preserves it',
            ell_v == divisor * ell_w and ell_r == ell_w,
        )
        checker.check(
            'quotient functional nonzero', jet.jet(list(ell_w), 0, ell_w.degree()) != 0
        )
        for q, p in ((vq, vp), (wq, wp), (rq, rp)):
            checker.check(
                'relative lift degree and order',
                max(q.degree(), p.degree()) <= 2 * r - e
                and all((q * bp - p * bq)[j] == 0 for j in range(3 * r + 1)),
            )
        if (h, e) == (32, 2):
            checker.check(
                'two-jet exact height comparison',
                norm(v).bit_length() == 611
                and norm(w).bit_length() == 307
                and h4.bit_length() == 552,
            )


def check_higher_jets(checker):
    cases = 0
    for e in (2, 3, 4, 8):
        for h in (16, 32, 64, 128):
            r, s = 2 * h + 2 * e + 1, 3 * h + 3 * e + 2
            if 8 * e >= r:
                continue
            cases += 1
            x, (bq, bp), (tq, tp), data, bits = one_event(r, s)
            c, lift, alpha = 729 * x - 512, data[1], 1 + x**h
            modulus = 729**h + 512**h
            denominator = modulus**e
            coeffs = [modulus ** (e - 1)]
            for j in range(1, e):
                numerator = -sum(
                    comb(h, k) * 512 ** (h - k) * coeffs[j - k]
                    for k in range(1, min(h, j) + 1)
                )
                checker.check(
                    'integral inverse-series recurrence', numerator % modulus == 0
                )
                coeffs.append(numerator // modulus)
            f = 729**h * sum((coeffs[j] * c**j for j in range(e)), fmpz_poly())
            correction, rem = divmod(denominator - f * alpha, c**e)
            checker.check('exact Hermite division', not rem)
            r0q, r0p = alpha * bq + (2 * c) ** e * tq, alpha * bp + (2 * c) ** e * tp
            vq, vp = correction * bq - 2**e * f * tq, correction * bp - 2**e * f * tp
            checker.check(
                'cleared quotient identity',
                c**e * vq == denominator * bq - f * r0q
                and c**e * vp == denominator * bp - f * r0p,
            )
            checker.check(
                'quotient degrees',
                max(vq.degree(), vp.degree()) <= 2 * r - e and correction.degree() <= h,
            )
            checker.check(
                'normal pair determinant', bq * tp - bp * tq == 2 * x ** (3 * r + 1)
            )
            checker.check(
                'full scalar content removed', gcd(*coordinates(vq, lift)) == 1
            )
            common = gcd(*(int(z) for z in 2**e * f))
            primitive = fmpz_poly([int(z) // common for z in 2**e * f])
            checker.check(
                'primitive projected class', gcd(*(int(z) for z in primitive)) == 1
            )
            gauge = norm(list(map(int, primitive)))
            checker.check(
                'isolated coordinates give exact quotient gauge',
                norm(coordinates(-primitive * tq, lift)) == gauge,
            )
            checker.check(
                'all high coordinates survive corrections',
                all(int(vq[s + j]) // 2 == -(2**e) * int(f[j]) for j in range(h + 1)),
            )
            checker.check(
                'nonzero Hasse functional after clearing',
                jet.jet(list(f), 0, e - 1) == 729 ** (h + e - 1) * modulus ** (e - 1),
            )
            checker.check(
                'cheap all-generator repair',
                r0q - bq - x**h * bq == (2 * c) ** e * tq
                and r0p - bp - x**h * bp == (2 * c) ** e * tp,
            )
            checker.check(
                'cheap repair centered norm', norm(coordinates(2**e * tq, lift)) == 2**e
            )
            if e == 3:
                hpoly = fmpz_poly([int(z) // 729**h for z in f])
                content = gcd(*(int(z) for z in hpoly))
                checker.check(
                    'three-jet bounded residual content',
                    729**h * hpoly == f and content <= 3**12 and 3**12 % content == 0,
                )
                g2 = F(h * 512 ** (h - 2), 2) * ((h + 1) * 512**h - (h - 1) * 729**h)
                lower = F(h * (h - 1) * 512 ** (h - 2) * 729**h, 4)
                checker.check(
                    'three-jet primitive asymptotic lower bound',
                    g2 == coeffs[2]
                    and (h - 1) * 729**h >= 2 * (h + 1) * 512**h
                    and gauge >= abs(g2) >= lower,
                )
            if (e, h) == (3, 32):
                h4 = (2 * r + 1) ** 16 * 3 ** (4 * r)
                checker.check('literal three-jet entire gcd', common == 8 * 3**193)
                checker.check(
                    'three-jet primitive ray exceeds H4',
                    gauge > h4 and gauge.bit_length() == 608 and h4.bit_length() == 565,
                )
                ev.literal_end(checker, bits, ev.positive_anchor(bits))
    checker.check('higher-jet family domain coverage', cases == 15)


def inverse_coefficients(a):
    ev.require(a[0] == 1, 'nonunit constant term')
    result = [F(1)]
    for n in range(1, len(a)):
        result.append(-sum(a[j] * result[n - j] for j in range(1, n + 1)))
    return result


def schur_zero_tail(data):
    data, parameters = list(data), []
    while data:
        gamma = data[0]
        ev.require(abs(gamma) < 1, 'Schur parameter outside strict disk')
        parameters.append(gamma)
        quotient = []
        for k in range(len(data) - 1):
            numerator = data[k + 1] + gamma * sum(
                data[j] * quotient[k - j] for j in range(1, k + 1)
            )
            quotient.append(numerator / (1 - gamma * gamma))
        data = quotient
    x, p, q = fmpq_poly([0, 1]), fmpq_poly(), fmpq_poly([1])
    for gamma in reversed(parameters):
        g = fmpq_poly([fmpq(gamma.numerator, gamma.denominator)])
        p, q = x * p + g * q, q + g * x * p
        common = p.gcd(q)
        p, q = p // common, q // common
        constant = q[0]
        p, q = p / constant, q / constant
    return p, q


def check_reciprocal(checker, quick):
    length_max, count = (6 if quick else 9), 0
    for length in range(1, length_max + 1):
        for bits in product((0, 1), repeat=length):
            b = [F(2, 3) ** s for s in ev.counts(bits)]
            g = inverse_coefficients(b)
            drops = [F(0)] + [b[j - 1] - b[j] for j in range(1, len(b))]
            renewal = [F(1)]
            for n in range(1, len(b)):
                renewal.append(sum(drops[j] * renewal[n - j] for j in range(1, n + 1)))
            checker.check(
                'renewal reciprocal identity and bounds',
                g
                == [renewal[0]]
                + [renewal[j] - renewal[j - 1] for j in range(1, len(b))]
                and all(0 <= u <= 1 for u in renewal),
            )
            checker.check(
                'reciprocal coefficient height and clearing',
                all(
                    abs(z) <= 1 and (3**j * z).denominator == 1 for j, z in enumerate(g)
                ),
            )
            count += 1
    checker.check(
        'binary reciprocal domain coverage', count == 2 ** (length_max + 1) - 2
    )
    checker.check('uniform positivity threshold', 512**7 < 217**2 * 729**5)
    x, point = fmpq_poly([0, 1]), fmpq(512, 729)
    controls = (
        (4, '010110010111'),
        (8, '010110010111101000101101'),
        (19, '0' * 28 + '1' + '0' * 28),
    )
    for r, word in controls:
        bits, d, order = tuple(map(int, word)), 2 * r, 3 * r + 1
        counts, lift, b, _, a, m, _ = ev.centered_data(bits, r)
        g = inverse_coefficients(b)
        scale = 2 ** counts[a] * 3 ** (3 * r)
        q = [scale * z for z in g[: d + 1]]
        u = [q[k] / lift[k] for k in range(d + 1)]
        checker.check(
            'reciprocal centered integral height',
            all(z.denominator == 1 for z in u)
            and norm(u) <= 3 ** (3 * r + m) <= (d + 1) ** 16 * 3 ** (4 * r),
        )
        residual = [
            sum(q[k] * b[j - k] for k in range(min(d, j) + 1))
            - (scale if j == 0 else 0)
            for j in range(order)
        ]
        first = next((j for j, z in enumerate(residual) if z), order)
        checker.check(
            'exact first omitted reciprocal coefficient',
            first == next((j for j in range(d + 1, order) if g[j]), order),
        )
        checker.check(
            'reciprocal real sign',
            sum(q[k] * F(512, 729) ** k for k in range(d + 1)) > 0,
        )
        s = order // 2
        matrix = fmpq_mat(
            [
                [
                    fmpq(b[i + j + 1].numerator, b[i + j + 1].denominator)
                    for j in range(s)
                ]
                for i in range(s)
            ]
        )
        checker.check(
            'aligned normal control', matrix.det() != 0 and r == (2 * s + 1) // 3
        )
        drops = [F(0)] + [b[j - 1] - b[j] for j in range(1, order)]
        pn, qn = schur_zero_tail(drops)
        qp, pp = (1 - x) * qn, qn - pn
        qf, pf = [F(str(z)) for z in qp], [F(str(z)) for z in pp]
        checker.check(
            'Schur pair exact weighted order',
            all(
                sum(qf[k] * b[j - k] for k in range(min(j, len(qf) - 1) + 1))
                - (pf[j] if j < len(pf) else 0)
                == 0
                for j in range(order)
            ),
        )
        checker.check('Schur real nonvanishing signs', qp(point) > 0 and pp(point) > 0)
        checker.check(
            'Schur pair has no omitted common factor', qp.gcd(pp).degree() == 0
        )
        if r == 4:
            checker.check(
                'literal reciprocal order failure',
                first == 9
                and g[9] == F(-29, 243)
                and residual[9] / scale == F(29, 243),
            )
            checker.check(
                'literal Schur degree failure',
                (qp.degree(), pp.degree()) == (11, 12)
                and max(qp.degree(), pp.degree()) > d,
            )
            checker.check(
                'missing denominator control',
                g[2].denominator == 3 and (g[2] * 2).denominator != 1,
            )
        elif r == 8:
            checker.check(
                'second reciprocal and Schur failures',
                first == 17
                and residual[17] / scale == F(1319, 59049)
                and (qp.degree(), pp.degree()) == (23, 24),
            )
        else:
            checker.check(
                'one-event positive order and degree controls',
                first == order
                and inverse_coefficients(b + [b[-1]])[order] == F(1, 9)
                and max(qp.degree(), pp.degree()) <= d,
            )
        ev.literal_end(checker, bits, ev.positive_anchor(bits))


def check_positive_cone(checker):
    bits = tuple(map(int, '111000011'))
    b = [F(2, 3) ** s for s in ev.counts(bits)]
    g = inverse_coefficients(b)
    checker.check(
        'positive-cone exact reciprocal coefficients',
        g
        == [
            F(1),
            F(-2, 3),
            F(0),
            F(0),
            F(-8, 81),
            F(-8, 243),
            F(-8, 243),
            F(-8, 243),
            F(496, 6561),
            F(256, 19683),
        ],
    )
    rows = [[g[j - k] for k in range(7)] for j in (7, 8, 9)]
    dual = [F(-10693, 216), F(-77, 12), F(-89, 8)]
    image = [sum(dual[j] * rows[j][k] for j in range(3)) for k in range(7)]
    checker.check(
        'strict dual excludes every nonnegative numerator',
        image
        == [F(1), F(1), F(14482, 6561), F(11956, 2187), F(1), F(89, 81), F(10693, 324)]
        and min(image) > 0,
    )
    matrix = fmpq_mat(
        [
            [fmpq(b[i + j + 1].numerator, b[i + j + 1].denominator) for j in range(5)]
            for i in range(5)
        ]
    )
    checker.check(
        'cone control exact normal determinant', matrix.det() == fmpq(8192, 129140163)
    )
    for k in range(7):
        q = [F(0)] * k + g[: 7 - k]
        residual = [
            sum(q[i] * b[j - i] for i in range(min(j, 6) + 1)) - (1 if j == k else 0)
            for j in range(10)
        ]
        convolution = [
            sum(residual[i] * g[j - i] for i in range(j + 1)) for j in (7, 8, 9)
        ]
        checker.check(
            'reciprocal order equations on a numerator monomial',
            convolution == [-rows[j][k] for j in range(3)],
        )
    ev.literal_end(checker, bits, ev.positive_anchor(bits))


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    check_rows(checker, args.quick)
    check_relative_repairs(checker)
    check_higher_jets(checker)
    check_reciprocal(checker, args.quick)
    check_positive_cone(checker)
    print('The integral quotient lift is paid. Uniform escaping height remains open.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
