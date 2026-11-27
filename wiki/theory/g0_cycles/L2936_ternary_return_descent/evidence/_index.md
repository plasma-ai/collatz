---
name: theory/g0_cycles/L2936_ternary_return_descent/evidence
desc: "Exact affine identities, negative-unit exits, ordinary windows, rational stress words and native controls."
tags: []
sources: []
created: 2026-10-27T23:35:00Z
updated: 2026-10-27T23:37:28Z
---

# theory/g0_cycles/L2936_ternary_return_descent/evidence

[[theory/g0_cycles/L2936_ternary_return_descent/_index|..]]

[[theory/g0_cycles/L2936_ternary_return_descent/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python -O wiki/theory/g0_cycles/L2936_ternary_return_descent/evidence/main.py

All exact inputs are embedded in main.py. Default and --quick run the same
checks. Required data are not read from output files or a previous run.

The entry point checks all five integer rows by both numerator recurrence
and direct affine composition, ordinary open realizations, sixteen Q-dwell
instances, five complete inserted windows, the two repaired negative-unit
paths, four entries into the obstructing negative-unit cycles, a primitive
rational source of counts (94,149), and every cyclic cut of the three
declared 58-letter stress words. The native sign and multiplier controls
are recomputed as literal integer cycles. No finite test certifies
universal coverage, and ordinary open paths are not closed countercycles.

The proof supplies the all-length identities, the four all-clock exit
obstructions, full-conductor integrality and primitive-rank comparison.
These are author checks; no independent verification is claimed.
