---
name: theory/g2_divergence/L802_integral_anchor_completion
desc: |
  L802: a small integral kernel span on columns generating the image
  completes to a full rational kernel span by rounding in the original
  coefficient space, without a lattice basis or a residue-cover bound.
tags: []
sources: []
id: L802
statement: |
  Let A be a full-row-rank integer r by n matrix, n>r, with
  invertible column minor B=A_I and free column set J. Choose
  J_0 contained in J of size m and a positive integer kappa such
  that kappa A_j belongs to L_0=A_(I union J_0) Z^(r+m) for
  every j in J\J_0. Suppose q_1,...,q_m are integer vectors
  supported on I union J_0 that span its rational kernel. Put
  H_i=||q_i||_infinity and
  rho=max(1,max_(j in J\J_0) ||B^(-1)A_j||_infinity), taking
  the second maximum to be zero when there are no such columns.
  Empty sums and maxima of the H_i are zero.
  Then n-r integer vectors span ker_Q A with height at most
  max(max_i H_i, kappa rho+(1/2)sum_i H_i).
  The added vector for each j has outside-anchor coordinates
  kappa e_j. The q_i need not generate the integral anchor kernel.
  In particular kappa=1 is allowed when L_0=A Z^n, equivalently
  the gcds of all maximal minors of A_(I union J_0) and A agree.
  More generally, if these gcds are g_0 and g, then any positive
  certified divisor gamma of g permits kappa=g_0/gamma. No cyclic
  quotient or unit-character column is required.
  If D is the largest absolute maximal minor of A, then
  rho<=D/|det B|. For n=2r+1 and r>=4, the hypotheses
  max_i H_i<=2^(4r) and kappa rho<=2^(4r) imply a full
  integral rational span of height at most 2^((9/2)r).
status: proved
tier: 0
depends_on: []
created: 2026-10-20T21:36:16Z
updated: 2026-10-20T21:36:16Z
---

# theory/g2_divergence/L802_integral_anchor_completion

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L802_integral_anchor_completion/_proof|_proof]]: Proof of L802 by an integral preimage and rational rounding along
the anchor kernel. The image hypothesis supplies integrality first.

***

The arithmetic input is generation of the integer column image, together
with a full rational span on the selected anchor columns. After that
input, rounding is performed on actual integral relations in the original
coefficient space. A large free-coordinate covering radius can coexist
with a small enough completed family.

The rounding step is the elementary quotient-lifting argument already
recorded in the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/restricted_minima/_index|restricted-minimum
investigation]]. Here the explicit column-image condition supplies
integral representatives of every outside-anchor coordinate direction,
and a pivot gives their rational sections the bound kappa rho. The
additional interface is this content-certified full set of quotient
directions; no new general rounding theorem or restricted-minimum
source bound is assumed.

**Standing.** Elementary author proof by Plasma AI, tier 0, in
[_proof.md](_proof.md). No bound on the last independent anchor direction
is inferred from a determinant, a product of heights, or real conditioning.
That direction is part of the explicit hypothesis.

The two exact applications and controls, including an anchor family that
is not an integral lattice basis, are in
[[theory/g2_divergence/L801_residue_cover_height_separation/_index|L801]].
The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/residue_cover|residue-cover
investigation]] explains why this completion follows the failed uniform
cover premise and states the remaining unbounded-level obligation.

The statement also permits m=0: the empty sum and maximum of the H_i
are zero. Then the hypothesis itself supplies integral pivot lifts.
Taking gamma=g in that case gives g_0=|det B| and recovers the
common-content circuit bound D/g. Adding anchors replaces that
clearing factor by g_0/g, at the explicit cost of their integral
relation heights.
If J_0=J no completion is needed, and the supplied family suffices.
The intended application has a small J_0; taking all free columns
does not advance the missing height bound.

## Roadmap

The conditional completion theorem is complete at author tier 0.
The linked residue-cover investigation seeks small image-generating
anchors and a full integral rational span on them at unbounded actual
qualifying levels.
