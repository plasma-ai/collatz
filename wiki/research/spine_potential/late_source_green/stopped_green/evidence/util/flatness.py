"""Finite diagnostic: Syracuse-lift identity and dense flatness.

For a < 2^K put o=o_K(a), rho=T^K(a).  Then E=2^K+a has Y_E=3^o+rho, 0<=rho<3^o,
and 2^K*rho == c_v (mod 3^o).  N_{K,o}(rho) counts a with that (o,rho).
Dense level: binom(K,o) >= 3^o.  Reports per-level flatness
F_o = max_rho N * 3^o / binom(K,o) (relative to a flat law on Z/3^o) and the
pointwise ratio mu_K(y)/nu_K(y) restricted to dense levels, where nu_K spreads
each destination band's mu-mass uniformly over the band (q=1/4).
Floating diagnostics only; integer counts are exact.
"""
import sys, json, math
import numpy as np
from math import comb

q = 0.25; z = 3 ** q; kappa = (1 + z) / 2 ** (1 + q)
out = []
for K in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
    a = np.arange(2 ** K, dtype=np.int64)
    x = a.copy(); o = np.zeros_like(a)
    c = np.zeros_like(a)  # c_v = sum 3^(o-j) 2^(i_j), built incrementally: c -> 3c + 2^t at odd step t
    for t in range(K):
        odd = (x & 1).astype(bool)
        c = np.where(odd, 3 * c + (1 << t), c)
        x = np.where(odd, (3 * x + 1) // 2, x // 2)
        o += odd
    rho = x
    # identity checks: rho < 3^o and 2^K rho == c_v mod 3^o, rho != 0 mod 3 for o>=1
    p3 = 3 ** o
    if not (np.all(rho < p3) and np.all(rho >= 0)): raise ArithmeticError('finite integer identity')
    if not (np.all(((1 << K) * rho - c) % p3 == 0)): raise ArithmeticError('finite integer identity')
    if not (np.all((rho[o >= 1] % 3) != 0)): raise ArithmeticError('finite integer identity')
    # E = 2^K + a has image 3^o + rho (direct check on a sample of sources)
    for aa in [0, 1, 2 ** K - 1, (2 ** K) // 3, 12345 % 2 ** K]:
        e = 2 ** K + int(aa); y = e
        for _ in range(K):
            y = y // 2 if y % 2 == 0 else (3 * y + 1) // 2
        if not (y == 3 ** int(o[aa]) + int(rho[aa])): raise ArithmeticError('finite integer identity')
    Y = p3 + rho
    w = z ** o / (1 + z) ** K
    J = np.floor(np.log2(Y.astype(np.float64))).astype(np.int64)
    # exact band index correction
    J = np.where((1 << (J + 1)) <= Y, J + 1, J); J = np.where((1 << J) > Y, J - 1, J)
    pJ = np.bincount(J, weights=w)
    # aggregate mu on distinct Y
    order = np.argsort(Y, kind='stable'); Ys = Y[order]; ws = w[order]
    uniq, start = np.unique(Ys, return_index=True)
    muy = np.add.reduceat(ws, start)
    Ju = J[order][start]; ou = o[order][start]
    nuy = pJ[Ju] / (2.0 ** Ju)
    ratio = muy / nuy
    dlev = np.array([comb(K, oo) >= 3 ** oo for oo in range(K + 1)]); dense = dlev[ou]
    lev = []
    for oo in range(K + 1):
        sel = (o == oo)
        n = int(sel.sum())
        if n == 0: continue
        _, cnt = np.unique(rho[sel], return_counts=True)
        F = cnt.max() * 3 ** oo / comb(K, oo)
        lev.append({"o": oo, "binom": comb(K, oo), "distinct": int(cnt.size),
                    "maxmult": int(cnt.max()), "flat": F,
                    "dense": comb(K, oo) >= 3 ** oo,
                    "tilt_mass": float(comb(K, oo) * z ** oo / (1 + z) ** K)})
    Rd = float(ratio[dense].max()); Rall = float(ratio.max())
    sparse_mass = float(sum(l["tilt_mass"] for l in lev if not l["dense"]))
    rec = {"K": K, "kappaK_Rdense": kappa ** K * Rd, "Rdense": Rd, "Rall": Rall,
           "allowance_A": 0.9 / kappa ** K, "sparse_tilt_mass": sparse_mass,
           "max_dense_level_flat": max(l["flat"] for l in lev if l["dense"]),
           "levels": lev}
    out.append(rec)
    print(K, "R_dense=%.4g kappa^K*R_dense=%.4g A=%.4g R_all=%.4g sparse_mass=%.4g maxflat_dense=%.4g"
          % (Rd, kappa ** K * Rd, 0.9 / kappa ** K, Rall, sparse_mass, rec["max_dense_level_flat"]), flush=True)
json.dump(out, open(sys.argv[3], "w"), indent=1)
