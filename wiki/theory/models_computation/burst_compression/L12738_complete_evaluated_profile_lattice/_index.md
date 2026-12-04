---
name: theory/models_computation/burst_compression/L12738_complete_evaluated_profile_lattice
title: "Complete integral lifts for the evaluated profile lattice"
desc: "Complete integral lifts for the evaluated profile lattice."
tags: []
sources: []
id: L12738
statement: |
  Fix n>=2, b in {3,5}, h=b^2, q=8/h, z=128/b^5, an infinite binary word and t>=0. With the stated lower and upper profiles, the lattice of integral profile polynomials satisfying all n equations only at q specializes exactly to R_k(q)=8^o_k Z_k/h^(s_k+t), where Z lies in the saturated integer kernel of A_(i,k)=8^(o_k+Phi(i-k)-m_i) h^(g_i-s_k-Phi(i-k)), with m_i=min_k(o_k+Phi(i-k)) and g_i=max_k(s_k+Phi(i-k)). This kernel has rank n+1 and is independent of t. Every such Z has an explicit integral polynomial lift with H<=h^(-t) max_k|Z_k|/h^(s_k-o_k)+(h+7)max_k(s_k-o_k+t)/2. Its complete uniform originals are integral, have error valuation at least W0=V+3n(n-1)/2, and satisfy max|Omega_t(R)|<=5F(Z)b^E q^(n^2), where F(Z)=max_k|Z_k|/h^(s_k-o_k). For fixed Z the uniform originals are independent of t.
status: proved
tier: 0
lean: Collatz.L12738.claim
depends_on: [L9978]
created: 2026-10-30T01:34:00Z
updated: 2026-12-04T02:10:50Z
---

# Complete integral lifts for the evaluated profile lattice

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12738_complete_evaluated_profile_lattice/_proof|_proof]]: Exact argument, qualifications and finite evidence for the stated proposition.

***

Use the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/conventions|fixed-word profiles and complete original maps]].
The [argument](_proof.md) establishes the statement. The declaration named
in the `lean:` field, `Collatz.L12738.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide); no `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays
author-recorded (tier 0).
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/evidence/_index|exact executable evidence]] checks the retained
finite constructions and arithmetic; it does not prove an unbounded supplier
or ordinary-source coverage.

**Dependency roles.** [[theory/models_computation/burst_compression/L9978_general_original_rectangle_consumer/_index|L9978]] supplies the complete original maps and the full point-image rank argument.
The denominator and precision calculations of the argument follow
[[theory/models_computation/burst_compression/L9981_coefficient_profile_conditional_price/_index|L9981's calculations for polynomial profile rows at b=3]],
carried out here for evaluated rows and both multipliers; L9981 is not a premise.

## Roadmap

The proposition is closed at its stated scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/_index|whole source-exclusion sketch]] keeps fixed-pin escape,
source acquisition and the separate language exclusions open.

- [ ] The proof's sentence "L9978 supplies the full original-map rank two on
  the point kernel" serves no clause: this statement asserts no rank two.
  L9978 is stated only at q=8/9, and this statement also covers b=5. Whether
  `depends_on: [L9978]` records a consumed result or context is therefore
  undecided. Naming the clause that consumes L9978 at both multipliers, or
  moving the citation to prose and dropping the edge, would close this.
