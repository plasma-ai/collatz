---
name: theory/g2_divergence/pole_excursions/L4608_formal_and_postburst_selection_obstructions
title: Exact pole returns do not supply formal or post-burst depth selection
desc: Exact pole returns do not supply formal or post-burst depth selection.
tags: []
sources: []
id: L4608
statement: 'For the ternary shortcut map and P(x)=(17x-15)/32, there exist infinite

  compatible binary tapes with y=P(x), cofinal exact pole returns, input H2,

  finite output envelopes D_y(t) tending to infinity, and a growing subsequence

  of common homogeneous multipliers. No infinite ordinary realization or

  finite real completion is asserted. Separately, for every r>=2 there are

  arbitrarily large positive ordinary sources n with 0<m=P(n)<n, an originally

  paid input history, and a first post-burst cut q with d_n(q)=4, D_n(q)=12,

  but D_m(q)>=18r-158. Thus this cut has no uniform output-depth bound even

  while remaining globally pd.'
status: proved
tier: 0
depends_on:
- L4600
- L4604
- L4605
- L4606
created: 2026-10-27T00:38:47Z
updated: 2026-10-27T00:38:47Z
---

# Exact pole returns do not supply formal or post-burst depth selection

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4608_formal_and_postburst_selection_obstructions/_proof|_proof]]: Exact argument and scope of L4608.

***

**Statement.** For the ternary shortcut map and P(x)=(17x-15)/32, there exist infinite
compatible binary tapes with y=P(x), cofinal exact pole returns, input H2,
finite output envelopes D_y(t) tending to infinity, and a growing subsequence
of common homogeneous multipliers. No infinite ordinary realization or
finite real completion is asserted. Separately, for every r>=2 there are
arbitrarily large positive ordinary sources n with 0<m=P(n)<n, an originally
paid input history, and a first post-burst cut q with d_n(q)=4, D_n(q)=12,
but D_m(q)>=18r-158. Thus this cut has no uniform output-depth bound even
while remaining globally pd.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No
independent verification or Lean warrant is claimed. The
[argument](_proof.md) gives the hypotheses, proof and limitations.

**Dependency roles.** [[theory/g2_divergence/pole_excursions/L4600_guarded_pole_returns/_index|L4600 supplies the guarded fixed return]]; [[theory/g2_divergence/pole_excursions/L4604_controlled_carry_return/_index|L4604 supplies the canonical carry closure]]; [[theory/g2_divergence/pole_excursions/L4605_closed_excursion_depth_obstruction/_index|L4605 supplies the all-parameter excursions and terminal completion]]; [[theory/g2_divergence/pole_excursions/L4606_sharp_three_gap_ratio/_index|L4606 supplies the all-slope three-state comparison]].

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned/_index|The source-conditioned selection sketch]]
states the actual-source coverage gap that remains toward L528.

## Roadmap

The stated proposition is complete at author standing. It does not
supply cofinal certificates on an arbitrary divergent H2 source.

## How to verify

Read the argument. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned/evidence/_index|shared evidence page]]
states the finite checks and their limitations.
