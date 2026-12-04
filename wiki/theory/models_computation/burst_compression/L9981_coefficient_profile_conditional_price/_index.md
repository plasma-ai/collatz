---
name: theory/models_computation/burst_compression/L9981_coefficient_profile_conditional_price
title: "A literal coefficient-profile body has a paid conditional price"
desc: "A literal coefficient-profile body has a positive conditional original-pair price, with existence and span still open."
tags: []
sources: []
id: L9981
statement: |
  For n>=2, M=8n, d=2n and integer Delta>=0, restrict each integral polynomial coordinate R_k to exponents ceil(n^2-k^2/4) through floor(n^2+nk-3k^2/4)+Delta, retaining every equation TR=0. If a nonzero actual row has degree D and largest coordinate coefficient-l1 norm H, its original pair at exponent E-2D+2Delta is integral, has height at most 5H 3^(E+2Delta)(8/9)^(n^2), and error valuation at least V+3n(n-1)/2. The surplus computed using this positive height upper bound is at least (118.5-66log2(3))n^2+(73.5-46log2(3))n+7-log2(5)-2Delta log2(3)-log2(H). Thus Delta<=delta n^2 and log H=o(n^2) are paid if delta<(118.5-66log2(3))/(2log2(3)). Existence of such rows with full point span or two independent original pairs is not asserted.
status: proved
tier: 0
lean: Collatz.L9981.claim
depends_on: [L9979, L9978, L4471]
created: 2026-10-29T05:10:00Z
updated: 2026-12-04T02:10:50Z
---

# A literal coefficient-profile body has a paid conditional price

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9981_coefficient_profile_conditional_price/_proof|_proof]]: Exact author argument, with its mathematical scope and controls.

***

The [argument](_proof.md) uses
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/conventions|the fixed word, exact coefficient body, and original-pair conventions]].
The statement is author-recorded at tier 0. No independent review or whole-pillar
conclusion is asserted. The declaration named in the `lean:` field,
`Collatz.L9981.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); it states
the integrality, height bound, two-adic precision and surplus bound of the
original pair of every nonzero row of the body at every binary word, and the
cofinal payment of the surplus bound, and proves them along the argument. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the tier stays as recorded (tier 0). [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/evidence/_index|The executable evidence]]
checks its finite instances and controls, not the infinite argument.

**Dependency roles.** [[theory/models_computation/burst_compression/L9979_native_content_original_pair_price/_index|L9979 supplies the exact original-pair repricing used for these literal profiles]]. The Lean proof also uses the definitions and the kernel, two-adic series and truncated-sum lemmas of L9978 and the word conventions of L4471.

## Roadmap

The stated proposition is closed at its recorded scope.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/_index|The source-exclusion sketch]] keeps the stronger uniform
integral-height and original-image obligations explicit.

- [ ] The proof page asserts the error valuation at least V+3n(n-1)/2 from
  "the same quadratic minimization" and does not show the calculation.
  L12738's proof writes that calculation out for evaluated rows. Writing it
  out here, for these polynomial profile rows, would close this.
