---
name: theory/g2_divergence/L10255_bounded_scalar_quadratic_price
title: Quadratic bounded-scalar cost and a linear growing-content lift
desc: |
  Quadratic bounded-scalar cost and a linear growing-content lift.
tags: []
sources: []
id: L10255
statement: |
  Let y=898 modulo4096, y=2+128*ell, and use the four-zero unweighted
  window (EC)^3(EEC)^2 with support 0,...,8. Every genuine row with
  F_4=lambda*(63,2), lambda odd, has original coefficient price at least
  y*(9y-544*abs(lambda))/148956. An explicit row with
  c0=80+2664*ell,c2=-24-1350*ell,c4=1+307*ell,c7=-17*ell
  has four evaluated zeros, first nonzero F_4=(5+396*ell)*(63,2),
  full content 5+396*ell and price 105+4338*ell.
  Thus bounded scalars cost quadratically as y grows, whereas this growing
  odd scalar has linear price. For any original prefix (a,E,T) reaching y,
  the primitive output is (63a,63E+2^(T+1)), its full content is unchanged,
  its precision is T+8, and Q<=128. The assertion is a price comparison,
  not an optimality claim or an unbounded-quality supplier.
status: proved
tier: 0
depends_on: [L10253]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T04:52:48Z
---

# Quadratic bounded-scalar cost and a linear growing-content lift

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10255_bounded_scalar_quadratic_price/_proof|_proof]]: A complete price lower bound, explicit growing content and its original-source limitation.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or
Lean verification is asserted. The whole L528 supplier remains open.

**How to verify.** Read [[theory/g2_divergence/L10255_bounded_scalar_quadratic_price/_proof|the complete argument]]
and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/return_stacks/paid_sections/evidence/_index|the exact evidence and retained certificates]].

**Dependency roles.** [[theory/g2_divergence/L10253_uniform_paid_four_zero_sections/_index|L10253 supplies the exact base-cylinder row identities]], specialized here and divided by9.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/return_stacks/paid_sections/_index|The paid evaluated-image sketch]]
keeps this representation result separate from useful occurrence and
primitive height on one fixed original integer.

## Roadmap

The stated result is complete at author standing. The research page records
the distinct uniform-image, occurrence and same-source height gaps.
