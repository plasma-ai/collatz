---
name: theory/g0_cycles/L2726_full_u_all_weighted_pair_obstruction/evidence
desc: "Complete exact weighted-pair checks, logarithm-tail reductions and all-root positive and mixed repairs for a retained full-U word."
tags: []
sources: []
created: 2026-10-28T19:00:00Z
updated: 2026-10-28T19:16:40Z
---

# theory/g0_cycles/L2726_full_u_all_weighted_pair_obstruction/evidence

[[theory/g0_cycles/L2726_full_u_all_weighted_pair_obstruction/_index|..]]

[[theory/g0_cycles/L2726_full_u_all_weighted_pair_obstruction/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g0_cycles/L2726_full_u_all_weighted_pair_obstruction/evidence/main.py`
from the repository root. Full coverage is the default; there is no quick
mode. Expected use is a few minutes and less than 2 GiB, with no writes.

`assets/word.json` is the complete positive exponent word found by signed
quotient-tour rearrangement. Its provenance is a discovery construction,
not a warrant: the driver recomputes all closed source coordinates and
checks both conductors. No search history or saved successful result is read.

`util/intervals.py` implements exact rational logarithm enclosures and
prime-power digit lifting. `util/weights.py` exhausts the finite ranges
left by the two published bounds specialized in the proof. The elementary
interval and lifting implementation follows that used in L1057, with all
input-dependent checks rerun here; L1057's refuted universal statement is
not a premise. The general logarithm theorems are external published inputs,
and their proofs are not checked by this program.

The driver also uses the source and affine-form helpers retained at
`wiki/research/g0_cycles/full_u_weighted_selection/evidence/util/`.
It checks the two explicit repairs over every surviving minimum-root
interval, and native sign/multiplier controls. Passing is author evidence,
not independent review or a theorem supplying cuts on arbitrary words.
