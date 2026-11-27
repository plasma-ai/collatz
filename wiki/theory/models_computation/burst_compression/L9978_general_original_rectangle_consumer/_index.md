---
name: theory/models_computation/burst_compression/L9978_general_original_rectangle_consumer
title: "The original integer consumer for a general rectangle"
desc: "The complete prefix, native denominator, tail precision and pair rank extend to a general original rectangle."
tags: []
sources: []
id: L9978
statement: |
  Fix any infinite binary word, q=8/9, z=128/243, and F(X)=sum_{j>=0}q^(binom(j,2)+C_j)X^j. Let n>=1 and M>=d>=n+2. The n equations [X^(M+i)]QF=0, with Q(X)=sum_{k=0}^d r_k q^(Mk)X^k, have rational kernel dimension d+1-n and independent restrictions P(z),Q(z), where P=[QF]_{<=M}. For integral r in this kernel, A=3^E P(z), B=3^E Q(z) are integers, max(|A|,|B|)<=5||r||_infinity 3^E and v2(BF_2(z)-A)>=V, where E=M^2+d^2+6M-d and V=(3M^2+6Mn+17M+14n+14)/2. Thus a cofinal full point-spanning family with actual integer-pair surplus tending to infinity excludes a fixed rational value of F_2(z).
status: proved
tier: 0
lean: Collatz.L9978.claim
depends_on: [L4471]
created: 2026-10-29T05:10:00Z
updated: 2026-11-23T16:45:28Z
---

# The original integer consumer for a general rectangle

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9978_general_original_rectangle_consumer/_proof|_proof]]: Exact author argument, with its mathematical scope and controls.

***

The [argument](_proof.md) uses
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/conventions|the fixed word, exact coefficient body, and original-pair conventions]].
The statement is author-recorded at tier 0. No independent review or whole-pillar
conclusion is asserted. The declaration named in the `lean:` field,
`Collatz.L9978.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); it states
the kernel dimension, the independent restrictions, the integrality, height and
two-adic precision of the original pair, and the exclusion of a rational value
of F_2(z), and proves them along the argument. No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained, so
the tier stays as recorded (tier 0). [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/evidence/_index|The executable evidence]]
checks its finite instances and controls, not the infinite argument.

**Dependency roles.** [[theory/models_computation/burst_compression/L4471_rectangular_evaluation_rank/_index|L4471 supplies the coefficient-slope zero-block lemma, extended here to the stated rectangle]]. The Lean proof uses L4471's zero-block lemma and its definitions of the word, q, z and F.

## Roadmap

The stated proposition is closed at its recorded scope.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/_index|The source-exclusion sketch]] keeps the stronger uniform
integral-height and original-image obligations explicit.
