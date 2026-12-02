---
name: theory/g1_tower/L10444_arithmetic_ramp_source_height
title: Original-source height for arithmetic-depth unit-stretch prefixes
desc: An explicit quadratic lower bound on a fixed source bank for finite arithmetic-depth prefixes, using unbalanced Gaussian auxiliaries.
id: L10444
statement: |
  In the positive shortcut-T convention, suppose one positive integer
  2^d M-1 has a finite prefix with selected anchor depths d_i=d+ri
  for 0<=i<=k, where d,r>=1 and M is odd, and with exactly one even
  letter between every selected odd run and the next anchor. For every
  integer t>=3 with k>=13t+1,
  log2 M>(4/5)t^2+(98/5)t-1.
  More generally, no ordinary positive-integer orbit has an infinite
  tail with a fixed complete exit-to-next-anchor word and anchor depths
  d_i=d+ri, d,r>=1. The full raw carry of that word is retained.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T15:31:21Z
updated: 2026-12-02T08:13:47Z
---

# Original-source height for arithmetic-depth unit-stretch prefixes

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10444_arithmetic_ramp_source_height/_proof|_proof]]: Exact Gaussian cancellation produces a nonzero integer whose dyadic valuation forces a quadratic original-bank height.

***

The shortcut map is $T(x)=(3x+1)/2$ at odd $x$ and $T(x)=x/2$ at
even $x$. Anchor depth is $v_2(x+1)$ at the start of a maximal odd run.
In the general clause, the fixed word starts and ends with an even letter
and contains every intervening shallow run. The selected anchors need not
include all anchors within that word.

This is a restricted source-height calibration, not the general supplier
in [[theory/g1_tower/L10443_actual_ancestry_loss_consumer/_index|L10443]].
The [[theory/g1_tower/L10444_arithmetic_ramp_source_height/_proof|proof]]
rederives the needed Gaussian identities. The mechanism is already present
in [[theory/g2_divergence/L774_weighted_tschakaloff_pade/_index|L774's weighted Gaussian construction]]
and [[theory/g1_tower/L3482_unsigned_theta_value/_index|L3482's unbalanced theta calculation]];
no novelty of method is asserted. Those results are context, not premises
for the self-contained proof here.

For orbits of odd density one,
[[research/g2_divergence/growth_ceiling_l984/_index|the growth-ceiling page reads this claim at $d=r=1$ with unit stretches, the word $1\,0\,11\,0\,111\,0\cdots$]].
The irrationality of $F_q(x)$ in the proof makes the 2-adic integer with
that word irrational, so no rational number with odd denominator has it.

Standing is author-recorded, tier 0. The
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/_index|shared exact evidence]]
recomputes cancellation, primitive evaluations and finite source witnesses,
including a repeated nonunit word with raw carry 15.

## Roadmap

The restricted bound is proved at author standing. H1 does not supply the
arithmetic-depth hypothesis from its word conditions alone. The
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/irregular_sources|irregular-source tests]]
record where the tested extensions lose their height margin.
