#!/usr/bin/env python3
"""pod_P12 round 1, part 4 (J4): return-gap structure of the splitting set.

For a Sturmian word w of angle alpha (any phase), the mismatch set
S_m = { t : w[t] != w[t + q_m] } drives the demand game: hitting times
into S_m are the extra agreement M_m(n).  Claim to verify:

  (i)  S_m visits come in pairs (t, t+1) (the two components of J_m are
       one rotation step apart), up to boundary effects;
  (ii) the gaps between consecutive PAIRS take at most three values,
       from {q_{m+1} - 1, q_{m+1} + q_m - 1, ...} (i.e. every gap is
       >= q_{m+1} - 2);
  (iii) hence for every position n, within n' - n <= (max gap ~
       q_{m+1}+q_m+1) there is n' with M_m(n') >= q_{m+1} - 3.

Machine leg: exact integer mechanical words, several angles x phases
x scales; print the observed gap-value sets.
"""
from fractions import Fraction
from math import log2

L3 = log2(3)


def cf_alpha_and_convergents(cf):
    ps, qs = [0, 1], [1, 0]
    for a in [0] + list(cf):
        ps.append(a * ps[-1] + ps[-2])
        qs.append(a * qs[-1] + qs[-2])
    return Fraction(ps[-1], qs[-1]), ps[3:], qs[3:]


def mech_word_int(P, Q, rN, rD, length):
    den = Q * rD
    prev = (rN * Q) // den
    w = []
    for n in range(1, length + 1):
        cur = (n * P * rD + rN * Q) // den
        w.append(cur - prev)
        prev = cur
    return w


def j4():
    print("== J4: return-gap structure of the mismatch set S_m ==")
    angles = [
        ([1, 2] + [1] * 40, "1-tail"),
        ([1, 2] + [2] * 28, "2-tail"),
        ([1, 9] + [1] * 40, "high-s 1-tail"),
        ([1, 2, 3, 1, 4, 2, 1, 1, 3, 2, 1, 4, 1, 2, 3, 1] * 3, "mixed"),
    ]
    rhos = [(0, 1), (355, 1130), (5771, 10000), (8191, 9973)]
    N = 200000
    for cf, label in angles:
        alpha, ps, qs = cf_alpha_and_convergents(cf)
        print(f"  alpha={float(alpha):.6f} ({label})")
        P, Q = alpha.numerator, alpha.denominator
        for rN, rD in rhos:
            w = mech_word_int(P, Q, rN, rD, N)
            for m in range(3, len(qs) - 1):
                qm, qm1 = qs[m], qs[m + 1]
                if qm < 10 or 4 * (qm1 + qm) > N:
                    continue
                S = [t for t in range(N - qm) if w[t] != w[t + qm]]
                # pair structure: consecutive mismatches
                sing = [t for i, t in enumerate(S)
                        if (i == 0 or S[i - 1] != t - 1)
                        and (i == len(S) - 1 or S[i + 1] != t + 1)]
                # gaps between pair-starts
                starts = [t for i, t in enumerate(S)
                          if i == 0 or S[i - 1] < t - 1]
                gaps = {starts[i + 1] - starts[i]
                        for i in range(len(starts) - 1)}
                gapset = sorted(gaps)
                ok = all(g >= qm1 - 2 for g in gapset)
                rel = sorted({(g - qm1, (g - qm1) % qm) for g in gapset})
                print(f"    rho={rN}/{rD} m={m} q={qm} q'={qm1}: "
                      f"gaps-q' = {sorted(g - qm1 for g in gapset)} "
                      f"singletons={len(sing)} allgaps>=q'-2: {ok}")
    print("  (claim (ii): every printed gap-q' >= -2 and in {0-ish, q_m-ish})")


if __name__ == "__main__":
    j4()
