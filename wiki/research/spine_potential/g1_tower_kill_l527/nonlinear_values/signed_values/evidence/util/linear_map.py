"""Exact quadratic-to-linear image map for the L3195 norm interface."""

from __future__ import annotations

import math
from fractions import Fraction

import flint

from .shared import common as c, sections as b

flint.ctx.threads = 1


def weighted(poly, L, p):
    return sum((abs(x) * 2**i * p ** (L - i) for i, x in poly.items()))


def quotient(a2, L, p):
    work = [a2.get(i, 0) for i in range(L + 1)]
    out = {}
    for i in range(L, 0, -1):
        if not work[i] % p == 0:
            raise AssertionError('exact mathematical obligation failed')
        z = work[i] // p
        if z:
            out[i - 1] = z
        work[i] -= p * z
        work[i - 1] += 2 * z
    if not not any(work):
        raise AssertionError('exact mathematical obligation failed')
    return out


def kernel(f, L, M, p):
    ff = [f.get(i, 0) for i in range(M + 1)]
    fsq = list(map(int, (flint.fmpz_poly(ff) ** 2).coeffs()))
    fsq += [0] * (M + 1 - len(fsq))
    eq = [[ff[n - i] for n in range(L + 1, M + 1)] + [0] for i in range(L + 1)]
    eq += [
        [fsq[n - i] for n in range(L + 1, M + 1)] + [2**i * p ** (L - i)]
        for i in range(L + 1)
    ]
    return b.integer_kernel(flint.fmpz_mat(eq))


def one(f, L, M, p, integer=None, offset=1):
    K = kernel(f, L, M, p)
    h = min((i for i, x in f.items() if i > 0 and x))
    cutoff = min(M + 1, L + h)
    c0 = f.get(0, 0)
    F = Fraction(c.evaluate({i: x for i, x in f.items() if i <= L}, L, p), p**L)
    records = []
    for vector in K.tolist():
        vector = list(map(int, vector))
        A1 = c.sparse(vector[: L + 1])
        A2 = c.sparse(vector[L + 1 :])
        C = quotient(A2, L, p)
        Cf = c.multiply(C, f, L)
        U = c.add(c.shifted(C, 0, c0), Cf)
        P = c.add(A1, c.add(c.shifted(U, 1, p), c.shifted(U, 0, -2)))
        total = c.add(
            c.multiply(A1, f, M + 1), c.multiply(A2, c.multiply(f, f, M + 1), M + 1)
        )
        if not not any((n > L for n in total)):
            raise AssertionError('exact mathematical obligation failed')
        B = {i: x for i, x in total.items() if i <= L}
        Bt = c.add(B, c.add(c.shifted(Cf, 1, p * c0), c.shifted(Cf, 0, -2 * c0)))
        product = c.multiply(P, f, cutoff)
        if not {i: x for i, x in product.items() if i <= L} == Bt:
            raise AssertionError('exact mathematical obligation failed')
        if not not any((n > L for n in product)):
            raise AssertionError('exact mathematical obligation failed')
        pair = (c.evaluate(A1, L, p), c.evaluate(B, L, p))
        mapped = (c.evaluate(P, L, p), c.evaluate(Bt, L, p))
        if not pair == mapped:
            raise AssertionError('exact mathematical obligation failed')
        W1, W2, D = (weighted(A1, L, p), weighted(C, L, p), weighted(P, L, p))
        if not D <= W1 + 4 * (c0 + F) * W2:
            raise AssertionError('exact mathematical obligation failed')
        gcd = math.gcd(*pair)
        root = None
        if integer is not None:
            value = offset * pair[0] * integer + pair[1]
            root = value == 0
            if p == 3 and offset == 1:
                omega = (integer + F) / integer
                if not abs(value) <= integer * omega * D:
                    raise AssertionError('exact mathematical obligation failed')
                if not D <= W1 + 4 * integer * omega * W2:
                    raise AssertionError('exact mathematical obligation failed')
                if not abs(value) <= 4 * integer**2 * omega**2 * (W1 + W2):
                    raise AssertionError('exact mathematical obligation failed')
        records.append(
            {
                'pair': pair,
                'full_content': gcd,
                'quadratic_norm': W1 + W2,
                'linear_norm': D,
                'finite_norm_upper': str(W1 + 4 * (c0 + F) * W2),
                'actual_root': root,
            }
        )
    return {
        'L': L,
        'M': M,
        'p': p,
        'offset': offset,
        'initial_gap': h,
        'linear_cutoff': cutoff,
        'kernel_rank': K.nrows(),
        'records': records,
    }


def run():
    output = []
    for family in ['tm', 'shallow']:
        f = c.word(300, family)
        for L, M in [(6, 15), (10, 27), (20, 57)]:
            row = one(f, L, M, 3)
            row['family'] = family
            output.append(row)
    for p, e, x0 in [
        (3, 1, 1),
        (3, 1, 6),
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 1),
        (5, -1, 1),
    ]:
        bits, x = ([], x0)
        for _ in range(1000):
            bits.append(x & 1)
            x = (p * x + e) // 2 if x & 1 else x // 2
        f, _ = c.series_from_parities(bits)
        for L, M in [(6, 15), (10, 27)]:
            row = one(f, L, M, p, (p - 2) * x0 + e, e)
            row['initial_integer'] = x0
            output.append(row)
    return output
