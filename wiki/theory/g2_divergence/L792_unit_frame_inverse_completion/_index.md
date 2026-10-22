---
name: theory/g2_divergence/L792_unit_frame_inverse_completion
desc: |
  L792: inside a completed parity-zero window, q-bit determinants are
  either forced zero by depth or recoverable from a unit frame matrix
  within q-1 wall steps by a determinant of order at most q-1. Full
  boundary inverses and the needed digit blocks are explicit inputs.
tags: []
sources: []
id: L792
statement: |
  Let theta be an integer sequence and T_(m,n)=(theta_(n+j-i)) of
  order m+1, with T_(-1,n) the empty matrix and determinant 1.
  Suppose the parity wall has a g by g zero square at rows r..r+g-1,
  columns c..c+g-1, r>=0, and its entire immediate perimeter is odd.
  Fix q>=1. For an interior point (m,n)=(r+i,c+j), let
  d=min(i+1,g-i,j+1,g-j). If d>=q, det T_(m,n)=0 modulo 2^q.
  If d<q, choose a nearest perimeter point, at distance d in its
  row or column, and let B be its Toeplitz matrix. Given det B,
  the full inverse of B over Z/(2^q), and the target and bordering
  digit blocks modulo 2^q, det T_(m,n) is obtained using only
  ring operations and one determinant of order at most d.
  At a top frame use a d by d Schur complement; at a bottom frame
  use the trailing d by d principal block of B inverse; at a side
  frame use a rank-d column-replacement determinant, or a direct
  target determinant if its order is at most d. No even determinant
  is inverted and no precision above q bits is needed. This is
  uniform in r,g and the digit sequence. The full inverse input has
  unbounded size as the wall row grows; the theorem does not give
  a fixed-alphabet number-wall tile or a closed propagation rule for
  those inverses. It determines residues and capped valuations,
  not the exact-integer-zero flag.
status: proved
tier: 0
depends_on: [L791]
created: 2026-10-20T23:44:35Z
updated: 2026-10-20T23:44:35Z
---

# theory/g2_divergence/L792_unit_frame_inverse_completion

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L792_unit_frame_inverse_completion/_proof|_proof]]: Rank-depth divisibility, unit Schur complements, complementary inverse
minors and column replacement give the four finite-ring formulas.

[[theory/g2_divergence/L792_unit_frame_inverse_completion/evidence/_index|evidence/]]: Exact finite controls of all four unit-frame inverse formulas, with
independently checked inverses and determinants, including zero and
even nonzero interiors. No propagation law is inferred from the samples.

***

**Standing.** Author proof by Plasma AI, tier 0, using L791 at tier 0.
The [proof](_proof.md) gives all four boundary formulas over the finite
ring and their precise required data. No external field-frame theorem is
transposed. The [evidence](evidence/_index.md) checks all four branches,
including singular target matrices and even nonzero outputs.

This advances the
[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/frame_completion|frame-completion sketch]]:
for fixed q, large parity windows have no unknown q-bit interior farther
than q-1 cells from their boundary. Full unit-frame inverses suffice for
the remaining layers. These inverse arrays are additional data with growing
dimension, not bounded scalar labels. L793 supplies two-vector graph
propagation of these data. A finite ordinary-wall tiling and its rung
coordinates remain separate obligations.

The first-pair plus target S_(8,76)=15 lies on the bottom unit frame of
its 3 by 3 parity window. The theorem takes that frame as input; it does
not compute its determinant from the interior. The minus target
S_(8,76)=8 lies inside a 5 by 5 parity window and is computed by the
bottom-frame formula at distance one. This distinction prevents a circular
claim of complete propagation.

**Dependency role.**
[[theory/g2_divergence/L791_wall_window_rank_profile/_index|L791]]
supplies the nullity-depth formula and the resulting divisibility for the
specified completed parity window. The boundary formulas are proved here
over the finite ring.

**How to verify.** From the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L792_unit_frame_inverse_completion/evidence/main.py
```

## Roadmap

The conditional boundary-data theorem is complete at author standing.
L793 supplies a smaller two-vector carrier and unit-perimeter propagation
on a growing graph. [[theory/g2_divergence/L796_periodized_halo_wall_code/_index|L796]]
constructs the needed unit data from the empty state after periodizing a
target halo, and covers the terminal parity-zero case as well. A fixed
ordinary-wall tile system, uniform physical window cover and Collatz
inventory are not asserted.
