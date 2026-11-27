"""Optimize the Gamma direction inside the reduced finite Pade space exactly.

The two-dimensional case enumerates every weighted-l1 breakpoint. The
integer primitive row and whole original bank are kept after normalization.
"""
from .common import need
from fractions import Fraction as F
from math import gcd, lcm, log2
from pathlib import Path
import json
from flint import fmpz_mat, ctx
from .source_budget_checks import native
from .common import lift
from .differential_escape import run_case
ctx.threads = 1

def test(seed, N, m=3, carry=1):
    L = 3 * N // 4
    M = N + 1 + L
    small = (M - 1) // 2
    b = small + 1
    precision = M - 1
    data = native(seed, M, m, carry)
    T = [[data[3][k - i] for i in range(b)] for k in range(b, precision)]
    H, U = fmpz_mat(T).transpose().hnf(transform=True)
    B = [[int(U[j, i]) for i in range(b)] for j in range(b) if all((H[j, k] == 0 for k in range(H.ncols())))]
    g = [sum((a[i] * data[1][b - i] for i in range(b))) for a in B]
    out = dict(seed=seed, N=N, L=L, m=m, carry=carry, smaller_degree=small, precision=precision, dimension=len(B), gamma_identically_zero=not any(g))
    if not any(g):
        print(json.dumps(out), flush=True)
        return out
    need(len(B) in (1, 2), 'Exact evidence obligation at source line 36')
    candidates = []
    if len(B) == 1:
        candidates.append([F(x, g[0]) for x in B[0]])
    else:
        for i in range(b):
            det = g[0] * B[1][i] - g[1] * B[0][i]
            if det:
                t, u = (F(B[1][i], det), F(-B[0][i], det))
                candidates.append([t * B[0][j] + u * B[1][j] for j in range(b)])
    weights = data[2][1:b + 1][::-1]
    a = min(candidates, key=lambda a: sum((abs(v) * w for v, w in zip(a, weights))))
    need(sum((a[i] * data[1][b - i] for i in range(b))) == 1, 'Exact evidence obligation at source line 48')
    den = lcm(*(v.denominator for v in a))
    integer = [int(v * den) for v in a]
    content = 0
    for v in integer:
        content = gcd(content, v)
    padded = [0] * (N - small) + [v // content for v in integer]
    need(all((sum((padded[i] * data[3][k - i] for i in range(N + 1))) == 0 for k in range(N + 1, M))), 'Exact evidence obligation at source line 55')
    bank = lift(seed, padded, data, m)
    need(bank['gamma'], 'Exact evidence obligation at source line 58')
    price = F(bank['bill'], 2 ** L * abs(bank['gamma']))
    out.update(row=padded, original_bank=bank, all_prime_denominator=str(den), content=str(content), price=str(price), log2_price=log2(price.numerator) - log2(price.denominator), exact_breakpoint_count=len(candidates))
    print(json.dumps({k: v for k, v in out.items() if k not in ('row', 'original_bank', 'all_prime_denominator', 'price')}), flush=True)
    return out
