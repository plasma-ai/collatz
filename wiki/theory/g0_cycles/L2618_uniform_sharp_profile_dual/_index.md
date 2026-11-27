---
name: theory/g0_cycles/L2618_uniform_sharp_profile_dual
desc: Open uniform capacity certificate supplier for the summable-error unit weight on ordered profile graphs.
tags: []
sources: []
id: L2618
statement: |
  For every dyadic d and maximum L in G_d of L2614, either its
  eligible size range [Kmin,Kmax] is empty, or its sorted least-label
  filter rejects all eligible K, or its sorted sharp-cost filter rejects
  all eligible K, or there exist beta>=0 and rational p on S_L for which
  sum_(h in S_L) max(0,max_(h->v in S_L)(1-beta*w_sharp+p_h-p_v))<Kmin.
  The weight w_sharp is the rational construction of L2617.
status: open
depends_on: [L2614, L2617]
created: 2026-10-28T02:23:43Z
updated: 2026-10-28T04:46:39Z
---

# theory/g0_cycles/L2618_uniform_sharp_profile_dual

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2618_uniform_sharp_profile_dual/_proof|_proof]]: Open uniform capacity certificate supplier for the summable-error unit weight on ordered profile graphs.

***

**Standing.** Open; no verification tier is claimed.

The [argument](_proof.md) gives the exact statement, evidence and limitations.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/unit_cuts/evidence/_index|Executable evidence]] reconstructs the relevant witnesses using exact arithmetic. It awards no independent tier.

**Dependency roles.** [[theory/g0_cycles/L2614_literal_unit_profile_dual/_index|L2614 supplies the graph, eligible sizes and dual identity]]; [[theory/g0_cycles/L2617_summable_unit_weight/_index|L2617 supplies the exact rational weight and literal-unit negative-cost implication]].

## Roadmap

The exact open obligation is the uniform supplier at the remaining maxima, including the native-cycle case. The finite and positive-carry tests leave this continuation live; none establishes the universal statement.

[[theory/g0_cycles/L2621_native_dual_equivalence/_index|L2621 proves that below $4d$ native absence is exactly equivalent to a sharp $U<2$ certificate]].
Its explicit conditional multiplier does not construct a uniform potential.
The larger-maxima mixed-carry cases remain additional obligations in this
statement. Ordered transported capacities provide the distinct sufficient
supplier [[theory/g0_cycles/L2625_height_budget_ordered_exclusion/_index|L2625]],
also open.
