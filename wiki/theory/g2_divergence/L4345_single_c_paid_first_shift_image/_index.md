---
name: theory/g2_divergence/L4345_single_c_paid_first_shift_image
title: Complete single-C return image and minimum original price
desc: |
  Complete single-C return image and minimum original price.
tags: []
sources: []
id: L4345
statement: |
  Fix one positive shifted shortcut source z and an actual word
  E^e C E^r C from T, e,r>=1. Put y=z_T=2^e*q, u=3^e*q,
  S=e+1+r, v=z_(T+S), c=gcd(2u-1,2v-1), L=T+S+1.
  The complete first-shift image of the kernel sum v_t*z_(T+t)=0,
  with original weights 2^(S-t), is (3a_T Z) times (c Z).
  Its genuine class has leading coordinate 3a_T*k with k odd.
  For any such target (3a_T*k,E), E in cZ, the minimum original
  coefficient price is bounded above and below by positive constants
  depending only on e,r times y+|k|+|E-mu*k|, where
  mu=(2u-1)/(2^(r+3)*3^(e-1)). At pd anchors e<=V these constants
  depend only on V. For E!=0 the entire pulled-back content is
  gcd(3a_T*k,E), the first failure is one, and primitive precision is
  L+v2(E). No useful-height supplier is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# Complete single-C return image and minimum original price

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4345_single_c_paid_first_shift_image/_proof|_proof]]: Complete argument with original coefficient prices, full content and control scope.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean verification is asserted.

**How to verify.** Read [[theory/g2_divergence/L4345_single_c_paid_first_shift_image/_proof|the complete proof]].
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/evidence/_index|The rerunnable finite evidence]] reconstructs the
specified rows, full contents, original prices and controls. It is not a
proof of the universal statement or an independent verification warrant.

**Role in the target.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/_index|The first-return image construction]]
retains these formulas in the whole L528 sketch. A useful primitive-height
selection theorem remains open; this claim does not settle L528.

## Roadmap

The stated single-C return image and minimum original-price characterization are closed at author standing (tier 0; no independent review or Lean formalization). Proving a useful primitive-height selection theorem in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/_index|the first-return image construction]] remains open.
