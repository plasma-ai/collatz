---
name: theory/g2_divergence/L4344_constrained_first_shift_conductors
title: Complete first-shift conductors and support divisibility
desc: |
  Complete first-shift conductors and support divisibility.
tags: []
sources: []
id: L4344
statement: |
  For one positive shifted shortcut orbit, fix anchor T and support S,
  y_t=z_(T+t), rho_t=2^(S-t), and the integer kernel sum v_t*y_t=0.
  Let J_S be its image (sum rho_t*v_t*a_(T+t+1), sum v_t*y_(t+1)).
  For rank-two images the odd index, also after division by a_(T+1),
  forms a divisor chain as S increases. The same assertion holds with
  n earlier zero rows and first output at n, dividing by a_(T+n).
  For n=1 put alpha_t=a_(T+t)/2^t. If CC occurs at b,b+1, set
  d=(y_b-1)/alpha_b and h_t=y_(t+1)-y_t+d*alpha_(t+1).
  The part of the image index coprime to six is exactly the residual
  ideal (h_t) over Z[1/6], represented by its positive generator coprime to six.
  If ECE occurs, it is instead the part coprime to six of
  gcd_(t a C position)(2y_t-1). Zero residual ideal means rank below two.
  Complete E and C runs give the divisibilities stated in the proof;
  no stabilization time, terminal index or lift-price bound is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# Complete first-shift conductors and support divisibility

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4344_constrained_first_shift_conductors/_proof|_proof]]: Complete argument with original coefficient prices, full content and control scope.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean verification is asserted.

**How to verify.** Read [[theory/g2_divergence/L4344_constrained_first_shift_conductors/_proof|the complete proof]].
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/evidence/_index|The rerunnable finite evidence]] reconstructs the
specified rows, full contents, original prices and controls. It is not a
proof of the universal statement or an independent verification warrant.

**Role in the target.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/_index|The first-return image construction]]
retains these formulas in the whole L528 sketch. A useful primitive-height
selection theorem remains open; this claim does not settle L528.

## Roadmap

The stated first-shift conductor and support-divisibility identities are closed at author standing (tier 0; no independent review or Lean formalization). Proving a useful primitive-height selection theorem in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/_index|the first-return image construction]] remains open.
