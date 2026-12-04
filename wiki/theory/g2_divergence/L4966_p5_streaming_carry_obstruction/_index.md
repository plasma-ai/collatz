---
name: theory/g2_divergence/L4966_p5_streaming_carry_obstruction
title: "Unbounded exact streaming carry states"
desc: |
  L4966: Every depth word of a fixed shortcut cost has a different
  residual binary response to the common all-two continuation.
tags: []
sources: []
id: L4966
statement: |
  For a finite depth word W over {2,3}, let L=sum(d+1), O=sum(d),
  2^L z_end=3^O z_start+E, Q_W=(-E)3^(-O) mod 2^L in [0,2^L),
  and C_W=(3^O Q_W+E)/2^L. Distinct words of the same cost L have
  distinct rational responses r_W=-(C_W+4)/3^O. These are the residual
  binary streams after the first L emitted bits under the common infinite
  all-two continuation. A deterministic transducer reading one depth d
  and emitting its d+1 newly determined low-to-high seed bits, exact for
  every infinite depth continuation, needs at least a_L states after
  cost L, where a_L counts compositions of L into 3 and 4. No bounded
  state transducer of this specified kind exists. Inequality automata,
  noncausal codings and restrictions to positive infinite integer orbits
  are not covered.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:20:00Z
updated: 2026-10-27T17:34:50Z
---

# Unbounded exact streaming carry states

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4966_p5_streaming_carry_obstruction/_proof|_proof]]: L4966: A short invariant real interval separates rational tail
responses, giving an unbounded lower bound on exact streaming states.

***

**Standing.** Author-recorded, tier 0. This is a barrier for one exact
coding model, not for signed inequalities or the full incidence route.

The [proof](_proof.md) distinguishes states by a single common future.
Its rational inputs are used to test an automaton required to encode all
2-adic depth continuations. This does not turn those rational or 2-adic
orbits into positive ordinary integer orbits.

## Roadmap

The scoped obstruction is complete. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/run_scope|unbounded-carry repair retains exact recurrences but has no uniform arithmetic estimate]].
Merging different exact responses for an inequality remains possible;
this theorem does not rule it out.

**How to verify.** Read the proof and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/evidence/_index|complete finite word and common-tail checks]].
Their finite range checks the formulas; the proof supplies unboundedness.
