---
name: theory/models_computation/burst_compression/L12763_paid_weak_tail_affine_section
title: "Paid weak-tail affine endpoint section"
desc: "Paid weak-tail affine endpoint section."
tags: []
sources: []
id: "L12763"
statement: "In the complete native-three lattice let g_0>0 generate its endpoint image, let v_0=g_0 for v in Lambda, and let b_1,...,b_n be an integer basis of Lambda_0={Z in Lambda: Z_0=0}. Suppose s is in ker_R A with s_0=1 and eta=t(s)<beta. Put R=(1/2) sum_i t(b_i), m=floor(R/(g_0(beta-eta)))+1 and G=m g_0. Then Lambda contains Z with Z_0=G<=g_0+R/(beta-eta) and t(Z)<beta G. Every such row has Q(z) nonzero and A_orig-p B_orig nonzero for all real p>=129, with |A_orig-p B_orig|<2(p+Cstar)3^E q^(n^2)G."
status: "proved"
depends_on: ["L12738", "L12750"]
tier: 0
created: "2026-10-30T11:40:00Z"
updated: 2026-10-30T11:58:25Z
---

# Paid weak-tail affine endpoint section

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12763_paid_weak_tail_affine_section/_proof|_proof]]: Complete author-recorded argument at the stated scope.

***

## Statement

In the complete native-three lattice let g_0>0 generate its endpoint image, let v_0=g_0 for v in Lambda, and let b_1,...,b_n be an integer basis of Lambda_0={Z in Lambda: Z_0=0}. Suppose s is in ker_R A with s_0=1 and eta=t(s)<beta. Put R=(1/2) sum_i t(b_i), m=floor(R/(g_0(beta-eta)))+1 and G=m g_0. Then Lambda contains Z with Z_0=G<=g_0+R/(beta-eta) and t(Z)<beta G. Every such row has Q(z) nonzero and A_orig-p B_orig nonzero for all real p>=129, with |A_orig-p B_orig|<2(p+Cstar)3^E q^(n^2)G.

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/conventions|the complete conventions, including the one-word integrality restriction]].

## Standing

Proved at author-recorded tier 0. No independent review or formal verification is recorded. The proof is in [the argument](_proof.md).

**Dependency roles.** [[theory/models_computation/burst_compression/L12750_complete_projection_ideal/_index|L12750 identifies complete projection ideals with full column-index quotients]]; [[theory/models_computation/burst_compression/L12738_complete_evaluated_profile_lattice/_index|L12738 supplies the full profiles, integral lifts and complete original maps]].

## How to verify

Read the argument and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/evidence/_index|the exact finite evidence and its scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/evidence/main.py
```

The checker establishes its finite domains, not a uniform supplier or ordinary-source acquisition.

## Roadmap

Uniform bounds on the complete endpoint, relative radius and real section remain open. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/_index|The end-to-end sketch keeps the useful-original and source-coverage gaps separate]].
