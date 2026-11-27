"""Exact tests of nonroot extraction, signed periodic defects and quadratic compatibility."""

from .checks import require
import json
import math
import random
from fractions import Fraction as F
from pathlib import Path
from flint import fmpq, fmpq_poly, fmpq_mat, fmpz_mat
from . import hankel_span as hs

OUT = Path(__file__).resolve().parents[1] / 'assets'
CHECKS = 0


def check(b):
    global CHECKS
    require(b, 'b')
    CHECKS += 1


def evalp(a, x):
    return sum((ai * x**i for i, ai in enumerate(a)))


def peel(a, p, q):
    poly = fmpq_poly(a)
    factor = fmpq_poly([-p, q])
    count = 0
    while poly and poly(fmpq(p, q)) == 0:
        b, rem = divmod(poly, factor)
        check(not rem and int(b.denom()) == 1)
        check(
            sum((abs(int(x)) for x in b.coeffs()))
            < sum((abs(int(x)) for x in poly.coeffs()))
        )
        poly = b
        count += 1
    return ([int(x) for x in poly.coeffs()], count)


def nonroot_tests():
    out = []
    rng = random.Random(100)
    for p, q, c0 in [(9, 8, 0), (243, 128, 106), (2187, 2048, 0), (3, 2, 0)]:
        for L in [8, 16] if q == 2 else [4, 8, 16]:
            D = 3 * L
            n = D + 1
            M = c0 + 1
            H = math.isqrt(M * n) + 1
            B = n * H
            check((H + 1) ** n > (M * n * H + 1) ** L)
            check(M * B < q**L)
            c = [c0 + rng.randrange(2) for _ in range(D + L)]
            basis = hs.kernel_basis(c, L, D, 1, 1)
            a = min(basis, key=lambda a: sum((abs(x) for x in a)))
            check(0 < sum((abs(x) for x in a)) <= B)
            b, k = peel(a, p, q)
            check(evalp(b, F(p, q)) != 0)
            check(
                all(
                    (
                        sum((b[i] * c[j + i] for i in range(len(b)))) == 0
                        for j in range(L)
                    )
                )
            )
            check(sum((abs(x) for x in b)) <= B)
            check(
                sum((abs(x) * F(p, q) ** i for i, x in enumerate(b)))
                <= B * F(p, q) ** D
            )
            cp = [c0 + (i % 3 == 0) for i in range(D + L)]
            poly = fmpq_poly([-p, q]) ** 2 * fmpq_poly([1, 0, 0, -1])
            aa = [int(x) for x in poly.coeffs()]
            check(
                all(
                    (
                        sum((aa[i] * cp[j + i] for i in range(len(aa)))) == 0
                        for j in range(L)
                    )
                )
            )
            bb, kk = peel(aa, p, q)
            check(kk == 2 and evalp(bb, F(p, q)) != 0)
            check(
                all(
                    (
                        sum((bb[i] * cp[j + i] for i in range(len(bb)))) == 0
                        for j in range(L)
                    )
                )
            )
            out.append(
                {
                    'p': p,
                    'q': q,
                    'L': L,
                    'H': H,
                    'B': B,
                    'random_peels': k,
                    'forced_peels': kk,
                }
            )
    return out


def periodic_defect_tests():
    records = json.loads((OUT / 'defect_period.json').read_text())
    out = []
    for p, q, c0 in [(9, 8, 0), (243, 128, 106), (2187, 2048, 0)]:
        for L in [16, 64, 512, 1024]:
            rec = next((r for r in records if r['L'] == L and r['c0'] == c0))
            b = [c0 + int(x) for x in rec['word']]
            delta = 1 - 2 * (b[0] - c0)
            c = [b[i % L] for i in range(4 * L + 6)]
            c[0] += delta
            d = int(rec['denominator'])
            lam = F(p, q)
            base = -F(
                sum((b[j] * p ** (L - 1 - j) * q**j for j in range(L))), p**L - q**L
            )
            sigma = base - F(delta, p)
            check(sigma < 0)
            u = [sigma]
            for cc in c:
                u.append((p * u[-1] + cc) / q)
            check(u[1] == u[L + 1])
            check(u[2] == u[L + 2])
            A = lam ** (L + 1) - lam
            v = [F(0)]
            for cc in c:
                v.append(lam * v[-1] + F(cc, q))
            BB = v[L + 1] - v[1]
            check(A != 0 and -BB / A == sigma)
            forced = [sigma]
            for m in range(1, 6):
                forced.append(u[m])
                check(forced[m] == lam * forced[m - 1] + F(c[m - 1], q))
            if L == 16:
                check(hs.berlekamp_massey_Q(c[: 3 * L]) == L + 1)
            R = p - q
            w = [R * x + c0 + 1 for x in u]
            s = [1 - (x - c0) for x in c]
            for j in range(L):
                check(s[L + 1 + j] - s[1 + j] == 0)
                check(w[L + 1 + j] * s[L + 1 + j] - w[1 + j] * s[1 + j] == 0)
                N = (p + q) * (w[L + 1 + j] ** 2 - w[1 + j] ** 2)
                check(N == 0)
            out.append(
                {
                    'p': p,
                    'q': q,
                    'L': L,
                    'denominator_bits': d.bit_length(),
                    'over_q_power_L': d > q**L,
                    'forced_source_sign': -1,
                    'periodic_pair_norm': str(lam ** (L + 1) + lam),
                    'linear_quadratic_common_root': True,
                }
            )
    return out


