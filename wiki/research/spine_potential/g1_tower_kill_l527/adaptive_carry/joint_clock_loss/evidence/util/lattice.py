"""Exact rational LLL bounds for the explicitly defined Evertse coefficient box.

The output is an upper bound on each successive minimum, not an exact minimum.
The determinant and congruence checks are exact. This is a finite first test.
"""

from checks import require
import json
import math
import sys
from pathlib import Path

from sympy import Matrix, Rational


from chain import chain, lg, realizer, word_from_blocks
from orbit import orbit_chain, select_chain


def measure(label, ds, sts, M):
    ch = chain(ds, sts, M)
    k, K, D = ch["k"], ch["K"], ch["D"]
    cs = [M] + ch["A"]
    aa = [3 ** D] + [(3 ** a) << b for a, b in zip(ch["alpha"], ch["beta"])]
    require(sum(a*c for a, c in zip(aa, cs)) == ch["X"], "lattice: sum((a * c for a, c in zip(aa, cs))) == ch['X']")
    mod = 1 << K
    inv = pow(aa[0], -1, mod)
    W = math.lcm(*cs)
    scales = [W // c for c in cs]
    mat = [[mod * scales[0]] + [0] * k]
    for j in range(1, k+1):
        u = (-aa[j] * inv) % mod
        if u > mod // 2:
            u -= mod
        row = [0] * (k+1)
        row[0] = u * scales[0]
        row[j] = scales[j]
        mat.append(row)
    B = Matrix(mat)
    R, transform = B.lll_transform(delta=Rational(3, 4))
    require(abs(int(transform.det())) == 1 and transform * B == R, 'lattice: abs(int(transform.det())) == 1 and transform * B == R')
    norms = []
    for row in R.tolist():
        require(all(int(z) % s == 0 for z, s in zip(row, scales)), 'lattice: all((int(z) % s == 0 for z, s in zip(row, scales)))')
        us = [int(z) // s for z, s in zip(row, scales)]
        require(sum(a*u for a, u in zip(aa, us)) % mod == 0, 'lattice: sum((a * u for a, u in zip(aa, us))) % mod == 0')
        norms.append(lg(max(abs(int(z)) for z in row)) - lg(W))
    R0 = K - sum(lg(c) for c in cs)
    upper = sorted(norms)
    return dict(label=label, k=k, K=K, logM=lg(M), charged_R0=R0,
                log2_successive_minima_upper=upper,
                sum_upper=sum(upper),
                minkowski_product_log_interval=[R0-lg(math.factorial(k+1)), R0])


if __name__ == "__main__":
    for k in [3, 5, 8]:
        for burst in [False, True]:
            ds = [5+j for j in range(k+1)]
            sts = [[0] + [1, 1, 0] * ((ds[j+1]-1)//3) if burst else [0]
                   for j in range(k)]
            w = word_from_blocks(ds, sts + [[0]])
            M = (realizer(w)+1) >> ds[0]
            print(json.dumps(measure("burst" if burst else "ramp", ds, sts, M)), flush=True)
    for n in [7, 27, (1 << 64)-1]:
        w = orbit_chain(n)
        if n == 7:
            w += [1, 0] * 12
        ds, sts, an = select_chain(w, list(range(9)))
        M = (n+1) >> ds[0]
        print(json.dumps(measure("seed "+str(n), ds, sts, M)), flush=True)
