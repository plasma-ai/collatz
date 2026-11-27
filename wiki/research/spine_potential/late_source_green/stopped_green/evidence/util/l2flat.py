"""L^2 flatness of the horizon law: Phi_K = sum_y mu_K(y)^2/nu_K(y) (=1 iff mu_K=nu_K),
also restricted to levels with binom(K,o)>=3^o.  Compare with A_K^2=(0.9/kappa^K)^2.
Floating diagnostic; counts exact."""
import sys, json
import numpy as np
from math import comb
q = 0.25; z = 3 ** q; kappa = (1 + z) / 2 ** (1 + q)
res = []
for K in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
    a = np.arange(2 ** K, dtype=np.int64); x = a.copy(); o = np.zeros_like(a)
    for t in range(K):
        odd = (x & 1).astype(bool); x = np.where(odd, (3 * x + 1) // 2, x // 2); o += odd
    Y = 3 ** o + x; w = z ** o / (1 + z) ** K
    J = np.array([int(v).bit_length() - 1 for v in Y]) if K <= 12 else None
    if J is None:
        J = np.floor(np.log2(Y.astype(np.float64))).astype(np.int64)
        J = np.where((np.int64(1) << (J + 1)) <= Y, J + 1, J); J = np.where((np.int64(1) << J) > Y, J - 1, J)
    pJ = np.bincount(J, weights=w)
    u, inv = np.unique(Y, return_inverse=True)
    muy = np.bincount(inv, weights=w)
    Ju = np.zeros(u.size, dtype=np.int64); Ju[inv] = J; ou = np.zeros(u.size, dtype=np.int64); ou[inv] = o
    nuy = pJ[Ju] / 2.0 ** Ju
    dl = np.array([comb(K, k) >= 3 ** k for k in range(K + 1)])[ou]
    phi = float((muy ** 2 / nuy).sum()); phid = float((muy[dl] ** 2 / nuy[dl]).sum())
    md = float(muy[dl].sum())
    r = {"K": K, "Phi": phi, "Phi_dense": phid, "dense_mass": md, "A2": (0.9 / kappa ** K) ** 2,
         "kappa2K_Phi": kappa ** (2 * K) * phi}
    res.append(r)
    print(K, "Phi=%.4g Phi_dense=%.4g dense_mass=%.3f A^2=%.4g kappa^2K*Phi=%.4g" % (phi, phid, md, r["A2"], r["kappa2K_Phi"]), flush=True)
json.dump(res, open(sys.argv[3], "w"), indent=1)
