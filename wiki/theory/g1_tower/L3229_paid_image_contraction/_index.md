---
name: theory/g1_tower/L3229_paid_image_contraction
desc: "Exact primitive coefficient charges and a sufficient cofinal contraction criterion at one original source."
tags: []
sources: []
id: L3229
statement: |
  Let a two-dimensional rational coefficient kernel K have an invertible
  rational evaluation E:K->Q^2, and let W be a rational weighted l1 norm
  satisfying W(b)>=||E(b)||_1. Put h(z)=W(E^(-1)z).
  For primitive integral z, clearing all denominators of E^(-1)z by L
  gives integral coefficients with image Lz, full image gcd L and
  primitive coefficient charge W(L E^(-1)z)/L=h(z).
  Fix rho in Z_2. For each n let Z_n be an integer basis matrix of
  {(A,B):A rho+B=0 mod 2^H_n}, with first-coordinate parity (odd,even),
  and let h_n be any such norm, or any norm dominating original l1 height.
  If g_n(w)=h_n(Z_n w)/2^H_n tends to zero for both w=(1,0) and w=(1,1),
  then rho is not an integer. A sufficient condition is a cofinal chain
  of whole-norm dilation bounds whose product tends to zero. For norms
  given as sums of absolute linear forms, each dilation maximum is
  attained on a kernel ray of an input-norm row.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:20:00Z
updated: 2026-10-27T23:27:00Z
---

# theory/g1_tower/L3229_paid_image_contraction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3229_paid_image_contraction/_proof|_proof]]: Full rational clearing, primitive source pairs and exact polyhedral norm comparison.

***

**Standing.** Author-recorded, tier 0. This is a sufficient criterion.
It does not assert its cofinal hypothesis for any tested tape or for H1.
The [proof](_proof.md) uses one fixed original integer at the closing step.

**How to verify.** Read the argument and run the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/evidence/_index|full-lift, finite-minimum and whole-norm comparison checks]].
The tests establish ten specified dilation bounds, not an infinite product.

## Roadmap

The conditional implication and exact lifting formula are closed at author
standing. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/_index|live height problem is to prove its cofinal hypothesis from actual source and contact identities]].
No equivalence with a separate carry norm is claimed.
