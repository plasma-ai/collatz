---
name: theory/g2_divergence/L4347_delayed_c_boundary_prefix_collapse
title: Delayed C-boundary circuits collapse to ordinary prefixes
desc: |
  Delayed C-boundary circuits collapse to ordinary prefixes.
tags: []
sources: []
id: L4347
statement: |
  On an actual positive shifted ternary word E^e C^k E from anchor T,
  put S=e+k. If S-d-2,S-d-1,S-d lie in the C run, d>=1, place
  coefficients (1,-3,2) there and zero elsewhere, using original weights
  2^(S-t). The price is 12*2^d, all complete rows through shift d
  vanish, and the first nonzero row is 2^(d+2)*P_(T+S-1).
  After removing full numerical content its primitive direction and
  precision are exactly those of that ordinary prefix. Thus first-shift
  three-coordinate compression cannot preserve higher-shift outputs.
  For general odd multiplier m and C deposit beta the row is instead
  2^(d+1)*(m-1)*P_(T+S-1)+(0,beta*(m-3)*2^(T+S+d));
  the signed ternary collapse and quinary residual remain explicit.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# Delayed C-boundary circuits collapse to ordinary prefixes

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4347_delayed_c_boundary_prefix_collapse/_proof|_proof]]: Complete argument with original coefficient prices, full content and control scope.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean verification is asserted.

**How to verify.** Read [[theory/g2_divergence/L4347_delayed_c_boundary_prefix_collapse/_proof|the complete proof]].
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/evidence/_index|The rerunnable finite evidence]] reconstructs the
specified rows, full contents, original prices and controls. It is not a
proof of the universal statement or an independent verification warrant.

**Role in the target.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/_index|The first-return image construction]]
retains these formulas in the whole L528 sketch. A useful primitive-height
selection theorem remains open; this claim does not settle L528.

## Roadmap

The stated delayed C-boundary circuit collapse is closed at author standing (tier 0; no independent review or Lean formalization). Proving a useful primitive-height selection theorem in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/_index|the first-return image construction]] remains open.
