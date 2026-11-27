---
name: theory/models_computation/burst_compression/L11437_paid_real_selector_counterexamples
title: Paid native vectors can fail real non-cancellation
desc: Two paid Thue-Morse vectors have genuine nearby poles; one passes the finite interval selector
  while failing real non-cancellation.
tags: []
sources: []
id: L11437
statement: For the fixed Thue-Morse binary word at n=12,M=216 on full columns 0..24, there are
  two nonzero integral native gap-kernel vectors r with H(r)<=R_12 and Q_r(z) nonzero, where q=8/9,z=128/243,Q_r(X)=sum
  r_k q^(kM)X^k and P_r=[Q_r F]_(<=M). Both satisfy |P_r(z)/Q_r(z)-F_real(z)|>1/16 and each rational
  approximant has a genuine real pole between 3z/4 and 5z/4. The first has P_r(z)/Q_r(z)>2^299;
  the second satisfies 1<P_r(z)/Q_r(z)<2. Thus a paid vector need not satisfy the real selector,
  and the finite interval selector is strictly weaker than it.
status: proved
tier: 0
depends_on: []
created: '2026-10-29T11:17:03Z'
updated: 2026-10-29T11:24:46Z
---

# Paid native vectors can fail real non-cancellation

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L11437_paid_real_selector_counterexamples/_proof|_proof]]: The complete argument, its exact finite inputs where needed, and its scope.

***

For the fixed Thue-Morse binary word at n=12,M=216 on full columns 0..24, there are two nonzero integral native gap-kernel vectors r with H(r)<=R_12 and Q_r(z) nonzero, where q=8/9,z=128/243,Q_r(X)=sum r_k q^(kM)X^k and P_r=[Q_r F]_(<=M). Both satisfy |P_r(z)/Q_r(z)-F_real(z)|>1/16 and each rational approximant has a genuine real pole between 3z/4 and 5z/4. The first has P_r(z)/Q_r(z)>2^299; the second satisfies 1<P_r(z)/Q_r(z)<2. Thus a paid vector need not satisfy the real selector, and the finite interval selector is strictly weaker than it.

**Current verification record.** Author-recorded, tier 0. The [[theory/models_computation/burst_compression/L11437_paid_real_selector_counterexamples/_proof|proof]] and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/scalar_gluing/evidence/_index|exact finite evidence]] retain the stated costs and scope. No independent or formal verification is claimed.

## Roadmap

The two native counterexamples are closed at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/scalar_gluing/real_selection|The conditional source consumer and the integral selection repair]] remain separate from cofinal existence.
