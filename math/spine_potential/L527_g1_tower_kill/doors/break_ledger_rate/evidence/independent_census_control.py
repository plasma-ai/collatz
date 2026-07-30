"""Independent control for the exit census (fresh re-implementation).

Written from the census definitions as stated on the door page, not from the
driver's code path: orbits, depths, scores, pd anchors, hops, the near-critical
regime, maximal stretches, generalized exits, and the exit classification are
re-implemented here from scratch.  It recomputes the headline counts and adds
three controls the author did not run:

  C1  conservation:  anchor_hops == generalized_exits + sum(len * #stretches)
  C2  the m' == m cross-tab, split by empty/nonempty regime prelude
      (the census reports 43,532 zero bank-deltas overall but 0 after a
      nonempty stretch -- exactly the shape an off-by-one in the stretch
      bookkeeping would produce)
  C3  the exact clearance ceiling  Q <= 5d  at every pd anchor (the seam the
      threshold composition's display (2) leans on), checked at ALL pd anchors
      rather than only at eligible exit windows

Usage:
  python independent_census_control.py [--seed-max 100000] [--json OUT]
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from collections import Counter
from math import gcd

TAIL_PAD = 32


def orbit(seed: int, step_cap: int) -> tuple[list[int], int]:
    """Shortcut-T orbit to the first hit of 1, plus TAIL_PAD periodic steps."""
    xs = [seed]
    x = seed
    steps = 0
    while x != 1:
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        xs.append(x)
        steps += 1
        if steps > step_cap:
            raise RuntimeError(f"step cap hit by {seed}")
    hit = steps
    for _ in range(TAIL_PAD):
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        xs.append(x)
    return xs, hit


def anchors_of(xs: list[int], hit: int) -> list[dict]:
    """Anchors = starts of maximal odd runs at index <= hit, with pd and Q.

    Independent derivation: walk the orbit and open an anchor whenever an odd
    value follows an even one (or opens the orbit).  Depth is read as the
    length of the odd run that starts there, and cross-checked against
    v2(x+1); the two agree only if the odd-run structure is what the corpus
    says it is, so this doubles as a THEOREM-U-shaped structural check.
    """
    n = len(xs)
    dep = [((x + 1) & -(x + 1)).bit_length() - 1 for x in xs]
    score = [3 * dep[k] - 2 * k for k in range(n)]
    suffix = [0] * n
    running = -(1 << 62)
    for k in range(n - 1, -1, -1):
        running = max(running, score[k])
        suffix[k] = running

    rows = []
    k = 0
    while k <= hit:
        if xs[k] % 2 == 1 and (k == 0 or xs[k - 1] % 2 == 0):
            # length of the maximal odd run starting at k
            run = 0
            j = k
            while xs[j] % 2 == 1:
                run += 1
                j += 1
            if run != dep[k]:
                raise AssertionError(f"odd-run length != v2(x+1) at {k}")
            rows.append(
                {
                    "r": k,
                    "d": run,
                    "e": k + run,
                    "m": (xs[k] + 1) >> run,
                    "pd": score[k] == suffix[k],
                    "Q": suffix[k + run] + 2 * (k + run),
                }
            )
        k += 1
    return rows


def corpus(seed_max: int) -> list[int]:
    """The corpus exactly as CENSUS.md documents it."""
    seeds = set(range(1, seed_max))
    seeds |= set(range(1, min(seed_max, 8_000)))
    seeds |= set(range(1, min(seed_max, 40_000), 2))
    seeds |= {
        27, 703, 26_623, 908_577_341, 670_617_279,
        2**20 - 1, 2**20 - 3, 2**20 - 5, 2**24 - 3, 2**24 - 5,
        2**31 - 1, 2**61 - 1, 2**89 - 1, 2**101 - 1, 2**127 - 1,
        46_856_990_301_342_269,
    }
    seeds |= {
        2**n - off
        for n in range(2, 201)
        for off in (1, 3, 5)
        if 2**n - off >= 1 and (2**n - off) % 2 == 1
    }
    return sorted(seeds)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed-max", type=int, default=100_000)
    ap.add_argument("--step-cap", type=int, default=500_000)
    ap.add_argument("--json", default=None)
    args = ap.parse_args()

    seeds = corpus(args.seed_max)
    c: Counter[str] = Counter()
    stretch: Counter[int] = Counter()
    failures: list = []
    c["seeds"] = len(seeds)

    for seed in seeds:
        xs, hit = orbit(seed, args.step_cap)
        rows = anchors_of(xs, hit)
        c["anchors"] += len(rows)

        # C3: Q <= 5d at every pd anchor, exact integers.
        for row in rows:
            if row["pd"] and row["Q"] > 5 * row["d"]:
                failures.append(("Q_gt_5d", seed, row["r"], row["Q"], row["d"]))

        run_len = 0
        for a, b in zip(rows, rows[1:]):
            d, dp, m, mp = a["d"], b["d"], a["m"], b["m"]
            g = b["r"] - a["e"]
            c["anchor_hops"] += 1
            if g < 1:
                failures.append(("nonpositive_gap", seed, g))
                continue
            carry = 2**g - 1
            s = gcd(m, mp)
            if mp * 2 ** (dp + g) != 3**d * m + carry:
                failures.append(("THEOREM_U", seed, a["r"]))
            if carry % s:
                failures.append(("cofactor_divisibility", seed, a["r"]))
            if g == 1 and mp <= m:
                run_len += 1
                continue

            c["generalized_exits"] += 1
            if run_len:
                stretch[run_len] += 1
                c["exits_after_nonempty_stretch"] += 1
            else:
                c["zero_prelude_complement_hops"] += 1

            bank_up = mp > m
            cls = (
                "joint" if (g >= 2 and bank_up)
                else "g_ge_2_only" if g >= 2
                else "bank_increase_g1"
            )
            if g < 2 and not bank_up:
                failures.append(("classification_not_exhaustive", seed, a["r"]))
            c[f"exit_class:{cls}"] += 1
            if run_len:
                c[f"nonempty_exit_class:{cls}"] += 1
            if s == carry:
                c["cofactor_saturated_exits"] += 1
                if g >= 2 and not bank_up:
                    c["g_ge_2_saturated_nonincreasing"] += 1

            # bank-delta sign counts
            key = "bank_pos" if mp > m else "bank_zero" if mp == m else "bank_neg"
            c[key] += 1
            if run_len:
                c["nonempty_" + key] += 1
            # C2 cross-tab
            if mp == m:
                c["equal_bank_prelude_nonempty" if run_len else
                  "equal_bank_prelude_empty"] += 1
                c["equal_bank_m_is_1"] += int(m == 1)
            # depth-delta sign counts
            dkey = "depth_pos" if dp > d else "depth_zero" if dp == d else "depth_neg"
            c[dkey] += 1
            run_len = 0
        if run_len:
            c["right_censored_nonempty_stretches"] += 1
            stretch[run_len] += 1

    total_stretch_hops = sum(k * v for k, v in stretch.items())
    conservation = (
        c["anchor_hops"] == c["generalized_exits"] + total_stretch_hops
    )

    out = {
        "counts": dict(sorted(c.items())),
        "stretch_lengths": {str(k): stretch[k] for k in sorted(stretch)},
        "C1_conservation_anchor_hops_eq_exits_plus_regime_hops": conservation,
        "C1_regime_hop_total": total_stretch_hops,
        "C2_equal_bank_split": {
            "empty_prelude": c["equal_bank_prelude_empty"],
            "nonempty_prelude": c["equal_bank_prelude_nonempty"],
            "of_which_m_equals_1": c["equal_bank_m_is_1"],
        },
        "C3_pd_anchors_violating_Q_le_5d": sum(
            1 for f in failures if f[0] == "Q_gt_5d"
        ),
        "failures": failures[:20],
        "failure_count": len(failures),
    }
    print(json.dumps(out, indent=2, sort_keys=True))
    if args.json:
        with open(args.json, "w") as fh:
            json.dump(out, fh, indent=2, sort_keys=True)
    print("CONTROL RESULT", "GREEN" if not failures and conservation else "RED")
    return 0 if not failures and conservation else 1


if __name__ == "__main__":
    sys.exit(main())
