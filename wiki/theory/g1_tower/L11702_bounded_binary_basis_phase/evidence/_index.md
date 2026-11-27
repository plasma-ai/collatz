---
name: theory/g1_tower/L11702_bounded_binary_basis_phase/evidence
desc: |
  Exact finite planar phase certificates, deliberately skew short pairs,
  whole primitive source identities and native controls.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:02:34Z
---

# theory/g1_tower/L11702_bounded_binary_basis_phase/evidence

[[theory/g1_tower/L11702_bounded_binary_basis_phase/_index|..]]

[[theory/g1_tower/L11702_bounded_binary_basis_phase/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L11702_bounded_binary_basis_phase/evidence/main.py
```

The entry point checks
[[theory/g1_tower/L11702_bounded_binary_basis_phase/_index|L11702]] and
[[theory/g1_tower/L11703_short_pair_shape_obstruction/_index|L11703]]
at their retained finite fixtures. It uses the standard library and
`tools.Checker`; every obligation raises on failure, including under
Python optimization. Its native arithmetic helpers are the retained
`wiki/research/spine_potential/g1_tower_kill_l527/fixed_source_windows/evidence/util/exact.py`.
No private paths, downloads, cached success or lattice-reduction package
are needed. Expected runtime is under one minute.

`assets/phase_pairs.json` retains selected integer head-zero directions,
the head-one base, two-dimensional congruence bases, correction coordinates
and complete primitive pairs at r=1,2,4,8,16,24. The original source is
reconstructed once from 162 complete native rows and their terminal odd
bit. Its 17264-bit value stays unchanged throughout these six tests.
Every parity letter and endpoint depth is replayed.

The checker pays all coefficient congruences and denominators, checks the
size-reduced triangular coordinates, proves that each planar certificate
is the whole congruence lattice by its determinant, and checks its exact
Gauss inequalities. Dyadic comparison weights give shape loss at most one
bit, hence at most two bits for the actual weights. The specified affine
phase, both original residuals and the entire common content are checked.
The certified integer gain lower bounds are respectively
13,20,41,61,130,213 bits. They do not pay the fixed source's height.

`assets/skew_pairs.json` retains pairs at r=2,4,8,16 with equal ternary-unit
images, comparable norms and a common short neutral difference. The exact
vector (1,-1) proves the asserted large planar shape loss. This concerns
the diagonal correction price, not the actual norm after cancellations
or the best pair that could be selected.

`assets/homogeneous_guards.json` retains four separate head-zero vectors
at r=4,8,12,16 from weighted reduction of the full binary lattice.
Their ell-images are ternary units. All use one 5260-bit positive source
reconstructed from 82 complete rows. The full denominator is paid without
a forced ternary refund; the binary content refunds are 31,42,55,68 bits.
The full-price gain lower bounds are 28,83,154,235 bits, and the primitive
gain lower bounds are 28,83,156,238 bits. These finite witnesses test the
smaller useful-vector guard in the
[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/binary_coupling|coupled account]];
they do not prove its cofinal height estimate.

The negative-toll cycle through 17, the multiplier-five chart
2^d u=1 modulo 3, the source-zero form at seven and the complete seed21819
carry are also replayed. The existing short unguarded coefficients at
r=4,8,16 are read from their retained asset in the fixed-source evidence
folder. Moving the numerator cutoff first recovers their guards at
shifts 4,7,13; every preceding added coefficient vanishes. The first
guarded forms have negative fully paid certified margins, checked by exact integer
comparison on the same 162-row source. The infinite results have separate written
proofs. No finite table establishes cofinal selection or arbitrary H1
coverage, and no independent review is asserted.
