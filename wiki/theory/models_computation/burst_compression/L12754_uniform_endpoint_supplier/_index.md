---
name: theory/models_computation/burst_compression/L12754_uniform_endpoint_supplier
title: "Uniform endpoint ideal and affine lift"
desc: "For every binary prefix and n>=2, let g_0>0 generate the zeroth-coordinate ideal of the complete evaluated profile lattice. Then g_0 divides 9^3 product_(j=1)^(2n)(9^j-8^j), and the fibre Z_0=g_0 contains an integral row with F(Z)<=2^n g_0."
tags: []
sources: []
id: L12754
statement: "For every binary prefix and n>=2, let g_0>0 generate the zeroth-coordinate ideal of the complete evaluated profile lattice. Then g_0 divides 9^3 product_(j=1)^(2n)(9^j-8^j), and the fibre Z_0=g_0 contains an integral row with F(Z)<=2^n g_0."
status: open
depends_on: ["L12738", "L12750", "L12752"]
created: 2026-10-30T06:30:00Z
updated: 2026-10-30T06:30:27Z
---

# Uniform endpoint ideal and affine lift

[[theory/models_computation/burst_compression/_index|..]]

***

## Statement

For every binary prefix and n>=2, let g_0>0 generate the zeroth-coordinate ideal of the complete evaluated profile lattice. Then g_0 divides 9^3 product_(j=1)^(2n)(9^j-8^j), and the fibre Z_0=g_0 contains an integral row with F(Z)<=2^n g_0.

## Standing

Open; no proof of the uniform conjunction is asserted.

**Dependency roles.** [[theory/models_computation/burst_compression/L12738_complete_evaluated_profile_lattice/_index|L12738 supplies the complete evaluated profiles, integral lifts and original consumer]]; [[theory/models_computation/burst_compression/L12750_complete_projection_ideal/_index|L12750 supplies the complete integral projection-index identity]]; [[theory/models_computation/burst_compression/L12752_positive_pin_endpoint_dominance/_index|L12752 supplies separation from the positive source pin]].

## How to verify

Read the mathematical argument and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/selected_sections/evidence/_index|the exact finite evidence and its scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/selected_sections/evidence/main.py
```

The finite checker does not prove a uniform supplier or any ordinary-source acquisition.

If both clauses hold, log2 F<=2log2(9)n^2+O(n), below the ternary credit. L12752 then excludes a fixed eligible positive ramp source. This conditional consequence supplies no arbitrary-H2 acquisition or mandatory language exclusion.

## Roadmap

The two clauses require separate proofs. A deletion-image divisor does not price an inhomogeneous fibre. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/selected_sections/_index|The selected-section sketch records the remaining source and supplier obligations]].
