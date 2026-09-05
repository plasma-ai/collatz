#!/usr/bin/env python3
"""L644 corridor hunt: targeted search for the corridor falsifier.

The corridor (K) and the family rigidity give the falsification target: a legal unit head whose first
l=1 mismatch has offset d <= 2, equivalently epoch/bitlen(head) below the
(3^(t+3)+5)/16 family's asymptote 1/log2(3) = 0.63093.

Exhaustive head scans reach 2^28 and find nothing; the family is the extremal
object, so a falsifier -- if it exists -- most plausibly lives 3-adically NEAR
a family member: the steering gap a_i depends on h mod 3^(i+2), so heads
h = head_t + s*3^r share the family's word for roughly r epochs and deviate
exactly where the family's event sits.  This driver sweeps that neighbourhood
at heads far beyond any exhaustive domain (hundreds of bits), reporting the
minimum offset and the minimum epoch/bitlen ratio attained.

Reports, never asserts a floor: a hunt that finds nothing is evidence, not a
theorem.
"""

from __future__ import annotations

import argparse
import json
import math

from independent_l1 import first_event


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--t-min", type=int, default=8)
    p.add_argument("--t-max", type=int, default=60)
    p.add_argument("--s-max", type=int, default=12)
    p.add_argument("--r-window", type=int, default=6)
    p.add_argument("--output", default="output/corridor_hunt.json")
    args = p.parse_args()

    best_off = (10**9, None)
    best_ratio = (10.0, None)
    tested = 0
    hist: dict[int, int] = {}
    for t in range(args.t_min, args.t_max + 1, 4):
        head_t = (3 ** (t + 3) + 5) // 16
        # the family's event sits at epoch t+2; perturb around that 3-adic depth
        for r in range(max(1, t + 2 - args.r_window), t + 3 + args.r_window):
            for s in range(-args.s_max, args.s_max + 1):
                if s == 0:
                    continue
                h = head_t + s * 3 ** r
                if h < 2 or h % 3 == 0:
                    continue
                row = first_event(h, 1, 1)
                tested += 1
                if row is None or row.get("degenerate"):
                    continue
                off, b, j = row["offset"], row["b"] if "b" in row else h.bit_length(), row["epoch"]
                hist[off] = hist.get(off, 0) + 1
                if off < best_off[0]:
                    best_off = (off, {"t": t, "r": r, "s": s, "head": h,
                                      "bits": b, "epoch": j, "offset": off,
                                      "margin": row["margin"],
                                      "in_l1_window": row["in_l1_window"]})
                if j / b < best_ratio[0]:
                    best_ratio = (j / b, {"t": t, "r": r, "s": s, "head": h,
                                          "bits": b, "epoch": j,
                                          "offset": off,
                                          "margin": row["margin"]})
    print(f"CORRIDOR HUNT: {tested} 3-adically pinned heads near the family "
          f"(t={args.t_min}..{args.t_max} step 4, |s|<={args.s_max}, "
          f"r within {args.r_window} of t+2)")
    print(f"  minimum offset found: {best_off[0]}  {best_off[1]}")
    print(f"  minimum epoch/bitlen: {best_ratio[0]:.6f}  {best_ratio[1]}")
    print(f"  1/log2(3) = {1/math.log2(3):.6f}  (falsifier needs ratio below "
          f"this, i.e. offset <= 2)")
    print(f"  offset histogram (first 14 keys): "
          f"{dict(sorted(hist.items())[:14])}")
    print(f"  IN-WINDOW l=1 FALSIFIER FOUND: "
          f"{best_off[0] <= 2}")
    with open(args.output, "w") as fh:
        json.dump({"tested": tested, "min_offset": best_off,
                   "min_ratio": best_ratio, "offset_hist": hist}, fh, indent=1)
    print("  output=", args.output, sep="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
