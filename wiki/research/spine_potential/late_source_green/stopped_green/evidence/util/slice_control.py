"""Positive vs negative slice control for the sparse remainder.
Positive slice: images of B_K=[2^K,2^(K+1)) at horizon K, Y=3^o+rho.
Negative slice: images of [-2^K,0) at horizon K, Y=rho-3^o (contains the fixed point -1,
multiplier 3/2).  Same rho, same tilt weights, sparse levels only.  Reports
r_m=E[lambda_m^q]/kappa^m for both.  Floating diagnostic."""
import sys, json
import numpy as np
from math import comb
q = 0.25; z = 3 ** q; kappa = (1 + z) / 2 ** (1 + q)
K = int(sys.argv[1]); M = int(sys.argv[2])
a = np.arange(2 ** K, dtype=np.int64); x = a.copy(); o = np.zeros_like(a)
for t in range(K):
    odd = (x & 1).astype(bool); x = np.where(odd, (3 * x + 1) // 2, x // 2); o += odd
# direct check of the negative slice identity on samples: T^K(a-2^K) = rho - 3^o
for aa in [0, 1, 2 ** K - 1, 2 ** K // 3]:
    y = aa - 2 ** K
    for _ in range(K): y = y // 2 if y % 2 == 0 else (3 * y + 1) // 2
    if not (y == int(x[aa]) - 3 ** int(o[aa])): raise ArithmeticError('finite integer identity')
sp = np.array([comb(K, k) < 3 ** k for k in range(K + 1)])[o]
w = (z ** o / (1 + z) ** K)[sp]
out = {"K": K}
for name, Y in (("positive", (3 ** o + x)[sp]), ("negative", (x - 3 ** o)[sp])):
    u, inv = np.unique(Y, return_inverse=True); s = np.bincount(inv, weights=w); s /= s.sum()
    y = u.copy(); lam = np.ones(u.size); rs = []
    for m in range(1, M + 1):
        odd = (y & 1).astype(bool); lam *= np.where(odd, 1.5 ** q, 0.5 ** q)
        if np.any(np.abs(y) > (2 ** 62) // 3): raise SystemExit("overflow")
        y = np.where(odd, (3 * y + 1) // 2, y // 2)
        rs.append(float((s * lam).sum()) / kappa ** m)
    out[name] = rs
    print(name, " ".join("m%d=%.4g" % (m, rs[m - 1]) for m in (8, 16, 32, 48, 64, 80, 96, 112, 128, 160, 200) if m <= M))
json.dump(out, open(sys.argv[3], "w"))
