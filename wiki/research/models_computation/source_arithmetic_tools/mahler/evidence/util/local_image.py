"""Thirty-six fresh boundary shapes for the complete left image theorem."""

from __future__ import annotations

import math
from fractions import Fraction as F

import flint

from .checks import require
from .paired import fq, full_pair, rational
from .quadratic import Q, comb, source, thue
from .refinements import kernel, valuation
from .ternary import source_data

QQ = Q**4


def replay() -> list[dict[str, object]]:
    """Reconstruct the thirty-six complete left-image boundary cases."""
    records = []
    for kind in ('true', 'profile'):
        for n in (1, 2, 3):
            for J in (0, 1, 2):
                for d in (n + 1, n + 3):
                    length = J + n + d + 6
                    bits = thue(2 * length + 5)
                    original, _, H = source_data(bits, 2 * length, kind)
                    ev = [
                        (H[2 * k + 1] - H[2 * k]) / QQ ** comb(k) for k in range(length)
                    ]
                    fu = [
                        (H[2 * k + 2] - H[2 * k]) / QQ ** comb(k) for k in range(length)
                    ]
                    E = [
                        [QQ ** (t * j) * ev[J + t + j] for j in range(d + 1)]
                        for t in range(n)
                    ]
                    A = [
                        [QQ ** (t * j) * fu[J + t + j] for j in range(d + 1)]
                        for t in range(n)
                    ]
                    basis = kernel(E)
                    free_index = abs(int(flint.fmpz_mat([v[n:] for v in basis]).det()))
                    require(free_index % 2, 'free_index % 2')
                    inv = flint.fmpq_mat(
                        [[fq(row[j]) for j in range(n)] for row in A]
                    ).inv()
                    W = [QQ ** (-comb(j) - J * j) for j in range(d + 1)]
                    raw = []
                    for v in basis:
                        residual = [
                            sum(((a - e) * x for a, e, x in zip(ar, er, v)))
                            for ar, er in zip(A, E)
                        ]
                        change = [
                            rational(x)
                            for x in (
                                inv * flint.fmpq_mat([[fq(-x)] for x in residual])
                            ).entries()
                        ]
                        vv = list(map(F, v))
                        for j, x in enumerate(change):
                            vv[j] += x
                        require(
                            all(x.denominator % 2 for x in vv),
                            'all((x.denominator % 2 for x in vv))',
                        )
                        require(
                            all(
                                sum((x * y for x, y in zip(vv, row))) == 0 for row in A
                            ),
                            'all((sum((x * y for x, y in zip(vv, row))) == 0 for row in A))',
                        )
                        raw.append(full_pair(vv, W, H, J))
                    den = math.lcm(*(x.denominator for row in raw for x in row))
                    ii = [[int(x * den) for x in row] for row in raw]
                    gcd = math.gcd(*(x for row in ii for x in row))
                    hh = flint.fmpz_mat([[x // gcd for x in row] for row in ii]).hnf()
                    hb = [
                        [int(hh[i, j]) for j in range(2)]
                        for i in range(hh.nrows())
                        if any(hh[i, j] for j in range(2))
                    ]
                    require(
                        len(hb) == 2 and hb[0][0] % 2 and (hb[1][0] == 0) and gcd % 2,
                        'len(hb) == 2 and hb[0][0] % 2 and (hb[1][0] == 0) and gcd % 2',
                    )
                    d2 = 40 * (comb(d) + J * d)
                    nu = (
                        40 * (comb(J + n) + comb(n))
                        + 87 * (J + 2 * n)
                        + (n + 1) * bits[J + n]
                        - n * bits[J + n - 1]
                    )
                    K = d2 + nu + 11
                    require(valuation(den, 2) == d2, 'valuation(den, 2) == d2')
                    require(
                        valuation(hb[0][0] * hb[1][1], 2) == K,
                        'valuation(hb[0][0] * hb[1][1], 2) == K',
                    )
                    mod = 1 << K
                    rho = hb[0][1] * pow(hb[0][0], -1, mod) % mod
                    xi = original if kind == 'profile' else source(bits, K)
                    require((rho + xi) % mod == 0, '(rho + xi) % mod == 0')
                    records.append(
                        {
                            'n': n,
                            'd': d,
                            'J': J,
                            'kind': kind,
                            'D2': d2,
                            'nu': nu,
                            'kappa': K,
                        }
                    )
    return records
