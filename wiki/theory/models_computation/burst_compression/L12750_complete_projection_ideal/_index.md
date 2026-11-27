---
name: theory/models_computation/burst_compression/L12750_complete_projection_ideal
title: "Complete integral projection ideal"
desc: "Let A be an integer n by N matrix of rank n, Lambda=ker_Z A, and r=N-n. For any coordinate set I whose complementary submatrix A_J has rank n, the image pi_I(Lambda) has index I(A_J)/I(A) in Z^I, where I(B) is the index of the full integer column image of B in Z^n. Every I-coordinate of an integral..."
tags: []
sources: []
id: L12750
statement: "Let A be an integer n by N matrix of rank n, Lambda=ker_Z A, and r=N-n. For any coordinate set I whose complementary submatrix A_J has rank n, the image pi_I(Lambda) has index I(A_J)/I(A) in Z^I, where I(B) is the index of the full integer column image of B in Z^n. Every I-coordinate of the exterior product of cardinality(I) vectors from Lambda is divisible by this index."
status: proved
tier: 0
depends_on: []
created: 2026-10-30T06:30:00Z
updated: 2026-10-30T06:30:27Z
---

# Complete integral projection ideal

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12750_complete_projection_ideal/_proof|_proof]]: The exact sequence identifies every integral completion obstruction.

***

## Statement

Let A be an integer n by N matrix of rank n, Lambda=ker_Z A, and r=N-n. For any coordinate set I whose complementary submatrix A_J has rank n, the image pi_I(Lambda) has index I(A_J)/I(A) in Z^I, where I(B) is the index of the full integer column image of B in Z^n. Every I-coordinate of the exterior product of cardinality(I) vectors from Lambda is divisible by this index.

## Standing

Author-recorded proof (tier 0); no independent mathematical review or Lean construction is claimed.

See [_proof.md](_proof.md) for the complete argument.

## How to verify

Read the mathematical argument and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/selected_sections/evidence/_index|the exact finite evidence and its scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/selected_sections/evidence/main.py
```

The finite checker does not prove a uniform supplier or any ordinary-source acquisition.

## Roadmap

No gap remains in the stated author argument; independent review has not been commissioned. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/selected_sections/_index|The selected-section sketch records the remaining source and supplier obligations]].
