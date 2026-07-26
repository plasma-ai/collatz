#!/usr/bin/env python3
"""pod_P12 round 1, part 6: the edge (alpha ~ gamma) with LEMMA P+-.

Probe j3b exposed the EDGE COINCIDENCE: at s = 0 every long
q_m-agreement position carries a SUBCRITICAL window (the window count
is frozen along an agreement stretch, and the long-agreement cells sit
on the deficient side), so supercritical-only pricing is blind there.

LEMMA P+- (two-sided pricing): if a positive integer x has word
agreement k with a rational rho = P/Q (Q odd), x != rho, and
2^k >= 2|P|, then |Qx - P| >= 2^k gives x >= 2^{k-1}/|Q|.
On a DIVERGENT orbit x_n != rho always (rational points have
eventually periodic orbits), so at the edge the demand at a
long-agreement position n* is  agr - 1 - log2|Q| >= agr - 1 - q_m =
M_m(n*) - 1  (valid once A_u <= 2^{agr-1}, i.e. M >~ 0.6 q_m),
against LOGARITHMIC supply.  This script recomputes the near-gamma
probe with the corrected functional:

    V_m = max_n [ (agr - 1 - cost(u)) - log2(1 + 2n) ],
    cost(u) = o_u L3        if supercritical (log2 q_pole < o_u L3)
            = q_m           if subcritical  (|Q| = 2^{q_m} - 3^{o} < 2^{q_m})
    (both only where A_u <= 2^{agr-1}: require agr >= 1.585 q_m + 2)

Kill of the edge <=> V_m -> infinity.
"""
from math import log2
from checks_jaws import cf_alpha_and_convergents, mech_word_int, L3


def probe_edge(cf, label, rhos, N=260000):
    alpha, ps, qs = cf_alpha_and_convergents(cf)
    s = float(alpha) * L3 - 1
    print(f"alpha={float(alpha):.8f} ({label}) s={s:+.2e}  [P+- functional, log supply]")
    P, Q = alpha.numerator, alpha.denominator
    scales = [(m, qs[m], qs[m + 1]) for m in range(1, len(qs) - 1)
              if qs[m] >= 5 and qs[m + 1] < N // 3]
    for rN, rD, rlabel in rhos:
        w = mech_word_int(P, Q, rN, rD, N)
        pref = [0]
        for letter in w:
            pref.append(pref[-1] + letter)
        vals = []
        for m, qm, qm1 in scales:
            nmax = min(N - qm - 1, 8 * (qm1 + qm))
            Marr = [0] * (nmax + 1)
            M = 0
            for n in range(N - qm - 1, -1, -1):
                M = M + 1 if w[n] == w[n + qm] else 0
                if n <= nmax:
                    Marr[n] = M
            best, bestn, bestkind = -1e18, -1, "?"
            for n in range(nmax + 1):
                agr = qm + Marr[n]
                if agr < 1.585 * qm + 2:      # A_u <= 2^{agr-1} guard
                    continue
                ou = pref[n + qm] - pref[n]
                if ou * L3 > qm:
                    cost, kind = ou * L3, "sup"
                else:
                    cost, kind = qm, "SUB"
                val = (agr - 1 - cost) - log2(1 + 2.0 * n)
                if val > best:
                    best, bestn, bestkind = val, n, kind
            vals.append((m, qm, best, bestn, bestkind))
        show = " ".join(f"{v:8.1f}({k})" for m, q, v, n, k in vals[-6:])
        print(f"  rho={rlabel:<10} V(last6): {show}")
        print("    at (m,q,n*): " + " ".join(f"({m},{q},{n})"
              for m, q, v, n, k in vals[-6:]))


if __name__ == "__main__":
    rhos = [(0, 1, "0"), (355, 1130, "0.3142"),
            (5771, 10000, "0.5771"), (8191, 9973, "0.8213")]
    probe_edge([1, 1, 1, 2, 2, 3, 1, 5, 2] + [1] * 45, "near-gamma", rhos)
