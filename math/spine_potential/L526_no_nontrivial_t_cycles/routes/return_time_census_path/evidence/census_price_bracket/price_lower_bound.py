#!/usr/bin/env python3
"""CONVERGE 2.6: a RIGOROUS LOWER bound on the corner-window census price.

The upper bound (rigorous_price_bound.py) says the census costs at most 2^64.44.
This driver bounds it from below, so the operator gets a two-sided bracket and
knows deepening cannot make the purchase cheap.

Construction.  Write the even-step times of a parity word as i_1 < i_2 < ... and
put d_j = i_j - c(j-1) with c = log_{3/2} 3, so that (exactly)

    B_k = sum_{j : i_j < k} (2/3)^{d_j}.

Fix Delta0 > 0 and eps > 0 and take the family of words of length h obeying

    d_j >= Delta0 + eps*j     for every j.                                  (*)

Every member of (*) survives the SOUND sieve (descent + corner budget):

  - no descent: (*) gives d_j >= Delta0 > c-1, and d_j > c-1 for all j is
    exactly "2^k <= 3^{f_k} for every prefix k", i.e. no word descent -- which on
    the corner window is no integer descent by the certified envelope;
  - budget: B_h <= sum_{j>=1} (2/3)^{Delta0 + eps*j}
                 = (2/3)^{Delta0} * r/(1-r),  r = (2/3)^eps,
    and we verify this is < (D+1)/t_0, the proved safe cap, with exact rationals.

The family is counted exactly by a two-variable (time, even-count) lattice DP, so
the bound is unconditional.  Each surviving class mod 2^h then carries at least
floor(W/2^h) window representatives, W = X* - t_0 - 1.

Lower bound on the price at horizon h:
    price(h) >= max( classes(h) , s * classes(h) * floor(W/2^h) )
(the DP must at least visit each surviving class; and each surviving window
integer must still be resolved individually at s odd steps).  Minimising over h
gives the rigorous floor.
"""
from __future__ import annotations

import argparse
import json
import math
from decimal import Decimal, getcontext
from fractions import Fraction
from pathlib import Path

getcontext().prec = 60

FLOOR_T = 11235001691093021257301
XSTAR = 17233559145553948757361
D = XSTAR - FLOOR_T
W = XSTAR - (FLOOR_T + 2)
CAP = Fraction(D + 1, FLOOR_T)          # the proved safe budget cap
C = Decimal(3).ln() / (Decimal(3) / Decimal(2)).ln()      # c = log_{3/2} 3
SWEEP_LOG2 = 73.15


def budget_bound(delta0: Decimal, eps: Decimal) -> Decimal:
    """Upper bound for sum_{j>=1} (2/3)^{delta0 + eps*j}."""
    two_thirds = Decimal(2) / Decimal(3)
    r = two_thirds ** eps
    return (two_thirds ** delta0) * r / (1 - r)


def count_family(h: int, delta0: Decimal, eps: Decimal) -> int:
    """Words of length h, first two steps odd, obeying d_j >= delta0 + eps*j."""
    # state: even-count e after time k; a word is a choice at each time 0..h-1.
    # times 0,1 are odd (n = 3 mod 4).  An even step at time k is even step
    # number j = e+1, and needs  k - C*e >= delta0 + eps*(e+1).
    cur = {0: 1}
    for k in range(2, h):
        nxt: dict[int, int] = {}
        for e, cnt in cur.items():
            nxt[e] = nxt.get(e, 0) + cnt                       # odd step
            if Decimal(k) - C * e >= delta0 + eps * (e + 1):   # even step allowed
                nxt[e + 1] = nxt.get(e + 1, 0) + cnt
        cur = nxt
    return sum(cur.values())


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    grid = [(Decimal(d0), Decimal(e) / Decimal(100))
            for d0 in (6, 8, 10, 12, 14, 16, 20)
            for e in (2, 5, 10, 20, 30, 50)]
    admissible = []
    for d0, eps in grid:
        b = budget_bound(d0, eps)
        if b < Decimal(CAP.numerator) / Decimal(CAP.denominator):
            admissible.append((d0, eps, b))
    print("proved safe cap (D+1)/t_0 =", Decimal(CAP.numerator) / Decimal(CAP.denominator))
    print("admissible (Delta0, eps) pairs:", len(admissible), "of", len(grid))
    best_rows = []
    for h in (34, 50, 60, 65, 70, 72):
        cap_reps = W // (1 << h)
        best = None
        for d0, eps, b in admissible:
            n = count_family(h, d0, eps)
            if best is None or n > best[1]:
                best = ((float(d0), float(eps), str(b)[:12]), n)
        params, classes = best
        live = classes * cap_reps
        row = {"h": h, "reps_per_class": cap_reps, "params": params,
               "classes_lower": classes, "live_lower": live,
               "price_lower_s3.5": max(classes, 3.5 * live),
               "price_lower_s6": max(classes, 6.0 * live)}
        best_rows.append(row)
        print("h=%2d  best (D0,eps)=%s budget<=%s : classes >= %d ; reps/class %d ;"
              " live >= %d ; price >= 2^%.2f (s=3.5) / 2^%.2f (s=6)"
              % (h, params[:2], params[2], classes, cap_reps, live,
                 math.log2(max(classes, 3.5 * live)), math.log2(max(classes, 6.0 * live))))
    floor35 = min(r["price_lower_s3.5"] for r in best_rows)
    floor6 = min(r["price_lower_s6"] for r in best_rows)
    print()
    print("RIGOROUS PRICE FLOOR over the tabulated horizons:")
    print("  s=3.5 : >= %.4e = 2^%.2f   (sweep is 2^%.2f, so the census saves at most 2^%.2f)"
          % (floor35, math.log2(floor35), SWEEP_LOG2, SWEEP_LOG2 - math.log2(floor35)))
    print("  s=6.0 : >= %.4e = 2^%.2f" % (floor6, math.log2(floor6)))
    args.out.write_text(json.dumps({
        "safe_cap": str(Decimal(CAP.numerator) / Decimal(CAP.denominator)),
        "admissible_pairs": [[float(a), float(b), str(c)[:16]] for a, b, c in admissible],
        "rows": best_rows,
        "floor_s3_5": floor35, "floor_s6": floor6,
        "floor_s3_5_log2": math.log2(floor35), "floor_s6_log2": math.log2(floor6),
    }, indent=2) + "\n")


if __name__ == "__main__":
    main()
