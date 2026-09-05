#!/usr/bin/env python3
"""CONVERGE 2.6: an unconditional price bound for the corner-window census.

No growth fit.  Two exact ingredients from one (k, f) word DP:

  ballot(h) = # parity words of length h that start with two odd steps
              (n = 3 mod 4) and satisfy 2^k <= 3^{f_k} at every prefix k <= h.
              On the corner window this IS the no-descent condition, by the
              exhaustive threshold envelope max rho/(2^k - 3^f) = 3256367903/2428309
              which sits ~2^72 below the window floor.
  cum(h)    = states entered by the descent-only DP down to depth h.

Since budget-survivors are a subset of descent-survivors, these bound the
budget sieve too:

  surviving classes at depth h        <= ballot(h)
  class nodes visited to depth h      <= cum(h)
  live window integers after depth h  <= ballot(h) * W / 2^h

so  price(h) <= cum(h) + s * ballot(h) * W / 2^h  for a per-survivor sweep cost s.
s = 3.5 is the door bar's per-exclusion budget; s = 6 is the honest conditional
cost (the sweep lead measures survival decay lambda = 0.832 per odd step, so a
start already past h shortcut steps needs 1/(1-0.832) = 5.95 more).

Sanity anchor: ballot(25) must equal 573,162, the miniport's measured
descent-only survivor count -- reproduced here by a completely different
computation (two-variable word DP, no orbits, no big-integer iteration).
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

FLOOR_T = 11235001691093021257301
XSTAR = 17233559145553948757361
W = XSTAR - (FLOOR_T + 2)          # corner window width
SWEEP_LOG2 = 73.15                 # measured whole-window sweep, window_minimum_sweep


def ballot_dp(H: int) -> tuple[dict[int, int], dict[int, int]]:
    """Exact descent-free word counts and cumulative DP node counts."""
    cur = {(2, 2): 1}                       # (k, f) -> words; start = two odd steps
    surv: dict[int, int] = {}
    cum: dict[int, int] = {}
    entered = 1
    for k in range(2, H + 1):
        surv[k] = sum(cur.values())
        cum[k] = entered
        nxt: dict[tuple[int, int], int] = {}
        for (kk, f), c in cur.items():
            for nf in (f, f + 1):           # even step keeps f; odd step raises it
                entered += c
                if (1 << (kk + 1)) <= 3 ** nf:
                    nxt[(kk + 1, nf)] = nxt.get((kk + 1, nf), 0) + c
        cur = nxt
    return surv, cum


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-h", type=int, default=110)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    surv, cum = ballot_dp(args.max_h)
    assert surv[25] == 573162, surv[25]
    print("anchor: ballot(25) =", surv[25], "== miniport descent-only survivors 573162  OK")
    rate = 2 ** ((math.log2(surv[120]) - math.log2(surv[25])) / 95) if 120 in surv else None
    if rate:
        print("exact ballot growth over h=25..120: %.5f per bit (2^%.5f)" % (rate, math.log2(rate)))
    rows = []
    best = {}
    for h in range(25, args.max_h - 1):
        live = surv[h] * W / (1 << h)
        row = {"h": h, "ballot": surv[h], "nodes_bound": cum[h], "live_bound": live}
        for s in (3.5, 6.0):
            tot = cum[h] + s * live
            row[f"total_s{s}"] = tot
            if s not in best or tot < best[s][1]:
                best[s] = (h, tot)
        rows.append(row)
    for s, (h, tot) in sorted(best.items()):
        print("s=%.1f : optimum h=%d, TOTAL <= %.4e = 2^%.2f ; saving vs sweep 2^%.2f"
              % (s, h, tot, math.log2(tot), SWEEP_LOG2 - math.log2(tot)))
    args.out.write_text(json.dumps({
        "anchor_ballot_25": surv[25],
        "ballot_growth_per_bit_25_to_120": rate,
        "window_width": W,
        "optima": {str(s): {"h": h, "total": t, "log2": math.log2(t),
                            "saving_log2_vs_sweep": SWEEP_LOG2 - math.log2(t)}
                   for s, (h, t) in best.items()},
        "rows": rows,
    }, indent=2) + "\n")


if __name__ == "__main__":
    main()
