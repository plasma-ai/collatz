---
name: theory/g0_cycles/L2712_crossing_amplitude_descent
desc: "Consecutive difference crossings can increase absolute U on positive ordinary local paired paths."
tags: []
sources: []
id: L2712
statement: |
  For every pair of positive ordinary unit Collatz paths x_i,y_i,
  let h_(i+1)=h_i+f_i-e_i, where e_i and f_i are their exact
  positive exponents, and put U_i=2^max(-h_i,0)*x_i-
  2^max(h_i,0)*y_i. If h_i is in {0,H,-H} and the consecutive
  U sign crossings occur at inputs 0 and n, with h_0=H, U_0>0,
  h_n=-H and U_n<0, then abs(U_n)<abs(U_0).
  This is a local assertion; no physical periodic closure is assumed.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T02:53:09Z
updated: 2026-10-28T03:01:05Z
---

# theory/g0_cycles/L2712_crossing_amplitude_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2712_crossing_amplitude_descent/_refutation|_refutation]]: Consecutive difference crossings can increase absolute U on positive ordinary local paired paths.

***

The [refutation](_refutation.md) checks the proposed local rank on
literal unit paths, including both crossing edges. The failure
requires retaining the zero-block S reset in any replacement rank.
It does not refute the complete ordinary-source half-target implication.

**Standing:** author-recorded refutation, tier 0. No independent verification or solution of the complete ordinary-unit half-target implication is asserted.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/zero_blocks/_index|zero-block selection analysis]] explains the role and remaining gap. The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/zero_blocks/evidence/_index|shared executable evidence]] reconstructs the finite controls from exact inputs.

## Roadmap

The stated claim has no remaining mathematical obligation at author standing.
