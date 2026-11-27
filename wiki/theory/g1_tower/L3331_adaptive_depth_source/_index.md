---
name: theory/g1_tower/L3331_adaptive_depth_source
desc: Bounded stage-depth choices avoid every common cross root and give an unconditional one-flip H1 source calibration.
tags: []
sources: []
id: L3331
statement: |
  For k>=3 put T=4^k-1, r=2k, b=r+21, n=(T+1)/2+b,
  kappa=2b+2 and j=kappa-20. Use the centrally flipped trace polynomial
  G_k of L10758 and fix j independent integer contact pairs of grade<=n
  whose Q coefficient vectors have lengths at most the jth successive
  minimum of the complete kernel. Fix each choice independently of depth.
  Let X^T F_k be their complete polynomial cross gcd up to a rational unit.
  Set delta_1=delta_2=0 and, for k>=3, let delta_k be the least integer
  in {0,...,20} for which F_k(2^(2(k+8+delta_k)+9)/3^(2(k+8+delta_k)+2))
  is nonzero. This choice always exists. Start the parity word with
  B(8,3),B(8,3),B(8,2), where B(d,g)=O^d E O E^g. At stage k>=1
  use depth d_k=k+8+delta_k and the T sign-selected gap pairs (2,3)
  or (3,2) of L10760. Its full compatible bank theta in Z_2 is irrational
  for multiplier 3 and either offset sign. The word has recurrent
  present-dominated times with depths tending to infinity, and its complete
  absolute real-source mass is at most 1. The original-bank primitive forms
  have a nonroot witness at every sufficiently large stage, with guaranteed
  valuation minus logarithmic coefficient height at least
  gamma kT+O(T), uniformly over all depth choices, where
  gamma=(8-5log2(3))/3-1/42>1/840. This is a formal-word calibration;
  it asserts no supplier for arbitrary H1 and no conclusion for multiplier 5.
status: proved
tier: 0
depends_on: [L10758, L10759, L10760]
created: 2026-10-29T01:20:07Z
updated: 2026-10-29T01:20:07Z
---

# theory/g1_tower/L3331_adaptive_depth_source

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3331_adaptive_depth_source/_proof|_proof]]: A finite root-avoidance choice preserves the complete-prefix margin, H1, and bounded real-source mass.

[[theory/g1_tower/L3331_adaptive_depth_source/evidence/_index|evidence/]]: Exact full-prefix checks retain depth-drop precision, complete specialized content, finite top borders, and the reduced completion defect.

***

**Standing.** Author-recorded, tier 0. The [argument](_proof.md) proves
irrationality of the specified complete sources. It does not prove L527.
The choices define a family of words; each fixed choice of the short
spaces gives one fixed word and one fixed bank.

**Dependency roles.**
[[theory/g1_tower/L10758_one_flip_contact_border/_index|L10758 supplies complete contact rank and the minimal-grade bound]].
[[theory/g1_tower/L10759_bounded_contact_defect/_index|L10759 bounds the common residual degree by twenty]].
[[theory/g1_tower/L10760_one_flip_paid_space/_index|L10760 supplies the full-prefix form and the successive-minimum estimate]],
whose uniform depth dependence is proved here.

**How to verify.** Read the argument and run the finite
[author checks](evidence/_index.md). No finite stage is used as a
substitute for the all-order degree or margin arguments.

## Roadmap

The adaptive calibration is closed at author standing. The
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/fixed_clock|fixed-clock continuation retains the separate arbitrary-H1 size and root obligations]].
