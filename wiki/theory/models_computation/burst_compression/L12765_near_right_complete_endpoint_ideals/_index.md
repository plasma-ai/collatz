---
name: theory/models_computation/burst_compression/L12765_near_right_complete_endpoint_ideals
title: "Exact complete ideals at a near-right defect"
desc: "Exact complete ideals at a near-right defect."
tags: []
sources: []
id: "L12765"
statement: "In native three, for n>=2 and the local word whose only nonzero bit from 6n through 9n-1 is epsilon_(9n-2)=1, the complete endpoint ideal is g_0=product_(j=1)^(n-2)(9^j-8^j). The coordinate-one ideal in Lambda_0 is g_1=9 product_(j=1)^(n-1)(9^j-8^j). Consequently theta_1 g_1/g_0=9z q^(8n)(1-q^(n-1))."
status: "proved"
depends_on: ["L12738", "L12750", "L12753", "L12762"]
tier: 0
created: "2026-10-30T11:40:00Z"
updated: 2026-10-30T11:58:25Z
---

# Exact complete ideals at a near-right defect

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12765_near_right_complete_endpoint_ideals/_proof|_proof]]: Complete author-recorded argument at the stated scope.

***

## Statement

In native three, for n>=2 and the local word whose only nonzero bit from 6n through 9n-1 is epsilon_(9n-2)=1, the complete endpoint ideal is g_0=product_(j=1)^(n-2)(9^j-8^j). The coordinate-one ideal in Lambda_0 is g_1=9 product_(j=1)^(n-1)(9^j-8^j). Consequently theta_1 g_1/g_0=9z q^(8n)(1-q^(n-1)).

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/conventions|the complete conventions, including the one-word integrality restriction]].

## Standing

Proved at author-recorded tier 0. No independent review or formal verification is recorded. The proof is in [the argument](_proof.md).

**Dependency roles.** [[theory/models_computation/burst_compression/L12750_complete_projection_ideal/_index|L12750 identifies complete projection ideals with full column-index quotients]]; [[theory/models_computation/burst_compression/L12738_complete_evaluated_profile_lattice/_index|L12738 supplies the full profiles, integral lifts and complete original maps]]; [[theory/models_computation/burst_compression/L12753_native_unit_equation_minor/_index|L12753 supplies the imposed-row native unit minor]]; [[theory/models_computation/burst_compression/L12762_native_endpoint_ideal_bound/_index|L12762 supplies the binary unit and linear native endpoint bounds]].

## How to verify

Read the argument and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/evidence/_index|the exact finite evidence and its scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/evidence/main.py
```

The checker establishes its finite domains, not a uniform supplier or ordinary-source acquisition.

## Roadmap

This relative projection identity is not an upper bound on a full affine covering radius. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/_index|The end-to-end sketch keeps the useful-original and source-coverage gaps separate]].
