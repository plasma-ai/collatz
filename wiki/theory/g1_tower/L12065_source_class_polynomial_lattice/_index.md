---
name: theory/g1_tower/L12065_source_class_polynomial_lattice
desc: "The lattice of integer polynomials with a prescribed binary fixed divisor on one source class has an explicit triangular basis."
tags: []
sources: []
id: L12065
statement: |
  For integers n,V>=0, K>=1 and rho, let L consist of P in Z[M] of degree at most n such that 2^V divides P(rho+2^K t) for every integer t. Put B_0=1, B_j=product_(h=0..j-1)(M-rho-h2^K), and E_j=max(V-Kj-v2(j!),0). Then {2^E_j B_j:0<=j<=n} is a Z-basis of L, whose covolume in coefficient space is 2^(sum E_j). A word-derived polynomial module need only be a sublattice of L; its additional index is not free. [map: general integer-polynomial source classes; shortcut T application]
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T15:22:04Z
---

# theory/g1_tower/L12065_source_class_polynomial_lattice

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12065_source_class_polynomial_lattice/_proof|_proof]]: Author proof: The lattice of integer polynomials with a prescribed binary fixed divisor on one source class has an explicit triangular basis.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent verification or solution of L527 is asserted.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/source_lattices|The research argument]] explains the exact scope and remaining supplier. [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/evidence/_index|The portable evidence]] replays the finite controls; it does not replace the proof.

## Roadmap

The ambient lattice is explicit. The word-dependent index, paid primitive output and nonzero-direction estimates needed for a cofinal certificate remain separate.
