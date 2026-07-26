#!/usr/bin/env python3
"""pod_P12 round 1, part 5: the residue boundary.

Angle with s just ABOVE 1/sqrt(5) (worst-case guaranteed event is
negative there): does single-event pricing still kill random phases
(long gaps G = q_{m+1}+q_m arriving early), or do phases survive?

alpha = [0; 1, 12, 1, 1, 1, ...]: s = 0.4687 > 0.44721.
Also alpha = [0; 1, 30, (1)^inf]: s ~ 0.55 (deep residue).
V_m = max_n [agr - 1 - o_u L3 - s n - c_B]  (same functional as J3).
"""
from fractions import Fraction
from math import log2
from checks_jaws import cf_alpha_and_convergents, mech_word_int, L3


def probe(cf, label, rhos, N=260000):
    alpha, ps, qs = cf_alpha_and_convergents(cf)
    s = float(alpha) * L3 - 1
    Csup = (3 * 2 ** L3) / (2 * (1 - 2 ** (-s)))
    cB = L3 + log2(1 + Csup)
    print(f"alpha={float(alpha):.6f} ({label}) s={s:.4f} "
          f"[1/sqrt5={0.4472136:.4f}] worst-case coeff "
          f"phi(1-s)-2s={1.6180*(1-s)-2*s:+.3f}")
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
            best = -1e18
            bestn = -1
            for n in range(nmax + 1):
                agr = qm + Marr[n]
                ou = pref[n + qm] - pref[n]
                if ou * L3 <= qm:  # subcritical window (cheap check; exact boundary never hit at these scales)
                    continue
                val = (agr - 1 - ou * L3) - (s * n + cB)
                if val > best:
                    best, bestn = val, n
            vals.append((m, qm, best, bestn))
        show = " ".join(f"{v:8.1f}" for m, qm, v, n in vals[-7:])
        print(f"  rho={rlabel:<10} V(last7): {show}")
        print(f"    at (m,q,n*): " + " ".join(f"({m},{qm},{n})"
              for m, qm, v, n in vals[-7:]))


if __name__ == "__main__":
    rhos = [(0, 1, "0"), (1, 3, "1/3"), (355, 1130, "0.3142"),
            (5771, 10000, "0.5771"), (8191, 9973, "0.8213"),
            (12345, 99991, "0.1235")]
    probe([1, 12] + [1] * 60, "s above threshold, 1-tail", rhos)
    print()
    probe([1, 30] + [1] * 64, "deep residue s~0.53, 1-tail", rhos)
