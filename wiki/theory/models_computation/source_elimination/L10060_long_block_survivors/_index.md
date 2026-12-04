---
name: theory/models_computation/source_elimination/L10060_long_block_survivors
desc: "GE_2187_2048: the open ordinary-positive block-survivor exclusion, with an exact stopped-ceiling correspondence."
tags: []
sources: []
id: L10060
statement: "GE_2187_2048: no ordinary positive integer has an infinite shortcut parity word in {11110111000,11110110100}^omega. Here 1 denotes (3x+1)/2 and 0 denotes x/2. Equivalently every positive integer u eventually leaves residues {0,221} modulo 2048 under u -> ceil(2187u/2048). The assertion includes aperiodic positive integer survivors and is open here."
status: open
depends_on: []
created: 2026-10-28T20:13:47Z
updated: 2026-10-28T20:21:08Z
---

# theory/models_computation/source_elimination/L10060_long_block_survivors

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10060_long_block_survivors/_equivalence|_equivalence]]: GE_2187_2048: the open ordinary-positive block-survivor exclusion, with an exact stopped-ceiling correspondence.

***

The [coordinate proof](_equivalence.md) derives both native block maps and
both directions of the stopped-map correspondence. The exclusion itself
is open. Finite strings, negative rational periodic centers and 2-adic
streams do not settle it.

This is exactly DM(2187,2048,{0,221}) in the stopped approximate-multiplication
notation of
[[../library/dubickas_mossinghoff_2009_lower_bounds_z_numbers/_index|Dubickas–Mossinghoff's published problem definition]].
The general conjecture there implies this particular case; no converse is
proved. Collatz implies this case because the two positive block maps
strictly expand. No implication back to Collatz is proved.

Run `uv run --no-sync python -O wiki/research/models_computation/native_quotient/evidence/main.py --part survivors`.
It composes the maps, checks every input residue for each block, and checks
the continued-coordinate domain in both directions. Those tests are finite.

## Roadmap

The whole ordinary-positive survivor exclusion remains an explicit open
subtarget of the
[[research/models_computation/native_quotient/_index|original-priced coverage sketch]].
