---
name: theory/models_computation/burst_compression/L12762_native_endpoint_ideal_bound
title: "Native and binary parts of the endpoint ideal"
desc: "Native and binary parts of the endpoint ideal."
tags: []
sources: []
id: "L12762"
statement: "For n>=2, b in {3,5}, and every binary word in the complete cutoff-zero lattice, the endpoint ideal g_0 is odd and v_b(g_0)<=2 sum_(a=0)^(n-1) epsilon_(9n-3a-1)<=2n."
status: "proved"
depends_on: ["L12738", "L12750", "L12753"]
tier: 0
created: "2026-10-30T11:40:00Z"
updated: 2026-10-30T11:58:25Z
---

# Native and binary parts of the endpoint ideal

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12762_native_endpoint_ideal_bound/_proof|_proof]]: Complete author-recorded argument at the stated scope.

***

## Statement

For n>=2, b in {3,5}, and every binary word in the complete cutoff-zero lattice, the endpoint ideal g_0 is odd and v_b(g_0)<=2 sum_(a=0)^(n-1) epsilon_(9n-3a-1)<=2n.

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/conventions|the complete conventions, including the one-word integrality restriction]].

## Standing

Proved at author-recorded tier 0. No independent review or formal verification is recorded. The proof is in [the argument](_proof.md).

**Dependency roles.** [[theory/models_computation/burst_compression/L12750_complete_projection_ideal/_index|L12750 identifies complete projection ideals with full column-index quotients]]; [[theory/models_computation/burst_compression/L12738_complete_evaluated_profile_lattice/_index|L12738 supplies the full profiles, integral lifts and complete original maps]]; [[theory/models_computation/burst_compression/L12753_native_unit_equation_minor/_index|L12753 supplies the imposed-row native unit minor]].

## How to verify

Read the argument and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/evidence/_index|the exact finite evidence and its scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/evidence/main.py
```

The checker establishes its finite domains, not a uniform supplier or ordinary-source acquisition.

## Roadmap

The complete nonnative multiplicities remain open for arbitrary words. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/_index|The end-to-end sketch keeps the useful-original and source-coverage gaps separate]].
