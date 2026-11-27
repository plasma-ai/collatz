---
name: theory/models_computation/burst_compression/L4667_balanced_pair_cyclotomic_clearing
title: "Cyclotomic clearing preserves the specified odd class"
desc: "Cyclotomic clearing preserves the specified odd class."
tags: []
sources: []
id: L4667
statement: "In the balanced-pair system of L4666, let n=2t>=6 be divisible by six, D=Y^K d_t, U=DB^(-1), S=DG-JUC, and let nonzero g in Z[Y]^F satisfy Sg=0. Then Y^K divides UCg. The original-kernel vector R_C=(-UCg/Y^K,d_t g) is integral, has degree L_C=max(deg(UCg)-K,deg(g)+2t(t-1)), and preserves g_(c+n)(0) modulo two. Every coordinate is divisible by 1-Y; after that division its degree is L_C-1 and its terminal free coefficient height is at most 2^t H(g). In particular its full specialization has height at most 576*72^(L_C-1)*2^t H(g)."
status: proved
tier: 0
depends_on: ["L4666", "L4498"]
created: 2026-10-29T00:30:00Z
updated: 2026-10-29T00:34:22Z
---

# Cyclotomic clearing preserves the specified odd class

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4667_balanced_pair_cyclotomic_clearing/_proof|_proof]]: Integral terminal reconstruction, a removable factor, and the full height charge.

***

**Statement.** In the balanced-pair system of L4666, let n=2t>=6 be divisible by six, D=Y^K d_t, U=DB^(-1), S=DG-JUC, and let nonzero g in Z[Y]^F satisfy Sg=0. Then Y^K divides UCg. The original-kernel vector R_C=(-UCg/Y^K,d_t g) is integral, has degree L_C=max(deg(UCg)-K,deg(g)+2t(t-1)), and preserves g_(c+n)(0) modulo two. Every coordinate is divisible by 1-Y; after that division its degree is L_C-1 and its terminal free coefficient height is at most 2^t H(g). In particular its full specialization has height at most 576*72^(L_C-1)*2^t H(g).

**Current verification record.** Author-recorded, tier 0. The [[theory/models_computation/burst_compression/L4667_balanced_pair_cyclotomic_clearing/_proof|proof]] includes the degree and denominator charges. No independent review or formal verification is claimed.

**Dependency roles.** [[theory/models_computation/burst_compression/L4666_balanced_pair_gaussian_residual/_index|L4666 supplies the exact balanced-pair blocks and Gaussian denominator]]; [[theory/models_computation/burst_compression/L4498_uniform_integral_graph/_index|L4498 supplies the integral terminal graph and complete specialization bound]].

**Significance.** The monomial congruence costs no additional condition once the residual equation is solved. The automatic-full-divisibility assertion is [[theory/models_computation/burst_compression/L4668_automatic_balanced_pair_divisibility/_index|refuted in L4668 by a genuine pole at one]]. The degree is the maximum of both reconstructed blocks.

**How to verify.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/odd_lifts/evidence/_index|The exact evidence checks the degree counterexample, the single-factor cancellation and the control calculations]].

## Roadmap

The clearing theorem is complete. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/odd_lifts/_index|The open construction must still supply a residual vector with an odd constant and a paid reconstructed degree and height]].
