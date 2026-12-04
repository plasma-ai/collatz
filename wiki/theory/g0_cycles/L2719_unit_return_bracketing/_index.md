---
name: theory/g0_cycles/L2719_unit_return_bracketing
desc: "Ordinary unit return defects can straddle zero at consecutive integer entrances without any fixed point."
tags: []
sources: []
id: L2719
statement: |
  Let alpha be a positive cyclic word with t entries and sum a, with
  3^t<2^a<4^t. Let H be nonconstant and nonnegative with
  alpha_i+H_(i+1)-H_i>=1. Suppose positive integers S_i satisfy
  2^alpha_i*S_(i+1)=3*S_i+1+2^H_i. Define the partial unit return by
  R_(i+1)=(3*R_i+2^v2(R_i))/2^alpha_i, requiring positive integral
  states, 0<R_i<S_i and v2(R_i)<=H_i at every phase, including the
  endpoint. If consecutive integer entrances x,x+1 both survive with
  R_t(x)>x and R_t(x+1)<x+1, this partial return has a fixed point.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T06:56:07Z
updated: 2026-10-28T07:03:39Z
---

# theory/g0_cycles/L2719_unit_return_bracketing

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2719_unit_return_bracketing/_refutation|_refutation]]: Ordinary unit return defects can straddle zero at consecutive integer entrances without any fixed point.

***

The [refutation](_refutation.md) gives the exact counterexample and its
scope. This does not refute the complete ordinary-unit half-target implication.

**Standing.** Author-recorded refuted, tier 0; no independent verification.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/paired_selection/evidence/_index|shared executable evidence]]
reconstructs the input and checks the stated finite obligations. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/paired_selection/_index|paired selection argument]] explains
which proposed step fails and which source-conditioned selection remains open.

## Roadmap

The stated claim has no remaining obligation at author standing. The
ordinary-source legal selection problem remains open at its exact scope.
