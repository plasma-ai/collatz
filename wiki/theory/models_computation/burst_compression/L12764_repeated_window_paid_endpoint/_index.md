---
name: theory/models_computation/burst_compression/L12764_repeated_window_paid_endpoint
title: "Repeated-window paid endpoint supplier"
desc: "Repeated-window paid endpoint supplier."
tags: []
sources: []
id: "L12764"
statement: "Use the complete native-three conventions. Suppose n distinct deletion columns k in {1,...,2n} share the window (epsilon_(8n+1-k),...,epsilon_(9n-1-k)). Set m=n(n-1)/2 and D_L=product_(j=1)^L(9^j-8^j). Then g_0 divides 3^(2n)D_(2n). There is an explicit complete integral row at Z_0=G=8^(m+n)9^(m+3n)D_(2n) with t(Z)/G<=B z q^(6n) and F_3(Z)<=B G q^(-n^2), where B=72 product_(r=1)^24(1+q^r)/(1-q^r)^2. For n>=47 it escapes every p>=129. Its endpoint and full coefficient leading log2 costs are at most 1.5+2.5 log2 9 and -1.5+3.5 log2 9, respectively, so cofinally many such prefixes exclude one unchanged eligible positive ordinary ramp."
status: "proved"
depends_on: ["L12738", "L12760", "L12762", "L12763"]
tier: 0
created: "2026-10-30T11:40:00Z"
updated: 2026-10-30T11:58:25Z
---

# Repeated-window paid endpoint supplier

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12764_repeated_window_paid_endpoint/_proof|_proof]]: Complete author-recorded argument at the stated scope.

***

## Statement

Use the complete native-three conventions. Suppose n distinct deletion columns k in {1,...,2n} share the window (epsilon_(8n+1-k),...,epsilon_(9n-1-k)). Set m=n(n-1)/2 and D_L=product_(j=1)^L(9^j-8^j). Then g_0 divides 3^(2n)D_(2n). There is an explicit complete integral row at Z_0=G=8^(m+n)9^(m+3n)D_(2n) with t(Z)/G<=B z q^(6n) and F_3(Z)<=B G q^(-n^2), where B=72 product_(r=1)^24(1+q^r)/(1-q^r)^2. For n>=47 it escapes every p>=129. Its endpoint and full coefficient leading log2 costs are at most 1.5+2.5 log2 9 and -1.5+3.5 log2 9, respectively, so cofinally many such prefixes exclude one unchanged eligible positive ordinary ramp.

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/conventions|the complete conventions, including the one-word integrality restriction]].

## Standing

Proved at author-recorded tier 0. No independent review or formal verification is recorded. The proof is in [the argument](_proof.md).

**Dependency roles.** [[theory/models_computation/burst_compression/L12738_complete_evaluated_profile_lattice/_index|L12738 supplies the full profiles, integral lifts and complete original maps]]; [[theory/models_computation/burst_compression/L12760_cofinal_affordable_original_consumer/_index|L12760 supplies the fixed-source integer contradiction once the real bill is paid]]; [[theory/models_computation/burst_compression/L12762_native_endpoint_ideal_bound/_index|L12762 supplies the binary unit and linear native endpoint bounds]]; [[theory/models_computation/burst_compression/L12763_paid_weak_tail_affine_section/_index|L12763 supplies the weak-tail original bound and its pin separation]].

## How to verify

Read the argument and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/evidence/_index|the exact finite evidence and its scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/evidence/main.py
```

The checker establishes its finite domains, not a uniform supplier or ordinary-source acquisition.

## Roadmap

The repeated-window hypothesis is not universal and supplies none of H, N or GE1-GE3. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/_index|The end-to-end sketch keeps the useful-original and source-coverage gaps separate]].
