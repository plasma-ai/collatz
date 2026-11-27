---
name: theory/models_computation/burst_compression/L12753_native_unit_equation_minor
title: "Native unit equation-image minor"
desc: "For every binary prefix, n>=2 and native base b in {3,5}, let A be the fully normalized evaluated profile matrix with h=b^2. Its n by n submatrix in even columns 0,2,...,2n-2 has determinant nonzero modulo b. Consequently b does not divide the full equation-image index I(A). This makes no assertion about the ..."
tags: []
sources: []
id: L12753
statement: "For every binary prefix, n>=2 and native base b in {3,5}, let A be the fully normalized evaluated profile matrix with h=b^2. Its n by n submatrix in even columns 0,2,...,2n-2 has determinant nonzero modulo b. Consequently b does not divide the full equation-image index I(A). This makes no assertion about the column-zero deletion index or an affine lift price."
status: proved
tier: 0
depends_on: ["L12738"]
created: 2026-10-30T06:30:00Z
updated: 2026-10-30T06:30:27Z
---

# Native unit equation-image minor

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12753_native_unit_equation_minor/_proof|_proof]]: A tridiagonal native reduction has no opposite pair of unit edges.

***

## Statement

For every binary prefix, n>=2 and native base b in {3,5}, let A be the fully normalized evaluated profile matrix with h=b^2. Its n by n submatrix in even columns 0,2,...,2n-2 has determinant nonzero modulo b. Consequently b does not divide the full equation-image index I(A). This makes no assertion about the column-zero deletion index or an affine lift price.

## Standing

Author-recorded proof (tier 0); no independent mathematical review or Lean construction is claimed.

**Dependency roles.** [[theory/models_computation/burst_compression/L12738_complete_evaluated_profile_lattice/_index|L12738 supplies the complete evaluated profiles, integral lifts and original consumer]].

See [_proof.md](_proof.md) for the complete argument.

## How to verify

Read the mathematical argument and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/selected_sections/evidence/_index|the exact finite evidence and its scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/selected_sections/evidence/main.py
```

The finite checker does not prove a uniform supplier or any ordinary-source acquisition.

## Roadmap

No gap remains in the stated author argument; independent review has not been commissioned. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/selected_sections/_index|The selected-section sketch records the remaining source and supplier obligations]].
