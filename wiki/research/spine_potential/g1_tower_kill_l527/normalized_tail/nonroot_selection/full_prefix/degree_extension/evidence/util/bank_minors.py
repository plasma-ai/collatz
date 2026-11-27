"""Independent complete Smith divisors, cofactors and integral image gcds."""

import json
from fractions import Fraction as F
from math import gcd, prod
from flint import fmpz_mat
from common import c, require
from rectangle import rectangle


def divisors(M, rank):
    S = M.snf()
    return prod((abs(int(S[i, i])) for i in range(rank)))


def audit(seed, a, eta, ns):
    Y = (a - 2) * seed + eta
    f, J, ys = c.orbit_source(seed, 2 * max(ns) + 2, a, eta)
    H = [F(Y + f[0], 2)]
    for ff in f[1:]:
        H.append((a * H[-1] + ff) / 2)
    require(
        all((x.denominator == 1 for x in H)), 'all((x.denominator == 1 for x in H))'
    )
    require(
        all((x == F(2 ** J[j] * ys[j], 2) for j, x in enumerate(H))),
        'all((x == F(2 ** J[j] * ys[j], 2) for j, x in enumerate(H)))',
    )
    require(all((x > 0 for x in H)), 'all((x > 0 for x in H))')
    H = [int(x) for x in H]
    rows = []
    for n in ns:
        h = int(c.hankel(f, n))
        if not h:
            continue
        MH = fmpz_mat([[H[k - l] for l in range(n + 1)] for k in range(n, 2 * n)])
        MF = fmpz_mat([[f[k - l] for l in range(n + 1)] for k in range(n + 1, 2 * n)])
        gH = divisors(MH, n)
        gF = divisors(MF, n - 1)
        raw = [
            (-1) ** l
            * int(
                fmpz_mat(
                    [[MH[i, j] for j in range(n + 1) if j != l] for i in range(n)]
                ).det()
            )
            for l in range(n + 1)
        ]
        require(gcd(*raw) == gH, 'gcd(*raw) == gH')
        image_u = sum((x * 2**l * a ** (n - l) for l, x in enumerate(raw)))
        require(
            image_u == (-1) ** (n * (n + 1) // 2) * h,
            'image_u == (-1) ** (n * (n + 1) // 2) * h',
        )
        P = [x // gH for x in raw]
        C = c.convolution(P, f, n + 1)
        u, v = c.image(P, C, n, a)
        require(
            v == -Y * u and abs(u) == F(abs(h), gH),
            'v == -Y * u and abs(u) == F(abs(h), gH)',
        )
        require(
            all((not x for x in c.convolution(P, H, 2 * n)[n:])),
            'all((not x for x in c.convolution(P, H, 2 * n)[n:]))',
        )
        _, I, Q, S = c.lattice(f, n, a)
        G = gcd(*(int(Y * I[i, 0] + I[i, 1]) for i in range(2)))
        require(F(4**n * gH, gF) == G, 'F(4 ** n * gH, gF) == G')
        require(F(abs(h), gF).denominator == 1, 'F(abs(h), gF).denominator == 1')
        root_scalar = 2 ** (c.v2(h) - c.v2(gH))
        val = 2 ** (2 * n + c.v2(gH) - c.v2(gF))
        require(gcd(Y * S[0] + S[1], S[2]) == val, 'gcd(Y * S[0] + S[1], S[2]) == val')
        require(S[0] * S[2] == root_scalar * val, 'S[0] * S[2] == root_scalar * val')
        E = 2 * n + J[n - 1]
        require(c.v2(gH) - c.v2(gF) >= J[n - 1], 'c.v2(gH) - c.v2(gF) >= J[n - 1]')
        require(
            c.norm2(P, n, a) / c.odd(int(u)) ** 2
            == c.quadratic(
                [root_scalar, -Y * root_scalar], [root_scalar, -Y * root_scalar], Q
            ),
            'c.norm2(P, n, a) / c.odd(int(u)) ** 2 == c.quadratic([root_scalar, -Y * root_scalar], [root_scalar, -Y * root_scalar], Q)',
        )
        rows.append(
            dict(
                n=n,
                gH=str(gH),
                gF=str(gF),
                G=str(G),
                root_scalar=str(root_scalar),
                value_excess=c.v2(val) - E,
                alpha=S[0],
                odd_value=str(c.odd(G)),
            )
        )
    print(
        json.dumps(dict(seed=seed, a=a, eta=eta, Y=Y, cuts=len(rows), rows=rows)),
        flush=True,
    )


def rectangular_audit(seed, a, eta, n):
    Y = (a - 2) * seed + eta
    f, J, ys = c.orbit_source(seed, 2 * n + 2, a, eta)
    T = [F(Y + f[0], 2)]
    for ff in f[1:]:
        T.append((a * T[-1] + ff) / 2)
    require(
        all((t.denominator == 1 for t in T)), 'all((t.denominator == 1 for t in T))'
    )
    T = list(map(int, T))
    rows = []
    for H in range(n, min(n + 5, 2 * n - 1)):
        r = 2 * n - H - 1
        MF = fmpz_mat([[f[k - l] for l in range(H + 1)] for k in range(H + 1, 2 * n)])
        MT = fmpz_mat([[T[k - l] for l in range(H + 1)] for k in range(H, 2 * n)])
        slope = [2**l * a ** (H - l) for l in range(H + 1)]
        MS = fmpz_mat(
            [slope] + [[int(MT[i, j]) for j in range(H + 1)] for i in range(r + 1)]
        )
        gF, gT, gST = (divisors(MF, r), divisors(MT, r + 1), divisors(MS, r + 2))
        require(gT % gF == 0 and gST % gT == 0, 'gT % gF == 0 and gST % gT == 0')
        Q, S, K, I, G = rectangle(f, n, H, a, True)
        actual_value = gcd(*(int(Y * I[i, 0] + I[i, 1]) for i in range(I.nrows())))
        actual_index = gcd(
            *(
                int(I[i, 0] * I[j, 1] - I[i, 1] * I[j, 0])
                for i in range(I.nrows())
                for j in range(i + 1, I.nrows())
            )
        )
        require(
            actual_value == 2 ** (2 * n) * gT // gF,
            'actual_value == 2 ** (2 * n) * gT // gF',
        )
        require(
            actual_index == 2 ** (2 * n) * gST // gF,
            'actual_index == 2 ** (2 * n) * gST // gF',
        )
        require(
            gcd(Y * S[0] + S[1], S[2]) == 2 ** c.v2(actual_value),
            'gcd(Y * S[0] + S[1], S[2]) == 2 ** c.v2(actual_value)',
        )
        require(
            S[0] * S[2] == 2 ** c.v2(actual_index),
            'S[0] * S[2] == 2 ** c.v2(actual_index)',
        )
        require(
            c.v2(gT // gF) >= J[2 * n - H - 1], 'c.v2(gT // gF) >= J[2 * n - H - 1]'
        )
        rows.append(
            dict(
                H=H,
                ratio=str(gT // gF),
                root_slope=str(gST // gT),
                binary_excess=c.v2(gT // gF) - J[2 * n - H - 1],
            )
        )
    print(
        json.dumps(
            dict(
                test='rectangular_bank_divisors',
                seed=seed,
                a=a,
                eta=eta,
                n=n,
                rows=rows,
            )
        ),
        flush=True,
    )
