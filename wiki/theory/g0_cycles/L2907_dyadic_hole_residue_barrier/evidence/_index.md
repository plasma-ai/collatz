---
name: theory/g0_cycles/L2907_dyadic_hole_residue_barrier/evidence
desc: "Exact dyadic conjugacy, hole and lift identities, same-residue return formulas and accepted signed/multiplier cycles."
tags: []
sources: []
created: 2026-10-26T13:30:42Z
updated: 2026-10-26T13:30:42Z
---

# theory/g0_cycles/L2907_dyadic_hole_residue_barrier/evidence

[[theory/g0_cycles/L2907_dyadic_hole_residue_barrier/_index|..]]

[[theory/g0_cycles/L2907_dyadic_hole_residue_barrier/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g0_cycles/L2907_dyadic_hole_residue_barrier/evidence/main.py`.
The deterministic checker uses exact integers and writes no output files.

It checks conjugacy and the complete graph at H=0,...,12, replays both
directions of actual hole returns, and verifies the uniform construction
at H=10,...,20 for every 1<=M<=min(1024,2^H/1024). The 2047 parameter
checks calibrate the displayed formula; the infinite result rests on its
elementary inequalities. Explicit prime-square moduli test the finite-feature
corollary. The actual cycles for 3x-1 and 5x+1 are retained as positive
controls. The finite graph check is not an all-height acyclicity claim.

The two return families used for the continuous-profile obstruction are
replayed at H=14,...,22, with exact rational interval endpoints and literal
integer divisions. The impossibility of a continuous profile is proved by
the limiting irrational rotation; it is not inferred from those finite tests.
