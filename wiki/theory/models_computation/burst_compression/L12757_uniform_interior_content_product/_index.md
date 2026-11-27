---
name: theory/models_computation/burst_compression/L12757_uniform_interior_content_product
title: "Uniform interior content-weighted product"
desc: "For every binary prefix and n>=4, let L_int be the complete interior evaluated profile lattice weighted by 9^(-w_k), and let g be the prime-to-six part of its fully normalized equation-image index. Its sup-norm successive minima satisfy g product_(i=1)^(n-2) lambda_i(L_int)>=2^(-4n^2)."
tags: []
sources: []
id: L12757
statement: "For every binary prefix and n>=4, let L_int be the complete interior evaluated profile lattice weighted by 9^(-w_k), and let g be the prime-to-six part of its fully normalized equation-image index. Its sup-norm successive minima satisfy g product_(i=1)^(n-2) lambda_i(L_int)>=2^(-4n^2)."
status: open
depends_on: ["L12738", "L12748"]
created: 2026-10-30T06:30:00Z
updated: 2026-10-30T06:30:27Z
---

# Uniform interior content-weighted product

[[theory/models_computation/burst_compression/_index|..]]

***

## Statement

For every binary prefix and n>=4, let L_int be the complete interior evaluated profile lattice weighted by 9^(-w_k), and let g be the prime-to-six part of its fully normalized equation-image index. Its sup-norm successive minima satisfy g product_(i=1)^(n-2) lambda_i(L_int)>=2^(-4n^2).

## Standing

Open; no proof of the uniform conjunction is asserted.

**Dependency roles.** [[theory/models_computation/burst_compression/L12738_complete_evaluated_profile_lattice/_index|L12738 supplies the complete evaluated profiles, integral lifts and original consumer]]; [[theory/models_computation/burst_compression/L12748_interior_weighted_covolume/_index|L12748 supplies the normalized interior matrix and its weighted volume]].

## How to verify

Read the mathematical argument and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/selected_sections/evidence/_index|the exact finite evidence and its scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/selected_sections/evidence/main.py
```

The finite checker does not prove a uniform supplier or any ordinary-source acquisition.

## Roadmap

Prove the content-weighted lower product or supply a cheaper original direction without a full span. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/selected_sections/_index|The selected-section sketch records the remaining source and supplier obligations]].
