---
name: theory/g1_tower/L3473_binary_burst_nonvanishing_coset/evidence
desc: Exact source, parity-pivot and nonvanishing checks, with full coefficient costs for four nonperiodic contact orders.
tags: []
sources: []
created: 2026-10-27T22:25:00Z
updated: 2026-10-27T22:40:12Z
---

# theory/g1_tower/L3473_binary_burst_nonvanishing_coset/evidence

[[theory/g1_tower/L3473_binary_burst_nonvanishing_coset/_index|..]]

[[theory/g1_tower/L3473_binary_burst_nonvanishing_coset/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root with `uv run --no-sync python`.
It uses exact rational and integer arithmetic and the repository's
installed FLINT interface; no external data is read. Expected runtime
is about 20 seconds.

The entry point checks complete filtered source coefficients through
degree 1600 on four binary sequences, the normalized parity pattern
at orders 1 through 16 on sixteen explicit words, and saturated
contact kernels at orders 1, 2, 4 and 8 for popcount parity. It selects
rows in the odd final-coordinate class, checks their contact and
remainder valuations, and reports the complete coefficient norm,
common content and primitive evaluated height separately.

It also exhausts the 8, 64 and 512 tail words at orders 1, 2 and 3.
Coordinate denominator bounds include every earlier prefix with
each possible count of ones. This checks a finite uniform cost
bound, not an asymptotic extrapolation. The accompanying two-section
identities and distinct argument classes are checked through
sixteen residue classes.

The positive finite cost margins are evidence for the open uniform
cost problem. They do not prove an all-order short-coset estimate.
The infinite nonvanishing statement is established by the written
proof. This is author evidence, not independent verification.
