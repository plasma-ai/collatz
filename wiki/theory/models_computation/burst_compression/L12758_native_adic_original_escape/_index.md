---
name: theory/models_computation/burst_compression/L12758_native_adic_original_escape
title: "Native-adic escape of complete originals"
desc: "Native-adic escape of complete originals."
tags: []
sources: []
id: "L12758"
statement: "For every n>=2, binary word and b in {3,5}, use the complete cutoff-zero conventions. Every nonzero Z in Lambda with delta_b(Z)<=12n+2 satisfies v_b(A_orig)<v_b(B_orig), hence A_orig-p B_orig is nonzero for every p in Z_(b)."
status: "proved"
depends_on: ["L12738"]
tier: 0
created: "2026-10-30T11:40:00Z"
updated: 2026-10-30T11:58:25Z
---

# Native-adic escape of complete originals

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12758_native_adic_original_escape/_proof|_proof]]: Complete author-recorded argument at the stated scope.

***

## Statement

For every n>=2, binary word and b in {3,5}, use the complete cutoff-zero conventions. Every nonzero Z in Lambda with delta_b(Z)<=12n+2 satisfies v_b(A_orig)<v_b(B_orig), hence A_orig-p B_orig is nonzero for every p in Z_(b).

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/conventions|the complete conventions, including the one-word integrality restriction]].

## Standing

Proved at author-recorded tier 0. No independent review or formal verification is recorded. The proof is in [the argument](_proof.md).

**Dependency roles.** [[theory/models_computation/burst_compression/L12738_complete_evaluated_profile_lattice/_index|L12738 supplies the full profiles, integral lifts and complete original maps]].

## How to verify

Read the argument and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/evidence/_index|the exact finite evidence and its scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/evidence/main.py
```

The checker establishes its finite domains, not a uniform supplier or ordinary-source acquisition.

## Roadmap

The remaining problem is an affordable row satisfying the criterion. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/_index|The end-to-end sketch keeps the useful-original and source-coverage gaps separate]].
