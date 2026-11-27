---
name: theory/g0_cycles/L2291_nonsparse_circuit_certificate
desc: "Four rational states have a strict integer-kernel certificate although every pair and canonical triangle passes."
tags: []
sources: []
id: L2291
statement: "For x=(731,397,223,131)/5, with literal dyadic lowbits l=(1,2,4,8) and u=l*x in [128,256), every odd-coordinate pair and every canonical lowbit triangle has nonzero two-prime norm at least one. The primitive vector (-6,13,-9,2) annihilates both the constant and lowbit columns and gives normalized value 4/5, of norm 1/5. These four states are not a closed 3x+1 orbit. Thus small norm for an integer combination in this kernel does not, without cyclic dynamics, imply a small canonical triangle."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T21:35:00Z
updated: 2026-10-26T22:19:00Z
---

# theory/g0_cycles/L2291_nonsparse_circuit_certificate

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2291_nonsparse_circuit_certificate/_proof|_proof]]: Four rational states have a strict integer-kernel certificate although every pair and canonical triangle passes.

[[theory/g0_cycles/L2291_nonsparse_circuit_certificate/evidence/_index|evidence/]]: Four rational states have a strict integer-kernel certificate although every pair and canonical triangle passes.

***

This is a finite author-recorded counterexample to dynamics-free sparse
compression. The arithmetic is explicit in [_proof.md](_proof.md).
The absence of cyclic closure is part of the statement and the replay.
It therefore says nothing about closed orbits; the
[[theory/g0_cycles/L2289_global_lowbit_selector/_index|orbit selector]]
is refuted separately by closed sparse rational cycles.

[[research/g0_cycles/dyadic_hole_lifting/lowbit_circuits|The integer-kernel calculation]]
shows that primitive anchor circuits generate all such coefficient
vectors when lowbits one and two occur. This example explains why that
generation theorem does not supply the desired single circuit.

## How to verify

Check the small exact table in the proof, or run from the repository root
`uv run --no-sync python -O wiki/theory/g0_cycles/L2291_nonsparse_circuit_certificate/evidence/main.py`.
It uses exact fractions, reads no external inputs and writes no files.
No independent verification is claimed.

## Roadmap

The nonclosed counterexample is complete. Compression that uses every
literal row of one closed orbit remains outside its scope.
