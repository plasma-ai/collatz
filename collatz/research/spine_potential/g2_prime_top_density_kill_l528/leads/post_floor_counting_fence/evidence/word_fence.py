# The post-FLOOR word-level fence: the author's check of this lead's own claim.
#
# QUESTION.  The residual PF-H2- excludes  Div & H2_V & NT & (F).  Everything
# FLOOR contributes (NT; summable dyadic occupancy; the convergent ledgers) is a
# DENSITY/AVERAGE statement about the parity word.  H2_V is a COFINALITY
# statement about a subsequence.  Can a parity word satisfy the whole post-FLOOR
# conjunction at once?  If yes, no word-level (counting) argument can prove
# PF-H2-, and the residual is forced onto the value side.
#
# CONSTRUCTION.  By L265 RL1 the word IS the arrival-depth profile: a maximal
# 1-run of length r is entered at depth exactly r and the depths inside it read
# r, r-1, ..., 1, then 0 at the even exit.  So a schedule of (run, gap) pairs
# determines the depth profile, hence pd, hence H2.  Take the period
#
#        (r,g) = (1,1)  followed by  m copies of (2,1)
#
# so every period contributes one depth-1 anchor (the shallow cell H2 wants)
# and m depth-2 anchors (the ballast that funds growth).  Over one period
# O += 1 + 2m and N += 2 + 3m, so A = 3^O / 2^N grows iff 3^(1+2m) > 2^(2+3m),
# i.e. iff m >= 3.  Everything below is exact integer arithmetic.

import argparse
import json
from fractions import Fraction


def build(m, periods):
    """The (run, gap) schedule and its exact depth profile on the T-clock."""
    word, depth, anchors = [], [], []
    for _ in range(periods):
        for r, g in [(1, 1)] + [(2, 1)] * m:
            anchors.append((len(word), r))            # (T-time, arrival depth)
            for s in range(r):                        # the climb: depths r..1
                word.append(1)
                depth.append(r - s)
            for _ in range(g):                        # the even gap: depth 0
                word.append(0)
                depth.append(0)
    return word, depth, anchors


def D3(depth, k, horizon):
    """max_{t>=0} (3 depth[k+t] - 2t), truncated at the certified stopping rule
    (3^3 < 2^5 makes t > 3*depth[k]/2 + 2 unable to win)."""
    best = 3 * depth[k]
    tmax = min(horizon - k - 1, 3 * depth[k] // 2 + 4)
    for t in range(1, tmax + 1):
        val = 3 * depth[k + t] - 2 * t
        if val > best:
            best = val
    return best


def audit(m, periods, V):
    word, depth, anchors = build(m, periods)
    horizon = len(word)

    # NT / divergence: A(N) = 3^O(N) / 2^N, exact
    O = 0
    minA_tail, A_at = None, []
    for N in range(1, horizon + 1):
        if word[N - 1]:
            O += 1
        A = Fraction(3 ** O, 2 ** N)
        A_at.append(A)
        if N > horizon // 2 and (minA_tail is None or A < minA_tail):
            minA_tail = A
    A_final = A_at[-1]

    # NT itself: for each fixed W, is {N : A(N) <= 2^W} finite in this prefix?
    # A grows geometrically, so record the last tame time at each width.
    last_tame = {}
    for W in range(0, 9):
        lt = [N for N in range(1, horizon + 1) if A_at[N - 1] <= 2 ** W]
        last_tame[W] = lt[-1] if lt else None

    # H2: pd times of depth <= V, and their density
    pd_shallow = []
    for k in range(horizon - 8 * (V + 4)):
        if depth[k] == 0 or depth[k] > V:
            continue
        if D3(depth, k, horizon) == 3 * depth[k]:
            pd_shallow.append(k)

    # FLOOR occupancy proxy: with A growing geometrically the renormalized value
    # grows geometrically, so each dyadic block is visited O(1) times.  Count the
    # visits per dyadic block of the exact value proxy R_p = A at odd points.
    visits = {}
    for N in range(1, horizon + 1):
        if word[N - 1]:
            j = (A_at[N - 1].numerator * 1).bit_length() - \
                (A_at[N - 1].denominator).bit_length()
            visits[j] = visits.get(j, 0) + 1
    maxvisit = max(visits.values()) if visits else 0

    # average run length (NT forces >= 1/(log2 3 - 1) ~ 1.7095)
    total_runs = len(anchors)
    avg_run = Fraction(sum(r for _, r in anchors), total_runs)

    return {
        "m": m, "periods": periods, "V": V, "horizon": horizon,
        "A_final_log2_numer_minus_denom": A_final.numerator.bit_length()
                                          - A_final.denominator.bit_length(),
        "A_final_gt_1": A_final > 1,
        "A_monotone_growing_over_periods": all(
            A_at[(2 + 3 * m) * (p + 1) - 1] > A_at[(2 + 3 * m) * p - 1]
            for p in range(1, periods - 1)
        ),
        "last_tame_time_by_width": last_tame,
        "shallow_pd_times": len(pd_shallow),
        "shallow_pd_density": float(Fraction(len(pd_shallow), horizon)),
        "first_shallow_pd_times": pd_shallow[:10],
        "max_visits_per_dyadic_block": maxvisit,
        "average_run_length": float(avg_run),
        "average_run_length_needed": 1 / (3 ** 0.5 * 0 + 0.5849625007211562),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--m", type=int, default=3)
    ap.add_argument("--periods", type=int, default=60)
    ap.add_argument("--depth-cap", type=int, default=1)
    ap.add_argument("--output", required=True)
    args = ap.parse_args()

    print("4.8")
    rows = []
    for m in (2, args.m, args.m + 2):
        r = audit(m, args.periods, args.depth_cap)
        rows.append(r)
        print(f"m={m:2d}  A_final>1={r['A_final_gt_1']}  "
              f"log2 A_final~{r['A_final_log2_numer_minus_denom']}  "
              f"A growing per period={r['A_monotone_growing_over_periods']}  "
              f"shallow pd times={r['shallow_pd_times']} "
              f"(density {r['shallow_pd_density']:.4f})  "
              f"max dyadic visits={r['max_visits_per_dyadic_block']}  "
              f"avg run={r['average_run_length']:.4f}")
        print(f"      last W-tame time by width: {r['last_tame_time_by_width']}")

    good = [r for r in rows if r["A_final_gt_1"]
            and r["A_monotone_growing_over_periods"]
            and r["shallow_pd_times"] > 0
            and r["max_visits_per_dyadic_block"] <= 4]
    print("WORD_LEVEL_POST_FLOOR_COUNTERMODEL_EXISTS" if good
          else "NO_COUNTERMODEL_IN_THIS_FAMILY")
    if good:
        print(f"      witness family members: m in "
              f"{[r['m'] for r in good]}; m=2 must FAIL (it does: "
              f"A_final>1 = {rows[0]['A_final_gt_1']})")

    with open(args.output, "w") as fh:
        json.dump({"iter": "4.8", "rows": rows,
                   "countermodel_exists": bool(good)}, fh, indent=2,
                  sort_keys=True)
        fh.write("\n")
    print(args.output)


if __name__ == "__main__":
    main()
