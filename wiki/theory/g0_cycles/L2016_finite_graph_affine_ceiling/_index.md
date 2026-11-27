---
name: theory/g0_cycles/L2016_finite_graph_affine_ceiling
desc: "A finite graph admits an affine upper envelope exactly when every directed cycle has gain below one."
tags: []
sources: []
id: L2016
statement: |
  Let a finite directed graph have positive real edge parameters mu_e,b_e
  and edge maps z -> mu_e*z+b_e. A finite nonnegative vector P on its
  vertices satisfying P_v>=mu_e*P_u+b_e for every edge e:u->v exists
  if and only if every directed cycle has product of gains strictly
  less than one. Such a vector bounds every positive periodic lift along
  any closed walk, phase by phase. For rational edge parameters a rational
  vector P can be chosen. The condition is vacuous on a graph with no cycles.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T15:20:05Z
---

# theory/g0_cycles/L2016_finite_graph_affine_ceiling

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2016_finite_graph_affine_ceiling/_proof|_proof]]: Cycle gains give a strict weighted contraction; scaling its weights absorbs the affine constants.

***

The [proof](_proof.md) applies to the sum maps
$z'=(3z+1)/2^\alpha$ on a finite exact difference graph. It does not
assert that the graph is finite or that its cycles contract.

**Standing.** Author-recorded, tier 0. A two-vertex rational certificate
and a finite mixed-gain countercontrol are checked by the
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/evidence/_index|exact graph evidence]].

## Roadmap

The criterion is proved at author standing. Its use in cycle exclusion
still requires graph finiteness, the contraction premise, and an
arithmetic exclusion below the resulting ceiling. The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/graph_controls|mixed-gain family]]
shows why graph finiteness alone is insufficient.
