"""Evidence: Evidence for the anchor-hop score/bank identity (star), the
per-hop elimination, and the flat-face bank price.

Tier-0 author-side check.  Exact integers only; no
floating point in any verdict.  Definitions re-implemented from the live ledger
rows (L577(A)-(D) anchors/scores/clearance, L379 THEOREM U).

Per-hop claims checked on every anchor hop of every tested orbit:

  (I1)  THEOREM U:              m' 2^(d'+g) = 3^d m + (2^g - 1)
  (I2)  score-drop identity:    D := B(rho) - B(rho') = 5d + 2g - 3d'
  (E1)  the elimination:        (3d' - 2g) + 5g = 3(d' + g)
        -- i.e. L577(C)'s reset entry and the bank-currency form of (star)
        carry exactly the same per-hop information (PROP 1).
  (I4)  flat hop (D = 0)   =>   m' < m
  (I5)  flat hop           =>   (2m)^15 >= 2^(d + 25 g)        [PROP 2]
  (I6)  flat hop           =>   m > 1  (no flat hop from a bank-1 anchor)

Run-level claim (PROP 3), measured rather than only asserted: for every maximal
run of consecutive flat hops, record (length, source-bank bits, final depth) and
check the telescoped price
  (I7)  (2 m_0)^15 >= 2^(sum_i d_i + 25 sum_i g_i) / 2^(15 * ceil(log2(L+1)))
        -- the run form of PROP 2 with L579(vi)'s epsilon bracket
        (sum eps_i < log2(L+1)) discharged conservatively.

Mutation controls -- each counts how often the MUTATED claim is FALSE, so a
zero count means the corresponding check is vacuous:
  (M1) score drop with the wrong gap coefficient (2g -> 3g)
  (M2) THEOREM U with the carry sign flipped
  (M3) PROP 2 with the exponent raised by 15 (is the bound near-tight?)
  (M4) "m' < m on EVERY hop", not only flat ones
"""

import sys


def v2(n):
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def anchors_of(seed, cap=200000):
    xs = [seed]
    x = seed
    while x != 1:
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        xs.append(x)
        if len(xs) > cap:
            raise RuntimeError("cap")
    a = [v2(x + 1) for x in xs]
    rows = []
    for t in range(len(xs)):
        if a[t] >= 1 and (t == 0 or a[t - 1] == 0):
            d = a[t]
            rows.append({"rho": t, "d": d, "e": t + d, "m": (xs[t] + 1) >> d,
                         "B": 3 * d - 2 * t})
    return rows


def main():
    seed_max = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    extras = [27, 703, 26623, 908577341, 2 ** 20 - 1, 2 ** 31 - 1,
              2 ** 61 - 1, 46856990301342269]
    counts = {k: 0 for k in ("hops", "flat_hops", "flat_runs", "bank1_anchors",
                             "bank1_flat_candidates")}
    fails = {k: [] for k in ("I1", "I2", "E1", "I4", "I5", "I6", "I7")}
    fired = {k: 0 for k in ("M1", "M2", "M3", "M4")}
    runlen = {}                       # length -> count
    frontier = []                     # (length, source bank bits, final depth)

    for seed in list(range(1, seed_max, 2)) + extras:
        rows = anchors_of(seed)
        run = []                      # [(d, g, m_source)] of the current run
        for i in range(len(rows) - 1):
            s, t = rows[i], rows[i + 1]
            d, m, dp, mp = s["d"], s["m"], t["d"], t["m"]
            g = t["rho"] - s["e"]
            counts["hops"] += 1
            if m == 1:
                counts["bank1_anchors"] += 1

            if mp * 2 ** (dp + g) != 3 ** d * m + (2 ** g - 1):
                fails["I1"].append((seed, i))
            if mp * 2 ** (dp + g) != 3 ** d * m + (1 - 2 ** g):
                fired["M2"] += 1                      # sign mutation detected

            D = s["B"] - t["B"]
            if D != 5 * d + 2 * g - 3 * dp:
                fails["I2"].append((seed, i))
            if D != 5 * d + 3 * g - 3 * dp:
                fired["M1"] += 1                      # coefficient mutation
            if (3 * dp - 2 * g) + 5 * g != 3 * (dp + g):
                fails["E1"].append((seed, i))
            if not mp < m:
                fired["M4"] += 1                      # not true off the flat face

            if D == 0:
                counts["flat_hops"] += 1
                run.append((d, g, m))
                if not mp < m:
                    fails["I4"].append((seed, i, d, g, m, mp))
                if not (2 * m) ** 15 >= 2 ** (d + 25 * g):
                    fails["I5"].append((seed, i, d, g, m))
                if not (2 * m) ** 15 >= 2 ** (d + 25 * g + 15):
                    fired["M3"] += 1                  # bound is near-tight here
                if m <= 1:
                    fails["I6"].append((seed, i, d, g, m))
            elif run:
                counts["flat_runs"] += 1
                runlen[len(run)] = runlen.get(len(run), 0) + 1
                m0 = run[0][2]
                need = sum(r[0] for r in run) + 25 * sum(r[1] for r in run)
                slack = 15 * (len(run) + 1).bit_length()
                if not (2 * m0) ** 15 * 2 ** slack >= 2 ** need:
                    fails["I7"].append((seed, len(run), m0.bit_length(), need))
                frontier.append((len(run), m0.bit_length(), rows[i]["d"]))
                run = []
        if run:
            counts["flat_runs"] += 1
            runlen[len(run)] = runlen.get(len(run), 0) + 1

    # PROP 2 read as a screen on bank-1 anchors: enumerate every (d, g) with
    # 3 | d+g and check that m = 1 is arithmetically impossible on a flat hop.
    for d in range(1, 200):
        for g in range(1, 60):
            if (d + g) % 3:
                continue
            dp = (5 * d + 2 * g) // 3
            if 3 ** d * 1 + 2 ** g - 1 >= 2 ** (dp + g):
                counts["bank1_flat_candidates"] += 1

    print("COUNTS", counts)
    print("FLAT_RUN_LENGTHS", dict(sorted(runlen.items())))
    top = sorted(frontier, reverse=True)[:6]
    print("LONGEST_RUNS (length, source_bank_bits, depth_at_end)", top)
    print("FAILURES", {k: v[:3] for k, v in fails.items() if v})
    print("MUTATION_HITS", fired)
    ok = (not any(fails.values()) and all(fired[k] for k in fired)
          and counts["bank1_flat_candidates"] == 0)
    print("RESULT", "GREEN" if ok else "RED")


main()
