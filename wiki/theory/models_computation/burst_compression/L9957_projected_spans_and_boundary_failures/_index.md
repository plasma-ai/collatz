---
name: theory/models_computation/burst_compression/L9957_projected_spans_and_boundary_failures
title: "Paid projected spans and intrinsic boundary failures"
desc: "Ten exact coefficient lattices supply paid original spans, while actual-word counterexamples disprove several automatic degree, image and boundary inferences."
tags: []
sources: []
id: L9957
statement: |
  In the binary matrices and charts of L9955 and L9956, the six original-chart and four separated-chart coefficient lattices specified in the proof have the stated full integer coefficient ranks, full evaluated rank n+1, actual projected image indices and certified original-prefix surplus bounds. In particular the n=8 center original chart at free degree 9 has image index greater than 2^503 in S6 but is already paid, and degree 10 has index one. The four separated families have indices 2^9,2^138,2^171,2^15 and remain paid at free cutoff n^2 with actual top rank n+1 modulo three. The even-chart entire degree-1 body at n=2,word01011 and degree-3 body at n=3,word10010110 have evaluated ranks 2 and 3, disproving the transferred cutoff n(n-1)/2. For n=3,word00010001,D=2 and n=4,word00000001110,D=5, the full integral top image has rational rank n+1 but mod-three rank n; at D+1 both have rank n+1 modulo three. Thus monic chart extremes do not imply automatic integral leading lifts at the rational cutoff. The origin chart at n=3,word00001001 has e_max=14, b=32,c_J=4, and at n=6,word00000000110000110 has tropical degree35, actual degree31, leading coefficient -3,c_J=9. These are finite statements, not cofinal supplier theorems.
status: proved
tier: 0
depends_on: ["L9955", "L9956"]
created: 2026-10-28T20:00:00Z
updated: 2026-10-28T20:12:04Z
---

# Paid projected spans and intrinsic boundary failures

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9957_projected_spans_and_boundary_failures/_proof|_proof]]: The exact argument, its arithmetic costs and its stated scope.

***

The [certificate proof](_proof.md) states every retained word, cutoff and price.

**Dependency roles.** [[theory/models_computation/burst_compression/L9955_cramer_primary_projection_and_edge/_index|L9955 fixes the original primary projection and its price]];
[[theory/models_computation/burst_compression/L9956_separated_chart_paid_transfer/_index|L9956 fixes the separated chart and full-lift height bound]].

**Evidence.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/projected_charts/evidence/_index|Exact witnesses, complete-lattice checks and integer price comparisons]].

## Roadmap

These finite obstructions and repairs are complete at author scope.
[[theory/models_computation/burst_compression/L9958_cofinal_separated_integral_supplier/_index|The uniform or same-word cofinal family selection remains open]].


**Current standing.** Author-recorded, tier 0. No independent review or uniform conclusion is inferred from the finite checks.
