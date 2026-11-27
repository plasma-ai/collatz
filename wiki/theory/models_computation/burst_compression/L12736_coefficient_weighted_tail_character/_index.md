---
name: theory/models_computation/burst_compression/L12736_coefficient_weighted_tail_character
title: "A coefficient-divisibility character certifies an exact first tail"
desc: "A coefficient-divisibility character certifies an exact first tail."
tags: []
sources: []
id: L12736
statement: |
  Fix the binary-ramp profile, an integer B, and R in L_t. For each allowed coefficient c_(k,e), put m_(k,e)=3(e+Phi(n+1-k)) and d_(k,e)=2^max(0,B-m_(k,e)). If every d_(k,e) divides c_(k,e) and the sum of c_(k,e)/d_(k,e) over m_(k,e)<=B is odd, then v2(sum_k R_k(8/9)(8/9)^Phi(n+1-k))=B. The complete original tail is nonzero with valuation K+(24n+7)(n+1)+B, where K=3(binomial(8n,2)+C_(8n))+56n. The character's full finite-index lattice and integral odd cosets are obtained by sequential unimodular HNF congruence steps.
status: proved
tier: 0
depends_on: [L12727]
created: 2026-10-30T01:34:00Z
updated: 2026-10-30T02:06:04Z
---

# A coefficient-divisibility character certifies an exact first tail

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12736_coefficient_weighted_tail_character/_proof|_proof]]: Exact argument, qualifications and finite evidence for the stated proposition.

***

Use the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/conventions|fixed-word profiles and complete original maps]].
The [argument](_proof.md) establishes the statement at author-recorded tier 0.
No independent review or formal verification is recorded.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/evidence/_index|exact executable evidence]] checks the retained
finite constructions and arithmetic; it does not prove an unbounded supplier
or ordinary-source coverage.

**Dependency roles.** [[theory/models_computation/burst_compression/L12727_one_row_original_tail_consumer/_index|L12727]] supplies the row-relative tail gap and the conditional nonzero-integer consumer.

## Roadmap

The proposition is closed at its stated scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/_index|whole source-exclusion sketch]] keeps fixed-pin escape,
source acquisition and the separate language exclusions open.
