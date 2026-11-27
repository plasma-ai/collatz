---
name: theory/models_computation/burst_compression/L9979_native_content_original_pair_price
title: "Exact native content and coordinate-sensitive original-pair pricing"
desc: "Exact common native content and coordinate valuations sharpen the original integer-pair price without altering a row."
tags: []
sources: []
id: L9979
statement: |
  For a nonzero integral row r in the kernel of the general rectangle of L9978, put e_j=j(j-1)+2C_j+5j, E_r=max_{r_k!=0}((2M+5)k+e_(M-k)-v3(r_k)), and W_r=min_{r_k!=0}(v2(r_k)+3Mk+3 binom(M+n+1-k,2)+3C_(M+n+1-k)+7(M+n+1)). Then 3^E_r(P_r(z),Q_r(z)) is an integer pair with error valuation at least W_r. If r=9^D R(8/9), H is the largest coordinate coefficient-l1 norm and m=min_{R_k!=0}(ord R_k+Mk), its height is at most 5H 3^(E_r+2D)(8/9)^m. This is exact native-content division of the full original integers, with the polynomial row and every module equation unchanged.
status: proved
tier: 0
lean: Collatz.L9979.claim
depends_on: [L9978, L4471]
created: 2026-10-29T05:10:00Z
updated: 2026-11-23T20:33:20Z
---

# Exact native content and coordinate-sensitive original-pair pricing

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9979_native_content_original_pair_price/_proof|_proof]]: Exact author argument, with its mathematical scope and controls.

***

The [argument](_proof.md) uses
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/conventions|the fixed word, exact coefficient body, and original-pair conventions]].
The statement is author-recorded at tier 0. No independent review or whole-pillar
conclusion is asserted. The declaration named in the `lean:` field,
`Collatz.L9979.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); it states
the integrality of the native-content pair, its identity with the full original
integers up to the power of three, its two-adic precision and its height bound,
and proves them along the argument. No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the tier
stays as recorded (tier 0). [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/evidence/_index|The executable evidence]]
checks its finite instances and controls, not the infinite argument.

**Dependency roles.** [[theory/models_computation/burst_compression/L9978_general_original_rectangle_consumer/_index|L9978 supplies the original rectangle, rational prefixes and exact tail cancellation]]. The Lean proof uses L9978's definitions of the rectangle and the original pair and its truncated-sum and two-adic series lemmas.

## Roadmap

The stated proposition is closed at its recorded scope.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/_index|The source-exclusion sketch]] keeps the stronger uniform
integral-height and original-image obligations explicit.
