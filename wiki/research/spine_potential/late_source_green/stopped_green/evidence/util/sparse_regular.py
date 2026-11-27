"""First test of the entropy-budget (regular-set) renewal on the sparse remainder.
S_sp = images Y=3^o+rho of B_K at sparse levels (binom(K,o)<3^o), with tilt weights.
For m=1..M report r_m = E_{S_sp,w}[lambda_m(Y)^q]/kappa^m (=1 iff the weighted set is
free for m more steps on average), plus the uniform-on-each-level version, the
Shannon and min-entropy (bits) of the weight vector, and the all-odd share.
Floating diagnostic."""
import sys, json
import numpy as np
from math import comb, log2
q = 0.25; z = 3 ** q; kappa = (1 + z) / 2 ** (1 + q)
K = int(sys.argv[1]); M = int(sys.argv[2])
a = np.arange(2 ** K, dtype=np.int64); x = a.copy(); o = np.zeros_like(a)
for t in range(K):
    odd = (x & 1).astype(bool); x = np.where(odd, (3 * x + 1) // 2, x // 2); o += odd
sp = np.array([comb(K, k) < 3 ** k for k in range(K + 1)])[o]
Y = (3 ** o + x)[sp]; w = (z ** o / (1 + z) ** K)[sp]; osp = o[sp]
u, inv = np.unique(Y, return_inverse=True); wu = np.bincount(inv, weights=w)
W = wu.sum(); s = wu / W
H = float(-(s * np.log2(s)).sum()); Hinf = float(-np.log2(s.max()))
allodd_share = float((z ** K / (1 + z) ** K) / W)
y = u.copy(); lam = np.ones(u.size)
rows = []
for m in range(1, M + 1):
    odd = (y & 1).astype(bool)
    lam *= np.where(odd, 1.5 ** q, 0.5 ** q)
    if np.any(y > (2 ** 62) // 3): raise SystemExit("overflow")
    y = np.where(odd, (3 * y + 1) // 2, y // 2)
    r = float((s * lam).sum()) / kappa ** m
    rows.append({"m": m, "r_weighted": r})
print("K", K, "sparse_mass %.4f distinct %d H %.2f Hinf %.2f allodd_share %.3g" % (W, u.size, H, Hinf, allodd_share))
for rr in rows:
    if rr["m"] in (1, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 24, 28, 32, 40, 48, 56, 64): print(" m=%d r=%.4f" % (rr["m"], rr["r_weighted"]))
json.dump({"K": K, "sparse_mass": W, "distinct": int(u.size), "H": H, "Hinf": Hinf,
           "allodd_share": allodd_share, "rows": rows}, open(sys.argv[3], "w"), indent=1)
