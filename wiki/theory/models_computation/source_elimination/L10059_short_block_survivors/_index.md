---
name: theory/models_computation/source_elimination/L10059_short_block_survivors
desc: "GE_9_8: the open ordinary-positive block-survivor exclusion, with an exact stopped-ceiling correspondence."
tags: []
sources: []
id: L10059
statement: "GE_9_8: no ordinary positive integer has an infinite shortcut parity word in {110,101}^omega. Here 1 denotes (3x+1)/2 and 0 denotes x/2. Equivalently every positive integer u eventually leaves residues {0,7} modulo 8 under u -> ceil(9u/8). The assertion includes aperiodic positive integer survivors and is open here."
status: open
depends_on: []
created: 2026-10-28T20:13:47Z
updated: 2026-10-28T22:13:47Z
---

# theory/models_computation/source_elimination/L10059_short_block_survivors

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10059_short_block_survivors/_equivalence|_equivalence]]: GE_9_8: the open ordinary-positive block-survivor exclusion, with an exact stopped-ceiling correspondence.

***

The [coordinate proof](_equivalence.md) derives both native block maps and
both directions of the stopped-map correspondence. The exclusion itself
is open. Finite strings, negative rational periodic centers and 2-adic
streams do not settle it.

This is exactly DM(9,8,{0,7}) in the stopped approximate-multiplication
notation of
[[../library/dubickas_mossinghoff_2009_lower_bounds_z_numbers/_index|Dubickas–Mossinghoff's published problem definition]].
The general conjecture there implies this particular case; no converse is
proved. Collatz implies this case because the two positive block maps
strictly expand. No implication back to Collatz is proved.

The [[theory/models_computation/source_elimination/L10061_uniform_signed_band/_index|uniform signed-band theorem]],
combined with the coordinate equivalence here, identifies this target
exactly with D_(9/8): nonexistence of eta>0 satisfying
||eta*(9/8)^n||<1/9 for every n>=0. The
[[research/models_computation/native_quotient/_arithmetic_survivors|full implication account]]
distinguishes this equivalence from the other two class-specific targets.

Run `uv run --no-sync python -O wiki/research/models_computation/native_quotient/evidence/main.py --part survivors`.
It composes the maps, checks every input residue for each block, and checks
the continued-coordinate domain in both directions. Those tests are finite.

## Roadmap

The whole ordinary-positive survivor exclusion remains an explicit open
subtarget of the
[[research/models_computation/native_quotient/_index|original-priced coverage sketch]].
