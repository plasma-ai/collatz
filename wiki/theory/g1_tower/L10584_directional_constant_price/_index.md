---
name: theory/g1_tower/L10584_directional_constant_price
desc: "Directional dual span measures the price of any nonzero integral constant up to a quasipolynomial rank factor."
tags: []
sources: []
id: L10584
statement: "For any rank-r Euclidean lattice L and nonzero integer homomorphism phi, let lambda_phi be the least norm of a vector with nonzero phi, and nu_phi the least radius whose dual-lattice vectors span the Riesz vector of phi. Then 1<=lambda_phi*nu_phi<=exp(O(log^2(2r))), with an absolute constant; for any basis B the upper bound can be replaced by max_i ||b_i|| ||b_i*||. If phi(L)=kZ and x minimizes real norm subject to phi(x)=1, every nonzero layer jk has minimum norm between |j|k||x|| and sqrt(j^2k^2||x||^2+mu(L intersect ker phi)^2), and det L=k||x||det(L intersect ker phi). No minimum-constant-class bound by the last successive minimum is asserted."
status: proved
tier: 0
depends_on: []
created: '2026-10-29T00:00:00Z'
updated: 2026-12-05T07:06:05Z
---

# theory/g1_tower/L10584_directional_constant_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10584_directional_constant_price/_proof|_proof]]: Directional dual span measures the price of any nonzero integral constant up to a quasipolynomial rank factor.

***

**Standing.** Author-recorded auxiliary result, tier 0. No independent review, fixed-tape exclusion, or strict-keystone classification is asserted.

[[theory/g1_tower/L10584_directional_constant_price/_proof|The proof]] gives the precise argument, controls and limits.

## How to verify

Read the proof and its named premises. The argument is mathematical; its small counterexamples can be checked directly. The published basis theorem is [[../library/seysen_1993_simultaneous_lattice_reduction/theorem_7|Seysen's Theorem 7]], cited at its statement, which was read in print (claims checked); its proof is not verified here.

## Roadmap

The stated auxiliary result is complete at author standing. [[research/spine_potential/g1_tower_kill_l527/proportional_gap/integral_selection|The integral-selection sketch]] retains the cofinal nonzero-constant height requirement.
