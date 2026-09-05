#!/usr/bin/env python3
"""CONVERGE 34.3 — screening every five-class shape for the b(P) >= 6 push.

A machine with b(P) = 5 has a bisimulation quotient with exactly one state per
observation: INC 0, INC 1, DECJZ 0, DECJZ 1, HALT.  There are exactly
5*5*25*25 = 15,625 such quotient shapes.  If, for a given shape, the monotone
pumping procedure terminates on EVERY configuration, that shape's halting is
decidable, hence the shape is not weakly universal (NEW_RESULT.md, Step 2's
pull-back).  This screens all 15,625 shapes over a seed grid and reports, for
each, whether every run was decided and how many steps the worst run needed.

State indices: 0 = INC 0, 1 = INC 1, 2 = DECJZ 0, 3 = DECJZ 1, 4 = HALT.

Usage:  python3 five_class_screen.py <out_dir> [seed_max] [cap]
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

OUT = Path(sys.argv[1]).resolve()
OUT.mkdir(parents=True, exist_ok=True)
SEED_MAX = int(sys.argv[2]) if len(sys.argv) > 2 else 4
CAP = int(sys.argv[3]) if len(sys.argv) > 3 else 400

HALT = 4


def run(t_inc0, t_inc1, s0nz, s0z, s1nz, s1z, s, x, y, cap):
    """Return (verdict, steps).  verdict in {'halt', 'never', 'undecided'}."""
    z0 = z1 = 0
    # history per state: list of (x, y, z0, z1)
    h0: list = []
    h1: list = []
    h2: list = []
    h3: list = []
    hist = (h0, h1, h2, h3, [])
    for step in range(cap):
        if s == HALT:
            return "halt", step
        bucket = hist[s]
        for (xj, yj, a, b) in bucket:
            if (xj == x or (x > xj and z0 == a)) and (yj == y or (y > yj and z1 == b)):
                return "never", step
        bucket.append((x, y, z0, z1))
        if s == 0:
            x += 1
            s = t_inc0
        elif s == 1:
            y += 1
            s = t_inc1
        elif s == 2:
            if x > 0:
                x -= 1
                s = s0nz
            else:
                z0 += 1
                s = s0z
        else:
            if y > 0:
                y -= 1
                s = s1nz
            else:
                z1 += 1
                s = s1z
    return "undecided", cap


shapes = 0
undecided_shapes = []
worst_steps = 0
worst_witness = None
halt_only = 0
never_only = 0
mixed = 0
steps_hist: dict[int, int] = {}

for t_inc0, t_inc1, s0nz, s0z, s1nz, s1z in itertools.product(range(5), repeat=6):
    shapes += 1
    saw_halt = saw_never = False
    bad = None
    shape_worst = 0
    for s in range(5):
        for x in range(SEED_MAX + 1):
            for y in range(SEED_MAX + 1):
                v, n = run(t_inc0, t_inc1, s0nz, s0z, s1nz, s1z, s, x, y, CAP)
                if n > shape_worst:
                    shape_worst = n
                if v == "halt":
                    saw_halt = True
                elif v == "never":
                    saw_never = True
                else:
                    bad = (s, x, y)
    if bad is not None:
        undecided_shapes.append(
            {"shape": [t_inc0, t_inc1, s0nz, s0z, s1nz, s1z], "seed": bad}
        )
    if shape_worst > worst_steps:
        worst_steps = shape_worst
        worst_witness = [t_inc0, t_inc1, s0nz, s0z, s1nz, s1z]
    steps_hist[shape_worst] = steps_hist.get(shape_worst, 0) + 1
    if saw_halt and saw_never:
        mixed += 1
    elif saw_halt:
        halt_only += 1
    elif saw_never:
        never_only += 1

seeds_per_shape = 5 * (SEED_MAX + 1) ** 2
print(f"five-class quotient shapes enumerated: {shapes}  (expected 5*5*25*25 = {5*5*25*25})")
print(f"seed grid per shape: 5 states x {SEED_MAX+1}^2 counters = {seeds_per_shape}")
print(f"total runs: {shapes * seeds_per_shape}   step cap: {CAP}")
print(f"shapes with an UNDECIDED run: {len(undecided_shapes)}")
if undecided_shapes:
    print(f"  first: {undecided_shapes[0]}")
print(f"worst-case steps to a decision over all runs: {worst_steps}"
      f"   at shape {worst_witness}")
print(f"shapes whose grid was all-halt: {halt_only}"
      f"   all-never: {never_only}   mixed: {mixed}")
print("worst-steps distribution (steps: #shapes), top 10 by steps:")
for k in sorted(steps_hist, reverse=True)[:10]:
    print(f"  {k}: {steps_hist[k]}")

json.dump(
    {
        "shapes": shapes,
        "seed_max": SEED_MAX,
        "cap": CAP,
        "seeds_per_shape": seeds_per_shape,
        "undecided_shapes": len(undecided_shapes),
        "undecided_detail": undecided_shapes[:20],
        "worst_steps": worst_steps,
        "worst_witness": worst_witness,
        "all_halt_shapes": halt_only,
        "all_never_shapes": never_only,
        "mixed_shapes": mixed,
        "worst_steps_histogram": {str(k): v for k, v in sorted(steps_hist.items())},
    },
    (OUT / "five_class_screen.json").open("w"),
    indent=1,
    sort_keys=True,
)
print(f"\nwrote {OUT / 'five_class_screen.json'}")
