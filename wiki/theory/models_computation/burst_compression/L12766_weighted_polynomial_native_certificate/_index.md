---
name: theory/models_computation/burst_compression/L12766_weighted_polynomial_native_certificate
title: "Weighted polynomial native-unit certificate price"
desc: "Weighted polynomial native-unit certificate price."
tags: []
sources: []
id: "L12766"
statement: "For n>=2, b in {3,5} and one binary word, let integer polynomials V_k satisfy sum_k B_(a,k)(T)V_k(T)=0 for every a<n, and suppose b does not divide U(0), where U=sum_k B_(n,k)V_k. Put D=max_(V_k!=0)(degree V_k-w_k) and M_V=max_k sum_j abs([T^j]V_k). Then Z_k=8^(D+w_k)V_k(b^2/8) is a nonzero complete integral row with delta_b=0 and F_b(Z)<=M_V (b^2)^D. Its complete original escapes every b-integral pin."
status: "proved"
depends_on: ["L12738", "L12758"]
tier: 0
created: "2026-10-30T11:40:00Z"
updated: 2026-10-30T11:58:25Z
---

# Weighted polynomial native-unit certificate price

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12766_weighted_polynomial_native_certificate/_proof|_proof]]: Complete author-recorded argument at the stated scope.

***

## Statement

For n>=2, b in {3,5} and one binary word, let integer polynomials V_k satisfy sum_k B_(a,k)(T)V_k(T)=0 for every a<n, and suppose b does not divide U(0), where U=sum_k B_(n,k)V_k. Put D=max_(V_k!=0)(degree V_k-w_k) and M_V=max_k sum_j abs([T^j]V_k). Then Z_k=8^(D+w_k)V_k(b^2/8) is a nonzero complete integral row with delta_b=0 and F_b(Z)<=M_V (b^2)^D. Its complete original escapes every b-integral pin.

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/conventions|the complete conventions, including the one-word integrality restriction]].

## Standing

Proved at author-recorded tier 0. No independent review or formal verification is recorded. The proof is in [the argument](_proof.md).

**Dependency roles.** [[theory/models_computation/burst_compression/L12738_complete_evaluated_profile_lattice/_index|L12738 supplies the full profiles, integral lifts and complete original maps]]; [[theory/models_computation/burst_compression/L12758_native_adic_original_escape/_index|L12758 supplies native-adic escape from limited row-zero cancellation]].

## How to verify

Read the argument and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/evidence/_index|the exact finite evidence and its scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/evidence/main.py
```

The checker establishes its finite domains, not a uniform supplier or ordinary-source acquisition.

## Roadmap

Uniform weighted degree and coefficient height must be proved together. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/_index|The end-to-end sketch keeps the useful-original and source-coverage gaps separate]].
