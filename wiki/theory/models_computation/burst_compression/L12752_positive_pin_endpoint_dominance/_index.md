---
name: theory/models_computation/burst_compression/L12752_positive_pin_endpoint_dominance
title: "Endpoint dominance separates positive pins"
desc: "For every binary prefix and n>=2, let Z be an integral evaluated profile row, g=abs(Z_0)>0 and F(Z)=max_k abs(Z_k)9^(-w_k). If F(Z)<=2^n g, then its complete original values at q=8/9,z=128/243 satisfy P(z)-p Q(z)!=0 for every real p>=129. In particular Q(z)!=0. Cofinal rows of this kind with log2 F(Z)<=c n^2+..."
tags: []
sources: []
id: L12752
statement: "For every binary prefix and n>=2, let Z be an integral evaluated profile row, g=abs(Z_0)>0 and F(Z)=max_k abs(Z_k)9^(-w_k). If F(Z)<=2^n g, then its complete original values at q=8/9,z=128/243 satisfy P(z)-p Q(z)!=0 for every real p>=129. In particular Q(z)!=0. Cofinal rows of this kind with log2 F(Z)<=c n^2+O(n), c<118.5-66log2(3), exclude a fixed eligible positive ordinary-source pin through the unchanged-integer consumer."
status: proved
tier: 0
depends_on: ["L12738"]
created: 2026-10-30T06:30:00Z
updated: 2026-10-30T06:30:27Z
---

# Endpoint dominance separates positive pins

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12752_positive_pin_endpoint_dominance/_proof|_proof]]: Literal complete original evaluation and a uniformly dominated tail.

***

## Statement

For every binary prefix and n>=2, let Z be an integral evaluated profile row, g=abs(Z_0)>0 and F(Z)=max_k abs(Z_k)9^(-w_k). If F(Z)<=2^n g, then its complete original values at q=8/9,z=128/243 satisfy P(z)-p Q(z)!=0 for every real p>=129. In particular Q(z)!=0. Cofinal rows of this kind with log2 F(Z)<=c n^2+O(n), c<118.5-66log2(3), exclude a fixed eligible positive ordinary-source pin through the unchanged-integer consumer.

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
