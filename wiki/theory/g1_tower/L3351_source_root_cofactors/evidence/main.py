"""Exact root cofactors, source pencils and signed-energy witnesses.

Default checks orders 1--12 and normal cut 24 on four actual-map sources,
including 3x-1 and 5x+1. All determinants are recomputed, not cached.
--quick omits cut 24. Zero cycle determinants are not counted as normal.
"""

from __future__ import annotations

import importlib.util
from fractions import Fraction as F
from functools import reduce
from math import gcd, lcm
from pathlib import Path

from tools import evidence_parser

SPEC = importlib.util.spec_from_file_location(
    'source_root_evidence',
    Path(__file__).resolve().parents[2]
    / 'L3350_root_pinned_quotient/evidence/util/core.py',
)
c = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(c)


def cofactors(w, n):
    rows = [[w[k - ell] for ell in range(n + 1)] for k in range(n, 2 * n)]
    minors = [
        (-1) ** ell
        * c.fq(c.qm([[row[j] for j in range(n + 1) if j != ell] for row in rows]).det())
        for ell in range(n + 1)
    ]
    c.check(
        all(sum(x * y for x, y in zip(row, minors)) == 0 for row in rows),
        'signed maximal cofactors annihilate root matrix',
    )
    return rows, minors


def source_pencil(f, n, a):
    cofactor = []
    for i in range(n):
        rows = [[f[k + j] for j in range(1, n)] for k in range(n) if k != i]
        cofactor.append((-1) ** i * c.fq(c.qm(rows).det()))
    p = cofactor[::-1]
    product = c.convolution(p, f, 2 * n - 1)
    c.check(all(x == 0 for x in product[n:]), 'source-only pencil has higher contact')
    u, v = c.image(p, product[:n], n - 1, a)
    return F(u, 2 ** (n - 1)), F(v, 2 ** (n - 1))


def residual(pair, f):
    p, const = pair
    out = c.convolution(p, f, len(f))
    for k, x in enumerate(const):
        out[k] -= x
    return out


def pad(values, count):
    return list(values) + [F(0)] * (count - len(values))


def charts(f):
    n, pi, sigma = 0, ([F(1)], [F(f[0])]), ([F(0)], [F(-1)])
    result = {}
    while 2 * n < len(f):
        rp, rs = residual(pi, f), residual(sigma, f)
        order = next((k for k, x in enumerate(rp) if x), None)
        result[n] = dict(pi=pi, sigma=sigma)
        c.check(
            all(x == 0 for x in rs[: 2 * n]) and rs[2 * n] != 0,
            'lower chart residual order',
        )
        if order is None or 2 * order - 2 * n >= len(f):
            break
        j = order - 2 * n
        c.check(j >= 1, 'positive normal-cut gap')
        num = rs[2 * n : 2 * n + j + 1]
        den = rp[order : order + j + 1]
        quotient = []
        for k in range(j + 1):
            value = num[k] / den[0]
            quotient.append(value)
            for i in range(k, j + 1):
                num[i] -= value * den[i - k]
        new = []
        for old_pi, old_sig in zip(pi, sigma):
            row = pad([0] * j + old_sig, n + j + 1)
            for k, value in enumerate(quotient):
                for ell, coefficient in enumerate(old_pi):
                    row[k + ell] -= value * coefficient
            new.append(row)
        denominator = lcm(*(F(x).denominator for row in new for x in row))
        content = reduce(gcd, (int(x * denominator) for row in new for x in row))
        scale = F(denominator, content)
        next_pi = tuple([[x * scale for x in row] for row in new])
        next_sigma = tuple([[0] * j + row for row in pi])
        result[n].update(j=j, quotient=quotient, scale=scale)
        n, pi, sigma = n + j, next_pi, next_sigma
    return result


def transport_checks(f, a, bank, roots):
    atlas = charts(f)
    for n, chart in atlas.items():
        if n not in roots or 'j' not in chart:
            continue
        j = chart['j']
        if n + j not in roots:
            continue
        pi, sigma = chart['pi'], chart['sigma']
        wp, ws = c.image(*pi, n, a), c.image(*sigma, n, a)
        determinant = wp[0] * ws[1] - wp[1] * ws[0]
        value = bank * wp[0] + wp[1]
        quotient = chart['quotient']
        tau = sum(x * 2**ell * a ** (j - ell) for ell, x in enumerate(quotient))
        factor = [2**j * x for x in quotient]
        factor[j] -= tau
        correction = c.convolution(factor, pad(pi[0], n + j + 1), n + j + 1)
        correction = [x * value / (4**j * determinant) for x in correction]
        shifted = [0] * j + [x / 2**j for x in roots[n][0]]
        c.check(
            [x + y for x, y in zip(shifted, correction)] == roots[n + j][0],
            'signed root transport with entire coefficient charge',
        )
        next_chart = atlas[n + j]
        np, ns = (
            c.image(*next_chart['pi'], n + j, a),
            c.image(*next_chart['sigma'], n + j, a),
        )
        c.check(
            np[0] * ns[1] - np[1] * ns[0] == -chart['scale'] * 4**j * determinant,
            'bordering determinant keeps primitive normalization',
        )


