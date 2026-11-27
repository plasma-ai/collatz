---
name: theory/g0_cycles/L2616_profile_prefix_capacity
desc: Shared-vertex exponent-prefix packing bounds every feasible coarse-cost circulation by o(d).
tags: []
sources: []
id: L2616
statement: |
  In G_d of L2614, with M=12d=3*2^t and vertices restricted to h<=L<M,
  let f be a nonnegative circulation with outgoing capacity at most one at each
  vertex, total mass T, and coarse cost sum f*w<=0. For 1<=n<=m<t and
  m+1>(8/5)n, put B(L;n,m)=sum_(s=n)^m binom(s-1,n-1)*(floor(L/2^(s+1))+1).
  Then T<=((m+1)*B(L;n,m)+n*t/2)/(m+1-(8/5)n).
  Uniformly in L<M, T/d tends to zero as dyadic d tends to infinity.
  For every dyadic d>=2^383, no eligible negative-cost simple cycle has
  maximum L>=(101/25)d.
status: proved
tier: 0
depends_on: [L2614]
created: 2026-10-28T02:23:43Z
updated: 2026-10-28T02:23:43Z
---

# theory/g0_cycles/L2616_profile_prefix_capacity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2616_profile_prefix_capacity/_proof|_proof]]: Shared-vertex exponent-prefix packing bounds every feasible coarse-cost circulation by o(d).

***

**Standing.** Author-recorded proof, tier 0. No independent review or formal verification is claimed.

The [argument](_proof.md) gives the exact statement, evidence and limitations.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/unit_cuts/evidence/_index|Executable evidence]] reconstructs the relevant witnesses using exact arithmetic. It awards no independent tier.

**Dependency roles.** [[theory/g0_cycles/L2614_literal_unit_profile_dual/_index|L2614 supplies the finite graph, coarse unit weight and shared-vertex capacity convention]].

## Roadmap

The capacity bound and its outer-threshold consequence are proved at author standing. They do not supply certificates at the remaining maxima near or below 4d. The sharp weight inherits this bound by pointwise dominance.
