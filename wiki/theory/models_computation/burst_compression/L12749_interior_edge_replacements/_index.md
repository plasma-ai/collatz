---
name: theory/models_computation/burst_compression/L12749_interior_edge_replacements
title: "Integral interior edge replacements"
desc: "For every n>=4 and h=9 or 25, the two explicit Gaussian edge constructions in the proof give n-1 independent integral interior profile vectors for the right local word 0^(3n-3)11 and the left local word 00 1^(3n-3). The right replacement has F<=2^(n+2)h^(n(n-1)/2+1-(n-1)); the left replacement has F<=2^(n+2)h..."
tags: []
sources: []
id: L12749
statement: "For every n>=4 and h=9 or 25, the two explicit Gaussian edge constructions in the proof give n-1 independent integral interior profile vectors for the right local word 0^(3n-3)11 and the left local word 00 1^(3n-3). The right replacement has F<=2^(n+2)h^(n(n-1)/2+1-(n-1)); the left replacement has F<=2^(n+2)h^(n(n-1)/2+1). The accompanying Gaussian directions have the stated smaller bounds and every point has a complete integral bounded-digit preimage."
status: proved
tier: 0
depends_on: ["L12738", "L12745"]
created: 2026-10-30T06:30:00Z
updated: 2026-10-30T06:30:27Z
---

# Integral interior edge replacements

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12749_interior_edge_replacements/_proof|_proof]]: Explicit integral native spans with their full profile prices.

***

## Statement

For every n>=4 and h=9 or 25, the two explicit Gaussian edge constructions in the proof give n-1 independent integral interior profile vectors for the right local word 0^(3n-3)11 and the left local word 00 1^(3n-3). The right replacement has F<=2^(n+2)h^(n(n-1)/2+1-(n-1)); the left replacement has F<=2^(n+2)h^(n(n-1)/2+1). The accompanying Gaussian directions have the stated smaller bounds and every point has a complete integral bounded-digit preimage.

## Standing

Author-recorded proof (tier 0); no independent mathematical review or Lean construction is claimed.

**Dependency roles.** [[theory/models_computation/burst_compression/L12738_complete_evaluated_profile_lattice/_index|L12738 supplies the complete evaluated profiles, integral lifts and original consumer]]; [[theory/models_computation/burst_compression/L12745_gaussian_terminal_evaluated_spans/_index|L12745 supplies the Gaussian product identities and price bounds]].

See [_proof.md](_proof.md) for the complete argument.

## How to verify

Read the mathematical argument and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/selected_sections/evidence/_index|the exact finite evidence and its scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/selected_sections/evidence/main.py
```

The finite checker does not prove a uniform supplier or any ordinary-source acquisition.

## Roadmap

No gap remains in the stated author argument; independent review has not been commissioned. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/selected_sections/_index|The selected-section sketch records the remaining source and supplier obligations]].
