---
name: theory/models_computation/L5832_binary_dense_packet_captures/evidence
desc: "Exact affine and guard checks, positive-integer path replays, compatible binary cylinders, and native controls for the two capture progressions."
tags: []
sources: []
created: 2026-10-27T15:57:28Z
updated: 2026-10-27T16:00:53Z
---

# theory/models_computation/L5832_binary_dense_packet_captures/evidence

[[theory/models_computation/L5832_binary_dense_packet_captures/_index|..]]

[[theory/models_computation/L5832_binary_dense_packet_captures/evidence/main.py|main.py]]: ...

***

Run main.py from the repository root using the command on the claim card.
All inputs are embedded and all arithmetic is exact. The entry point
checks the two head paths and affine identities, modular bases and
periods, actual certificates at two exponents in each progression,
CRT intersections in both parities through 12 exponent bits, six
prescribed post-packet cylinders, and the four native control basins.
Runtime is seconds. Failed guards raise even under python -O.

The proof supplies the infinite progression and cylinder arguments.
These computations do not establish coverage outside those statements.
