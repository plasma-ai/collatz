---
name: theory/g2_divergence/pole_excursions/L10370_unbounded_first_trade_delay
title: "Arbitrarily late first trades with bounded depth and paid prefix floors"
desc: "Positive convergent originals of full depth six whose first cut-zero equal-count shortening has unbounded endpoint, while an explicit quarter-price trade is paid."
tags: []
sources: []
id: L10370
statement: |
  For every integer r>=27 there exists a positive integer n, with a
  convergent shortcut 3x+1 orbit and full depth D_n(0)=6, following
  W_r=(110)^r 11001101001000 for L=3r+14 steps. Every original
  multiplier P_t is at least one for 0<=t<=L. The positive integer
  m=(n-15)/4 follows V_r=(110)^r 101010101010, has the same odd
  count a=2r+6, and reaches T^L(n) after L-2 steps; the complete
  original price ratio is 1/4 and 4*C_Vr-C_Wr=15*3^a. No cut-zero
  equal-count shortening is possible at any endpoint 1<=u<=3r.
  Therefore its first such endpoint lies in (3r,3r+14]. The full
  depth is sup_{t>=0}(3*v2(T^t(n)+1)-2t). The originals may depend
  on r; no single divergent ordinary original is supplied.
status: proved
tier: 0
depends_on: [L8407, L10369]
created: 2026-10-28T11:00:00Z
updated: 2026-10-28T11:11:22Z
---

# Arbitrarily late first trades with bounded depth and paid prefix floors

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L10370_unbounded_first_trade_delay/_proof|_proof]]: A repeated signed-cycle prefix preserves an exact residual and delays the first possible equal-count trade.

***

**Standing.** Author-recorded proof, tier 0. This refutes a uniform endpoint
cutoff based only on the stated finite floors and full depth. It does not
refute or prove a supplier under divergence for one fixed original.

**Argument.** [The construction](_proof.md) retains the entire ternary
unit and terminates each original at a power of two. An arbitrary finite
prefix is not treated as an infinite ordinary orbit.

**Dependency roles.** [[theory/g2_divergence/pole_excursions/L8407_gap_surgery_accounting/_index|L8407 supplies positive integral inverse histories and their complete price]].
[[theory/g2_divergence/pole_excursions/L10369_signed_cycle_shortening_obstruction/_index|L10369 excludes every earlier equal-count shortening during the repeated signed-cycle prefix]].

## How to verify

Read the proof and run
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/source_surgery/evidence/_index|the exact word, modular-power, floor, depth, and native-control checks]].
The universal family is given by an integer formula; its large powers of
two need not be materialized to check the modular certificate.

## Roadmap

The stated finite-source family is closed at author standing.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/source_surgery/_index|The source-specific acquisition step remains open]].
