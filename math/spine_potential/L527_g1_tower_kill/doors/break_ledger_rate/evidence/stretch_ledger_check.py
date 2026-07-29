"""Evidence: The accumulated stretch ledger on all-pd anchor stretches.

Claim (PROP 5): on any maximal stretch rho_1 < ... < rho_N of consecutive
anchors that are ALL pd, with gaps g_n and depths d_n,

        sum_{n<N} Q_n  +  2 * sum_{n<N} g_n  =  3 * sum_{n<=N} d_n - 3 d_1 .

Consequences checked here:
  * clearance and even steps SPLIT one budget: more clearance forces FEWER even
    steps -- so an even-step lower bound in the clearance's own currency runs
    against the ledger, not merely unproved;
  * average-depth demand: if Q_n > V on the stretch then
        3 * sum d_n > (N-1)(V+2) + 3 d_1,
    i.e. mean depth > (N-1)(V+2)/(3N) -- stronger than the pointwise Q/5 floor.

Exact integers only.  Mutation controls: wrong coefficient (2g -> g), and the
same identity asserted on stretches containing a NON-pd anchor (must fail).
"""

import sys


def v2(n):
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def anchor_rows(seed, cap=200000):
    xs = [seed]
    x = seed
    while x != 1:
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        xs.append(x)
        if len(xs) > cap:
            raise RuntimeError("cap")
    a = [v2(x + 1) for x in xs]
    B = [3 * a[t] - 2 * t for t in range(len(xs))]
    suf, run = [0] * len(xs), -10 ** 30
    for t in range(len(xs) - 1, -1, -1):
        run = max(run, B[t])
        suf[t] = run
    rows = []
    for t in range(len(xs)):
        if a[t] >= 1 and (t == 0 or a[t - 1] == 0):
            rows.append({"rho": t, "d": a[t], "e": t + a[t],
                         "pd": B[t] == suf[t]})
    for i, r in enumerate(rows):
        best = None
        for j in range(i + 1, len(rows)):
            val = 3 * rows[j]["d"] - 2 * (rows[j]["rho"] - r["e"])
            best = val if best is None else max(best, val)
        r["Q"] = max(0, best if best is not None else 0)
    return rows


def main():
    seed_max = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    stats = {"stretches": 0, "hops_in_stretches": 0, "max_len": 0,
             "mixed_stretches_tested": 0}
    fails, mut = [], {"coef": 0, "mixed": 0}
    best_avg = []                       # (V, mean depth * 3, N) frontier rows

    for seed in list(range(1, seed_max, 2)) + [27, 703, 26623, 908577341]:
        rows = anchor_rows(seed)
        i = 0
        while i < len(rows):
            if not rows[i]["pd"]:
                i += 1
                continue
            j = i
            while j + 1 < len(rows) and rows[j + 1]["pd"]:
                j += 1
            seg = rows[i:j + 1]
            N = len(seg)
            # the ledger is the sum of the UNCLIPPED reset identities, so it
            # needs the positive-clearance qualifier the whole family carries
            # (automatic on an H1 tail, where Q -> infinity)
            if N >= 2 and all(s["Q"] > 0 for s in seg[:-1]):
                stats["stretches"] += 1
                stats["hops_in_stretches"] += N - 1
                stats["max_len"] = max(stats["max_len"], N)
                gaps = [seg[k + 1]["rho"] - seg[k]["e"] for k in range(N - 1)]
                sumQ = sum(s["Q"] for s in seg[:-1])
                sumd = sum(s["d"] for s in seg)
                lhs = sumQ + 2 * sum(gaps)
                rhs = 3 * sumd - 3 * seg[0]["d"]
                if lhs != rhs:
                    fails.append((seed, seg[0]["rho"], N, lhs, rhs))
                if sumQ + sum(gaps) != rhs:
                    mut["coef"] += 1
                V = min(s["Q"] for s in seg[:-1])
                # V = min Q on the stretch, so Q_n >= V and the bound is >=;
                # under H1 (Q_n > V) the same line reads strictly
                if 3 * sumd < (N - 1) * (V + 2) + 3 * seg[0]["d"]:
                    fails.append(("avgdepth", seed, N, V, sumd))
                if N >= 4:
                    best_avg.append((V, 3 * sumd, N, seed))
            i = j + 1

        # mutation: the identity on a stretch that contains a non-pd anchor
        for k in range(len(rows) - 3):
            seg = rows[k:k + 4]
            if all(s["pd"] for s in seg):
                continue
            stats["mixed_stretches_tested"] += 1
            gaps = [seg[t + 1]["rho"] - seg[t]["e"] for t in range(3)]
            lhs = sum(s["Q"] for s in seg[:-1]) + 2 * sum(gaps)
            rhs = 3 * sum(s["d"] for s in seg) - 3 * seg[0]["d"]
            if lhs != rhs:
                mut["mixed"] += 1

    print("STATS", stats)
    print("FAILURES", fails[:5], "count", len(fails))
    print("MUTATION_HITS", mut)
    top = sorted(best_avg, reverse=True)[:5]
    print("AVG_DEPTH_FRONTIER (minQ, 3*sum_d, N, seed)", top)
    print("RESULT", "GREEN" if not fails and mut["coef"] and mut["mixed"]
          else "RED")


main()