def main():
    args = evidence_parser(__doc__).parse_args()
    limit = 12 if args.quick else 24
    seed27 = {}
    for seed, a, eta in ((27, 3, 1), (97, 3, 1), (7, 5, 1), (17, 3, -1)):
        bank = (a - 2) * seed + eta
        f, _, _ = c.orbit_source(seed, 2 * limit + 2, a, eta)
        w = c.current(f, a, bank)
        c.check(all(x.denominator == 1 for x in w), 'actual W is integral')
        roots = {}
        for n in list(range(1, 13)) + ([] if args.quick else [24]):
            h = c.hankel(f, n)
            if not h:
                continue
            rows, minors = cofactors(w, n)
            scalar = (-1) ** (n * (n + 1) // 2) * 2**n * h
            c.check(
                sum(x * 2**ell * a ** (n - ell) for ell, x in enumerate(minors))
                == scalar,
                'root cofactor evaluation identity including sign',
            )
            p = [x / scalar for x in minors]
            independent, multiplier, _, _ = c.root_polynomial(f, n, a, bank)
            c.check(
                p == independent,
                'cofactor root equals independent complete-kernel lift',
            )
            content = reduce(gcd, (int(x) for x in minors))
            c.check(
                scalar.denominator == 1 and int(scalar) % content == 0,
                'coefficient content divides exact root denominator',
            )
            e = int(scalar) // content
            c.check(
                lcm(*(x.denominator for x in p)) == abs(e),
                'complete common root denominator',
            )
            c.check(
                multiplier == 2 ** c.v2(e),
                'cofactor two-part equals complete-image root multiplier',
            )
            c.check(
                F(c.odd(e)) == F(c.odd(h), c.odd(content)),
                'remaining odd root denominator',
            )
            weighted = c.qm(
                [
                    [x / (2**ell * a ** (n - ell)) for ell, x in enumerate(row)]
                    for row in rows
                ]
            )
            gram = c.fq((weighted * weighted.transpose()).det())
            c.check(
                c.norm2(p, n, a) == (2 * a) ** (n * (n + 1)) * gram / (4**n * h * h),
                'global positive Gram formula',
            )
            product = c.convolution(p, f, 2 * n)
            c.check(all(x == 0 for x in product[n + 1 :]), 'root source contact')
            c.check(
                c.image(p, product[: n + 1], n, a) == (1, -bank),
                'root source image is the original bank',
            )
            roots[n] = (p, multiplier)
        transport_checks(f, a, bank, roots)
        pencils = [None]
        for n in range(1, 14):
            a_n, b_n = source_pencil(f, n, a)
            for y in (0, 1, bank):
                wy = c.current(f, a, y)
                direct = c.fq(
                    c.qm([[wy[i + j] for j in range(n)] for i in range(n)]).det()
                )
                c.check(
                    direct == a_n * y + b_n,
                    'source cofactor and independent W determinant agree',
                )
            pencils.append((a_n, b_n))
            if n > 1:
                ap, bp = pencils[n - 1]
                h = c.hankel(f, n - 1)
                c.check(
                    a_n * bp - ap * b_n == h * h,
                    'neighboring W resultant equals source Hankel square',
                )
                first, second = ap * bank + bp, a_n * bank + b_n
                common = gcd(c.odd(first.numerator), c.odd(second.numerator))
                c.check(
                    c.odd(h) ** 2 % common == 0 if common else h == 0,
                    'complete neighboring odd-value divisor',
                )
        if seed == 27:
            seed27 = roots
            c.check(w[:4] == [28, 42, 64, 96], 'retained positive W prefix')
            c.check(
                w[0] * w[2] - w[1] ** 2 == 28 and w[1] * w[3] - w[2] ** 2 == -64,
                'positive W has both Hankel signs',
            )
            c.check(
                c.odd(28) > c.odd(c.hankel(f, 2)),
                'individual odd-part saving counterexample',
            )
    for n, m, old2, new2, correction2, twice_cross in (
        (2, 5, F(8065), F(437689), F(473850), F(-44226)),
        (7, 8, F(191291401, 6241), F(17081725), None, F(3875073850, 6241)),
    ):
        old, new = seed27[n][0], seed27[m][0]
        shifted = [0] * (m - n) + [x / 2 ** (m - n) for x in old]
        correction = [x - y for x, y in zip(new, shifted)]
        c.check(
            c.norm2(old, n, 3) == old2 and c.norm2(new, m, 3) == new2,
            'exact root energies',
        )
        c.check(
            2 * c.dot(shifted, correction, m, 3) == twice_cross,
            'exact signed cross term',
        )
        c.check(
            new2 - old2 == twice_cross + c.norm2(correction, m, 3),
            'signed energy identity',
        )
        if correction2 is not None:
            c.check(
                c.norm2(correction, m, 3) == correction2 > new2,
                'correction exceeds resulting root norm',
            )
    c.check(
        seed27[8][1] == 1 and seed27[9][1] == 2,
        'energy witness complete root multipliers',
    )
    c.check(
        c.norm2(seed27[9][0], 9, 3) == F(4538757937, 32041),
        'cut-nine exact unit-root energy',
    )
    c.check(4 * F(4538757937, 32041) < 17081725, 'primitive-root energy can decrease')
    return c.CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
