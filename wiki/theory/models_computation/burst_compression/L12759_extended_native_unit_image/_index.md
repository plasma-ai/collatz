---
name: theory/models_computation/burst_compression/L12759_extended_native_unit_image
title: "Extended native unit minor and image index"
desc: "Extended native unit minor and image index."
tags: []
sources: []
id: "L12759"
statement: "For n>=2 and b in {3,5}, the complete row-zero extension A_plus has a native-unit minor on columns 0,2,...,2n. Consequently u(Lambda)=h_0 Z with h_0=I(A_plus)/I(A) prime to b, and the sublattice {Z in Lambda: b^(12n+3) divides u(Z)} has index b^(12n+3). Every integer basis of Lambda contains a row with delta_b<=12n+2."
status: "proved"
depends_on: ["L12738", "L12753", "L12758"]
tier: 0
created: "2026-10-30T11:40:00Z"
updated: 2026-10-30T11:58:25Z
---

# Extended native unit minor and image index

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12759_extended_native_unit_image/_proof|_proof]]: Complete author-recorded argument at the stated scope.

***

## Statement

For n>=2 and b in {3,5}, the complete row-zero extension A_plus has a native-unit minor on columns 0,2,...,2n. Consequently u(Lambda)=h_0 Z with h_0=I(A_plus)/I(A) prime to b, and the sublattice {Z in Lambda: b^(12n+3) divides u(Z)} has index b^(12n+3). Every integer basis of Lambda contains a row with delta_b<=12n+2.

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/conventions|the complete conventions, including the one-word integrality restriction]].

## Standing

Proved at author-recorded tier 0. No independent review or formal verification is recorded. The proof is in [the argument](_proof.md).

**Dependency roles.** [[theory/models_computation/burst_compression/L12738_complete_evaluated_profile_lattice/_index|L12738 supplies the full profiles, integral lifts and complete original maps]]; [[theory/models_computation/burst_compression/L12753_native_unit_equation_minor/_index|L12753 supplies the imposed-row native unit minor]]; [[theory/models_computation/burst_compression/L12758_native_adic_original_escape/_index|L12758 supplies native-adic escape from limited row-zero cancellation]].

## How to verify

Read the argument and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/evidence/_index|the exact finite evidence and its scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/evidence/main.py
```

The checker establishes its finite domains, not a uniform supplier or ordinary-source acquisition.

## Roadmap

The index does not bound the coefficient norm of an escaping basis row. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/_index|The end-to-end sketch keeps the useful-original and source-coverage gaps separate]].
