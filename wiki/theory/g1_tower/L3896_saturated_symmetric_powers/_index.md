---
name: theory/g1_tower/L3896_saturated_symmetric_powers
desc: "Symmetric powers of an odd-saturated affine lattice preserve odd saturation and cannot improve the exponential nonroot norm rate when the bank root is shortest."
tags: []
sources: []
id: L3896
statement: |
  Let Lambda be a full-rank sublattice of Z^2 of power-of-two index,
  viewed as integer affine polynomials, with an injective real linear
  lift into a two-dimensional Euclidean plane K. Fix an integer Y.
  Let gZ be its value ideal, rho the length of a primitive bank root,
  nu the minimum lift length among polynomials nonzero at Y, and
  h=g/||ell_Y||, with ell_Y the evaluation functional on K and its
  norm the dual Euclidean norm. For e>=1, let Sym^e Lambda be generated
  over Z by L1^(e-j)L2^j, 0<=j<=e, for any basis L1,L2 of Lambda,
  and use averaged symmetric tensors and the Hilbert tensor norm.
  Its coefficient-lattice index is [Z^2:Lambda]^(e(e+1)/2), and it
  remains closed under odd division whenever the quotient has integer
  polynomial coefficients. Its value ideal is exactly g^e Z.
  If mu_e is the minimum e-th root of tensor norm among elements
  nonzero at Y, then h<=mu_e<=nu. If the primitive bank root is a
  shortest lattice vector, then (sqrt(3)/2)*nu<=mu_e<=nu for every e.
  The constants are independent of e. These statements retain one
  fixed lattice, its complete induced polynomial lattice and its lift.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:19:35Z
updated: 2026-10-28T06:19:35Z
---

# theory/g1_tower/L3896_saturated_symmetric_powers

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3896_saturated_symmetric_powers/_proof|_proof]]: Triangular coefficient index, exact value ideal and unit-normal tensor estimate, with a shortest-root Gauss comparison.

[[theory/g1_tower/L3896_saturated_symmetric_powers/evidence/_index|evidence/]]: Exact symmetric Gram and companion quadratic checks on complete original-source contact lattices.

***

Author-recorded, tier 0. The [proof](_proof.md) establishes the exact
index, value ideal and norm comparison. It has no independent
whole-statement review or formal warrant.

The application is to one complete contact image with its unchanged
unique coefficient lift. Taking powers cannot create a new odd dividend
inside that image. When its bank root is shortest, increasing degree
cannot improve the exponential norm rate at the same precision.
No cofinal shortest-root premise is claimed for actual H1 sources, and
division by powers of two still loses precision.

[[theory/g1_tower/L3890_contact_content_split/_index|The contact geometry supplies the root, transverse spacing and shear in this application]];
it is application context, not an additional hypothesis of this abstract
theorem. The [exact evidence](evidence/_index.md) uses the complete metric
on actual finite source cuts in all three charts.

## Roadmap

The symmetric-power theorem is established at author standing. It does
not decide direct nonlinear certificates, polynomials outside this
induced lattice, or constructions at different contact orders.
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/pricing|The pricing comparison records the binary membership multiplier and full coefficient lift needed to compose an external positive quadratic]].
