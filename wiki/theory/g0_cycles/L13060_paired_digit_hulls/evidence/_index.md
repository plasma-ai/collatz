---
name: theory/g0_cycles/L13060_paired_digit_hulls/evidence
desc: "Finite complete unit-coset orbits and ordinary height charges for the rational seed construction."
tags: []
sources: []
created: 2026-10-30T08:58:42Z
updated: 2026-10-30T09:09:43Z
---

# theory/g0_cycles/L13060_paired_digit_hulls/evidence

[[theory/g0_cycles/L13060_paired_digit_hulls/_index|..]]

[[theory/g0_cycles/L13060_paired_digit_hulls/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g0_cycles/L13060_paired_digit_hulls/evidence/main.py`.
Default and quick modes check every stated finite obligation in less
than a second, using exact integer and rational arithmetic.

The program enumerates complete unit cosets modulo $2^k$ through
$k=15$ and modulo $3^k$ through $k=9$, checks that deleting the
fixed low digits gives every remaining word, and replays seventeen
rational seeds with their ordinary finite-cylinder height costs.
The all-order group calculations and finite-graph obstruction are in
the proof. Generated output is not a certificate of those arguments.
