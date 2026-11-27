---
name: theory/models_computation/burst_compression/L12729_symbolic_zero_image_descent
title: "Symbolically zero original Q admits an integral degree descent"
desc: "Below a quadratic cutoff, the symbolic zero-image operator factors integrally and lowers shifted degree without increasing height."
tags: []
sources: []
id: L12729
statement: |
  Let n>=2, a=8n+2, and R be a nonzero integral row in L_t for a binary word, with 0<=t<6n^2+9n+2. Put G_R(Y)=sum_(k=0)^(2n) 3^(2n-k)2^kY^(ak)R_k(Y). If G_R is identically zero, there is an integral polynomial row W supported on 0,...,2n-1 with R=(3S-2Y^a)W and Lambda_i(W)=0 for i=0,...,n. The nonzero row X=Y^n W satisfies the original n equations, every lower window, deg X_k<=s_k+t-(7n+2), and H(X)<=H(R). R has both complete originals zero. Nonzero point evaluation is preserved by this descent when present. The algebra extends to odd b>=3 with 3 replaced by b and H(R)>=(b-2)H(W); it asserts no uniformly priced descent for rows whose symbolic G is nonzero.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T22:12:46Z
updated: 2026-10-29T22:20:31Z
---

# Symbolically zero original Q admits an integral degree descent

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12729_symbolic_zero_image_descent/_proof|_proof]]: Below a quadratic cutoff, the symbolic zero-image operator factors integrally and lowers shifted degree without increasing height.

***

**Statement.** Let n>=2, a=8n+2, and R be a nonzero integral row in L_t for a binary word, with 0<=t<6n^2+9n+2. Put G_R(Y)=sum_(k=0)^(2n) 3^(2n-k)2^kY^(ak)R_k(Y). If G_R is identically zero, there is an integral polynomial row W supported on 0,...,2n-1 with R=(3S-2Y^a)W and Lambda_i(W)=0 for i=0,...,n. The nonzero row X=Y^n W satisfies the original n equations, every lower window, deg X_k<=s_k+t-(7n+2), and H(X)<=H(R). R has both complete originals zero. Nonzero point evaluation is preserved by this descent when present. The algebra extends to odd b>=3 with 3 replaced by b and H(R)>=(b-2)H(W); it asserts no uniformly priced descent for rows whose symbolic G is nonzero.

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the fixed-word literal profile conventions]]. The [argument](_proof.md) retains the precise scope.

**Current verification record.** Author-recorded, tier 0. No independent review or formal verification is recorded. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/tail_sections/evidence/_index|The retained executable evidence]] checks the stated finite identities, integral sections and controls; it does not prove a uniform supplier.

## Roadmap

The proposition is closed at its stated scope. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/tail_sections/_index|The whole proof sketch]] keeps the useful lift-cost and ordinary-source gaps open.