def rational_kernel(rows):
    M = fmpq_mat(rows)
    R, rank = M.rref()
    n = M.ncols()
    piv = []
    for i in range(rank):
        piv.append(next((j for j in range(n) if R[i, j])))
    basis = []
    for j in range(n):
        if j in piv:
            continue
        a = [F(0)] * n
        a[j] = F(1)
        for i, col in enumerate(piv):
            a[col] = -F(str(R[i, j]))
        d = math.lcm(*(x.denominator for x in a))
        basis.append([int(x * d) for x in a])
    if basis:
        reduced = fmpz_mat(basis).lll()
        basis = [[int(reduced[i, j]) for j in range(n)] for i in range(reduced.nrows())]
    return basis


def quadratic_positive_control():
    out = []
    p, q = (3, 2)
    R = 1
    for L in [3, 5, 8]:
        T = 4 * L
        us, cs = hs.orbit(1, p, q, T + L + 1)
        w = [x + 1 for x in us]
        s = [1 - x for x in cs]
        rows = []
        for j in range(1, L):
            rows.append([s[i + j] - s[i] for i in range(T + 1)])
            rows.append([w[i + j] * s[i + j] - w[i] * s[i] for i in range(T + 1)])
        basis = rational_kernel(rows)
        zeros = 0
        nz = 0
        cheap = 0
        for a in basis:
            check(all((sum((x * y for x, y in zip(a, row))) == 0 for row in rows)))
            t = sum((a[i] * s[i] for i in range(T + 1)))
            cc = sum((a[i] * w[i] * s[i] for i in range(T + 1)))
            N = [
                (p + q) * sum((a[i] * w[i + j] ** 2 for i in range(T + 1)))
                - 2 * p * cc
                + R * t
                for j in range(L + 1)
            ]
            check(all((q * q * N[j + 1] == p * p * N[j] for j in range(L))))
            check(N[0] % q ** (2 * L) == 0)
            price = (
                (p + q)
                * w[0] ** 2
                * sum((abs(a[i]) * F(p, q) ** (2 * i) for i in range(T + 1)))
            )
            check(abs(N[0]) <= price)
            if N[0]:
                nz += 1
            else:
                zeros += 1
            if price < q ** (2 * L):
                cheap += 1
                check(N[0] == 0)
        out.append(
            {
                'L': L,
                'basis_rows': len(basis),
                'zero_values': zeros,
                'nonzero_values': nz,
                'cheap_rows': cheap,
            }
        )
    return out


def full_digit_nonroot_control():
    out = []
    for p, q in [(9, 8), (243, 128), (2187, 2048)]:
        for L in [8, 16]:
            D = 3 * L
            u, c = hs.orbit(1, p, q, D + L)
            basis = hs.kernel_basis(c, L, D, 1, 1)
            a = min(basis, key=lambda a: sum((abs(x) for x in a)))
            b, k = peel(a, p, q)
            check(evalp(b, F(p, q)) != 0)
            check(
                all(
                    (
                        sum((b[i] * c[j + i] for i in range(len(b)))) == 0
                        for j in range(L)
                    )
                )
            )
            price = (F(1) + F(q - 1, p - q)) * sum(
                (abs(x) * F(p, q) ** i for i, x in enumerate(b))
            )
            check(price < q**L)
            value = sum((b[i] * u[i] for i in range(len(b))))
            check(value == 0)
            out.append(
                {
                    'p': p,
                    'q': q,
                    'L': L,
                    'nonroot': True,
                    'source_value': value,
                    'price_below_conductor': True,
                }
            )
    return out
