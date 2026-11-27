---
name: theory/models_computation/burst_compression/L12755_narrow_gaussian_endpoint_divisor
title: "Narrow Gaussian endpoint divisor"
desc: "For every binary prefix and n>=2, the zeroth-coordinate ideal generator g_0 of the complete evaluated profile lattice divides 9 product_(j=1)^(n-1)(9^j-8^j)."
tags: []
sources: []
id: L12755
statement: "For every binary prefix and n>=2, the zeroth-coordinate ideal generator g_0 of the complete evaluated profile lattice divides 9 product_(j=1)^(n-1)(9^j-8^j)."
status: refuted
tier: 0
depends_on: ["L12738", "L12750"]
created: 2026-10-30T06:30:00Z
updated: 2026-10-30T06:30:27Z
---

# Narrow Gaussian endpoint divisor

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12755_narrow_gaussian_endpoint_divisor/_refutation|_refutation]]: Exact complete deletion quotients contradict the proposed Gaussian divisor.

***

## Statement

For every binary prefix and n>=2, the zeroth-coordinate ideal generator g_0 of the complete evaluated profile lattice divides 9 product_(j=1)^(n-1)(9^j-8^j).

## Standing

Refuted at author scope (tier 0). The target L528 is not refuted.

**Dependency roles.** [[theory/models_computation/burst_compression/L12738_complete_evaluated_profile_lattice/_index|L12738 supplies the complete evaluated profiles, integral lifts and original consumer]]; [[theory/models_computation/burst_compression/L12750_complete_projection_ideal/_index|L12750 supplies the complete integral projection-index identity]].

See [_refutation.md](_refutation.md) for the complete argument.

## How to verify

Read the mathematical argument and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/selected_sections/evidence/_index|the exact finite evidence and its scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/selected_sections/evidence/main.py
```

The finite checker does not prove a uniform supplier or any ordinary-source acquisition.

## Roadmap

No gap remains in the stated counterexample; independent review has not been commissioned. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/selected_sections/_index|The selected-section sketch records the remaining source and supplier obligations]].
