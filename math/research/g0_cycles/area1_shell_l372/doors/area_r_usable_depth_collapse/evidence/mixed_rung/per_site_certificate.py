"""Exact per-site size certificate for the mixed rung, at EVERY letter-valid
site of every level j = 3..13, in both frames -- stronger than the attack's
per-level envelope + per-site witness split.

For each site the certificate is an exact integer inequality bounding |C|:
  frame T:  |C_T| <= 2^{A-V} + c|U| 3^B                        (< M required)
  frame H:  |C_H| <= 2^{max(p'-2-V,0)} 3^{q-B} + c|U| 2^{max(V-p'+2,0)}
Powers of three are carried incrementally (ascending for 3^{q-B}, descending
for 3^B), so the whole sweep is O(q) big-int operations per level.
Nonvanishing is the mod-2/mod-3 witness, recorded separately per site.
"""

import sys

CF = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55]
CONV, hm1, km1, h, k = [], 1, 0, CF[0], 1
CONV.append((h, k))
for a in CF[1:]:
    h, hm1 = a * h + hm1, h
    k, km1 = a * k + km1, k
    CONV.append((h, k))
WD = {0: [1], 1: [2]}
for j in range(2, 15):
    WD[j] = WD[j - 1] * CF[j] + WD[j - 2]

TOTAL = {"sites": 0, "T": 0, "H": 0, "size_fail": 0, "wit_fail": 0}
# The certified baseline (mixed_rung.md section 3): exactly these five
# base-level size failures, all closed by the exact finite scans; zero
# failures of any kind at the analytic levels 7 <= j <= 13.
EXPECTED_FAILS = {
    (3, "P", -1, "H", "size"), (3, "N", 5, "H", "size"),
    (4, "P", 9, "H", "size"), (4, "N", 10, "H", "size"),
    (6, "P", 50, "H", "size"),
}
ALL_FAILS = set()

for j in range(3, 14):
    p, q = CONV[j]
    pp, qp = CONV[j - 1]
    qn = CONV[j + 1][1]
    word = WD[j]
    hts = [0] * q
    for i in range(1, q):
        hts[i] = hts[i - 1] + word[i - 1]
    D = (1 << p) - 3 ** q
    M = abs(D)
    U = (1 << pp) - 3 ** qp
    A = p + pp - 2
    # T threshold: least s with 3^{s-q'-4} >= q^+   (Q = log_3 q^+)
    acc, e = 1, 0
    while acc < qn:
        acc *= 3
        e += 1
    thr = qp + 4 + e
    sites = tsites = hsites = szf = wf = 0
    fails = []

    for br, delta, c in (("P", 2, 13), ("N", 0, 1)):
        lifts = list(range(-1, q - 1)) if br == "P" else list(range(1, q + 1))

        def coords(s):
            if br == "P":
                V = -word[q - 1] if s == -1 else hts[s]
                return V, q - s - 2
            V = (p if s == q else hts[s]) - 1
            return V, q - s

        def is_valid(s):
            r = s % q
            if br == "P":
                return word[r] == 2 and word[(r + 1) % q] == 2
            return word[(r - 1) % q] == 2 and word[r] == 2

        # ascending pass: H frame, carries 3^{q-B} = 3^{s+delta}
        P3 = 3 ** (lifts[0] + delta)
        for s in lifts:
            if s >= thr:
                break
            if is_valid(s):
                V, B = coords(s)
                assert q - B == s + delta
                if V <= pp - 2:
                    t1, t2 = (1 << (pp - 2 - V)) * P3, c * abs(U)
                else:
                    t1, t2 = P3, c * abs(U) * (1 << (V - pp + 2))
                sites += 1
                hsites += 1
                if not t1 + t2 < M:
                    szf += 1
                    fails.append((br, s, "H", "size"))
                # H witness: 3 | first term, 3 nmid second
                if not ((q - B) >= 1 and (c * U * pow(2, max(V + p - min(A, V + p), 0), 3)) % 3 != 0):
                    wf += 1
                    fails.append((br, s, "H", "witness"))
            P3 *= 3

        # descending pass: T frame, carries 3^B and c|U|3^B
        P3B, UY = 1, c * abs(U)
        for s in reversed(lifts):
            if s >= thr and is_valid(s):
                V, B = coords(s)
                sites += 1
                tsites += 1
                if not (1 << (A - V)) + UY < M:
                    szf += 1
                    fails.append((br, s, "T", "size"))
                # T witness: B>=1 -> mod 3;  B=0 -> parity
                okw = (pow(2, A - V, 3) != 0) if B >= 1 else (A - V >= 1 and (c * U) % 2 != 0)
                if not okw:
                    wf += 1
                    fails.append((br, s, "T", "witness"))
            P3B *= 3
            UY *= 3

    TOTAL["sites"] += sites
    TOTAL["T"] += tsites
    TOTAL["H"] += hsites
    TOTAL["size_fail"] += szf
    TOTAL["wit_fail"] += wf
    ALL_FAILS.update((j,) + tuple(f) for f in fails)
    print(f"  j={j:2d} q={q:6d} thr(s>=T)={thr:6d} valid_sites={sites:6d} "
          f"(T={tsites:6d} H={hsites:6d}) size_fail={szf} wit_fail={wf} "
          f"{fails[:6]}")
    sys.stdout.flush()

print()
print(f"TOTAL letter-valid sites certified: {TOTAL['sites']} "
      f"(T={TOTAL['T']}, H={TOTAL['H']})")
print(f"size failures: {TOTAL['size_fail']}   witness failures: {TOTAL['wit_fail']}")
# The pinned baseline gates BOTH surfaces: the failure set AND the exact
# per-run totals over levels 3..13 — a run that silently drops sites (or a
# whole level) must exit 1 even when the five expected failures survive.
EXPECTED_TOTALS = {"sites": 146008, "T": 64711, "H": 81297,
                   "size_fail": 5, "wit_fail": 0}
if ALL_FAILS == EXPECTED_FAILS and TOTAL == EXPECTED_TOTALS:
    print("FAILURE SET == CERTIFIED BASELINE (five base-level sites) AND "
          "TOTALS == PINNED (sites=146008, T=64711, H=81297); exit 0")
    sys.exit(0)
print(f"DEVIATION FROM CERTIFIED BASELINE: "
      f"unexpected={sorted(ALL_FAILS - EXPECTED_FAILS)} "
      f"missing={sorted(EXPECTED_FAILS - ALL_FAILS)} "
      f"totals={TOTAL} vs pinned={EXPECTED_TOTALS}; exit 1")
sys.exit(1)
