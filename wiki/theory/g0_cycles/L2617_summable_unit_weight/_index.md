---
name: theory/g0_cycles/L2617_summable_unit_weight
desc: Exact rational unit logarithms retain source negativity and uniformly reject every nonnegative-carry cycle with a positive carry.
tags: []
sources: []
id: L2617
statement: |
  For every integer h>=7 the specified positive-series algorithm constructs
  a rational u(h) with log_2(3+1/h)<u(h)<log_2(3+1/h)+1/(4h^2).
  On G_d of L2614 set w_sharp(h,v)=ell(h,v)-u(h).
  A literal-unit source and aligned profile satisfying all the source-profile
  hypotheses of L2614, including Y>=H, have strictly negative sharp profile cost.
  Any simple graph cycle with carries 2^ell_i*H_(i+1)=3H_i+1+12d*k_i,
  all k_i>=0 and at least one k_i>0, has sharp cost greater than 7/24.
  If additionally max H<4d, this cost is greater than 23/24.
  Pointwise w_sharp>w_coarse; hence every coarse-cost certificate of L2614
  and the capacity bound of L2616 remain valid for the sharp cost.
status: proved
tier: 0
depends_on: [L2614, L2616]
created: 2026-10-28T02:23:43Z
updated: 2026-10-28T02:23:43Z
---

# theory/g0_cycles/L2617_summable_unit_weight

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2617_summable_unit_weight/_proof|_proof]]: Exact rational unit logarithms retain source negativity and uniformly reject every nonnegative-carry cycle with a positive carry.

***

**Standing.** Author-recorded proof, tier 0. No independent review or formal verification is claimed.

The [argument](_proof.md) gives the exact statement, evidence and limitations.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/unit_cuts/evidence/_index|Executable evidence]] reconstructs the relevant witnesses using exact arithmetic. It awards no independent tier.

**Dependency roles.** [[theory/g0_cycles/L2614_literal_unit_profile_dual/_index|L2614 supplies the graph dual and finite certificates whose charges decrease under the sharp weight]]; [[theory/g0_cycles/L2616_profile_prefix_capacity/_index|L2616 supplies the uniform capacity bound transferred by pointwise cost dominance]].

## Roadmap

The rational construction, separation and transfer are proved at author standing. The uniform sharp supplier L2618 is open, with native cycles and mixed-sign carries at the remaining maxima as its exact gap.
