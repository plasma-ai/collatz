"""Finite diagnostic of the L11977 collision criterion.
FF(K,A) holds at s if A(1-P_low)>1 and
  2^s coll_s - 1 <= (A(1-P_low)-1)^2 / ((kappa2/kappa^2)^s - 1),
coll_s = sum_r pi_s(r)^2, pi_s = law of Y mod 2^s under mu_K, P_low = mu_K(J(Y)<s).
Reports, for A=.9 kappa^(-K), the set of s<=K certified, and the trivial window
(1.1365^s<=A(1-P_low)).  Floating diagnostic."""
import sys, json
import numpy as np
q = .25; z = 3 ** q; kap = (1 + z) / 2 ** (1 + q); kap2 = (2 ** (-2 * q) + 1.5 ** (2 * q)) / 2
res = {}
for K in [int(k) for k in sys.argv[1:-1]]:
    a = np.arange(2 ** K, dtype=np.int64); x = a.copy(); o = np.zeros_like(a)
    for t in range(K):
        odd = (x & 1).astype(bool); x = np.where(odd, (3 * x + 1) // 2, x // 2); o += odd
    Y = 3 ** o + x; w = z ** o / (1 + z) ** K
    J = np.floor(np.log2(Y.astype(np.float64))).astype(np.int64)
    J = np.where((np.int64(1) << (J + 1)) <= Y, J + 1, J); J = np.where((np.int64(1) << J) > Y, J - 1, J)
    A = .9 / kap ** K
    rows = []
    for s in range(1, K + 1):
        r = Y & ((1 << s) - 1)
        pi = np.bincount(r, weights=w, minlength=1 << s)
        excess = float((1 << s) * (pi ** 2).sum() - 1)
        plow = float(w[J < s].sum())
        room = A * (1 - plow) - 1
        rhs = room ** 2 / ((kap2 / kap ** 2) ** s - 1) if room > 0 else -1.0
        triv = (1.1365 ** s) <= A * (1 - plow)
        rows.append({"s": s, "excess": excess, "plow": plow, "rhs": rhs, "L2_ok": room > 0 and excess <= rhs, "trivial_ok": bool(triv)})
    okL2 = [r["s"] for r in rows if r["L2_ok"]]; okT = [r["s"] for r in rows if r["trivial_ok"]]
    first_fail = next((r["s"] for r in rows if not r["L2_ok"]), None)
    print("K", K, "A %.3f" % A, "L2 certifies s=1..%s" % ((first_fail - 1) if first_fail else K),
          "trivial s<=%d" % (max(okT) if okT else 0),
          " sample:", " ".join("s%d:ex=%.3g/rhs=%.3g/pl=%.2f" % (r["s"], r["excess"], r["rhs"], r["plow"]) for r in rows if r["s"] in (4, 8, 12, 16, 18, 20, 22) ))
    res[K] = rows
json.dump(res, open(sys.argv[-1], "w"))
