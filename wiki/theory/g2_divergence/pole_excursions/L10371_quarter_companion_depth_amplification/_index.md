---
name: theory/g2_divergence/pole_excursions/L10371_quarter_companion_depth_amplification
title: "Fixed quarter companions can amplify full depth without bound"
desc: "Positive originals of full depth six have quarter companions of arbitrarily large initial full depth; changing the cycle center repairs this family only."
tags: []
sources: []
id: L10371
statement: |
  For every integer r>=27 there is a convergent positive shortcut
  3x+1 original n from L10370 with D_n(0)=6 and P_t>=1 through
  t=3r+14, for which m_1=(n-3)/4 is a positive even integer and
  v2(T(m_1)+1)=3r. Consequently D_{m_1}(0)>=9r-2. In contrast,
  m_5=(n-15)/4 is positive, has D_{m_5}(0)=6, and has the paid
  same-odd-count merge of complete original price 1/4 supplied by
  L10370. Thus no bound D_{(n-3)/4}(0)<=F(D_n(0)) with finite
  F(6) holds on all these ordinary originals. This does not refute
  eventual H2 transfer or a construction depending on divergence.
status: proved
tier: 0
depends_on: [L10370]
created: 2026-10-28T12:03:20Z
updated: 2026-10-28T12:23:08Z
---

# Fixed quarter companions can amplify full depth without bound

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L10371_quarter_companion_depth_amplification/_proof|_proof]]: Exact valuations separate the pole at minus one from the cycle center at minus five.

***

**Standing.** Author-recorded proof, tier 0. The counterexample is to a
uniform initial full-envelope bound for one prescribed affine companion.
It is not a counterexample to L528 or to eventual H2 transfer.

**Argument.** [The proof](_proof.md) uses complete convergent originals,
an exact binary valuation, and the two distinct companion centers.

**Dependency role.** [[theory/g2_divergence/pole_excursions/L10370_unbounded_first_trade_delay/_index|L10370 supplies the ordinary positive family, all prior floors, and its paid centered companion]].

## How to verify

Read the proof and run
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/source_surgery/evidence/_index|the complete source, companion, and full-depth checks]].
The unbounded statement follows from the displayed valuation identity,
not from extrapolation of the finite examples.

## Roadmap

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/source_surgery/fixed_companions|The fixed-source repair still owes a profitable paid history, or certified returns under one strict completion cap]].
