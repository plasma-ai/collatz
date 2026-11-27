---
name: theory/models_computation/burst_compression/L12748_interior_weighted_covolume
title: "Interior weighted covolume"
desc: "For every binary prefix and n>=4, the complete interior evaluated profile lattice on columns 1,...,2n-1 has rank n-1 and original rank two. With actual interior row extrema, full equation-image index I_int, sigma_int=sigma-epsilon_(7n)-epsilon_(9n-1), q=8/9 and C_q^2=3+2/(1-q^2), its weighted covolume equals ..."
tags: []
sources: []
id: L12748
statement: "For every binary prefix and n>=4, the complete interior evaluated profile lattice on columns 1,...,2n-1 has rank n-1 and original rank two. With actual interior row extrema, full equation-image index I_int, sigma_int=sigma-epsilon_(7n)-epsilon_(9n-1), q=8/9 and C_q^2=3+2/(1-q^2), its weighted covolume equals 9^sigma_int sqrt(det(B_int B_int^T))/I_int and is at most q^(-epsilon_(7n)) C_q^n 9^sigma_int/I_int. The tropical extremal exponent alpha+beta equals sigma_int."
status: proved
tier: 0
depends_on: ["L12738", "L12739", "L9978"]
created: 2026-10-30T06:30:00Z
updated: 2026-10-30T06:30:27Z
---

# Interior weighted covolume

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12748_interior_weighted_covolume/_proof|_proof]]: Boundary corrections, complete image content and exact tropical cancellation.

***

## Statement

For every binary prefix and n>=4, the complete interior evaluated profile lattice on columns 1,...,2n-1 has rank n-1 and original rank two. With actual interior row extrema, full equation-image index I_int, sigma_int=sigma-epsilon_(7n)-epsilon_(9n-1), q=8/9 and C_q^2=3+2/(1-q^2), its weighted covolume equals 9^sigma_int sqrt(det(B_int B_int^T))/I_int and is at most q^(-epsilon_(7n)) C_q^n 9^sigma_int/I_int. The tropical extremal exponent alpha+beta equals sigma_int.

## Standing

Author-recorded proof (tier 0); no independent mathematical review or Lean construction is claimed.

**Dependency roles.** [[theory/models_computation/burst_compression/L12738_complete_evaluated_profile_lattice/_index|L12738 supplies the complete evaluated profiles, integral lifts and original consumer]]; [[theory/models_computation/burst_compression/L12739_weighted_point_covolume/_index|L12739 supplies the full-profile extrema and covolume normalization]]; [[theory/models_computation/burst_compression/L9978_general_original_rectangle_consumer/_index|L9978 supplies original rank on the shifted rectangle]].

See [_proof.md](_proof.md) for the complete argument.

## How to verify

Read the mathematical argument and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/selected_sections/evidence/_index|the exact finite evidence and its scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/selected_sections/evidence/main.py
```

The finite checker does not prove a uniform supplier or any ordinary-source acquisition.

## Roadmap

No gap remains in the stated author argument; independent review has not been commissioned. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/selected_sections/_index|The selected-section sketch records the remaining source and supplier obligations]].
