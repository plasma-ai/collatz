---
name: theory/models_computation/burst_compression/L12727_one_row_original_tail_consumer
title: "A row-relative first-tail certificate consumes one original row"
desc: "One fully priced row suffices when its first omitted coefficient has less than 21n+10 bits of cancellation."
tags: []
sources: []
id: L12727
statement: |
  Fix one infinite binary word, n>=2, M=8n, d=2n, q=8/9, z=128/243 and Phi(h)=binom(h,2)+C_(M+h)-C_M. Let r be a nonzero integral row killing m_i(r)=sum_k r_k q^Phi(i-k) for i=1,...,n, and put b(r)=min_(r_k!=0)(v2(r_k)+3Phi(n+1-k)). If v2(m_(n+1)(r))-b(r)<21n+10, the first term of Q_r(z)F_2(z)-P_r(z) has strictly smaller valuation than every subsequent term, so the complete original tail is nonzero with that exact valuation. Consequently, if cofinally in n an integral profile row R in L_t has this certificate after r=9^D R(q) and Credit(n,t)-log2 H(R) tends to infinity, then F_2(z) is not rational. This conditional supplier conclusion excludes an eligible fixed ordinary increasing-ramp source with rational pin; it supplies no arbitrary-H2 or language coverage.
status: proved
tier: 0
lean: Collatz.L12727.claim
depends_on: [L9981, L9979, L9978, L4471]
created: 2026-10-29T22:12:46Z
updated: 2026-11-25T01:24:40Z
---

# A row-relative first-tail certificate consumes one original row

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12727_one_row_original_tail_consumer/_proof|_proof]]: One fully priced row suffices when its first omitted coefficient has less than 21n+10 bits of cancellation.

***

**Statement.** Fix one infinite binary word, n>=2, M=8n, d=2n, q=8/9, z=128/243 and Phi(h)=binom(h,2)+C_(M+h)-C_M. Let r be a nonzero integral row killing m_i(r)=sum_k r_k q^Phi(i-k) for i=1,...,n, and put b(r)=min_(r_k!=0)(v2(r_k)+3Phi(n+1-k)). If v2(m_(n+1)(r))-b(r)<21n+10, the first term of Q_r(z)F_2(z)-P_r(z) has strictly smaller valuation than every subsequent term, so the complete original tail is nonzero with that exact valuation. Consequently, if cofinally in n an integral profile row R in L_t has this certificate after r=9^D R(q) and Credit(n,t)-log2 H(R) tends to infinity, then F_2(z) is not rational. This conditional supplier conclusion excludes an eligible fixed ordinary increasing-ramp source with rational pin; it supplies no arbitrary-H2 or language coverage.

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the fixed-word literal profile conventions]]. The [argument](_proof.md) retains the precise scope.

**Current verification record.** Author-recorded, tier 0. The declaration named in the `lean:` field, `Collatz.L12727.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide); it states the first-tail certificate of a killing row, with the vanished terms, the strict dominance of the first term, the convergent complete tail and its exact valuation, and the exclusion of every rational value of F_2(z) by cofinally certified profile rows with unbounded credit, and proves them along the argument. No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, so the tier stays as recorded (tier 0). [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/tail_sections/evidence/_index|The retained executable evidence]] checks the stated finite identities, integral sections and controls; it does not prove a uniform supplier.

**Dependency roles.** [[theory/models_computation/burst_compression/L9981_coefficient_profile_conditional_price/_index|L9981]] supplies the complete integral profile price and its lower bound for the strict surplus. The Lean proof also uses the original-pair definitions and series lemmas of L9978, the height definitions of L9979 and the word conventions of L4471.

## Roadmap

The proposition is closed at its stated scope. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/tail_sections/_index|The whole proof sketch]] keeps the useful lift-cost and ordinary-source gaps open.
