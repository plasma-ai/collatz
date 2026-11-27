---
name: theory/models_computation/moving_scale_hubs/L5972_short_cell_maximal_barrier
title: "Short contracting cells do not imply the complete maximal bound"
desc: "An explicit positive integer map retains each prescribed finite parity depth and cell contraction but has a positive-density unbounded spine."
id: "L5972"
statement: "For every fixed m>=4 there is a positive integer map G_m with even branch n/2, odd branch at most (3n+1)/2, indegree at most two, the same first m parity bits as 3x+1 at every input, and the L5443 stopped quarter-potential cell bounds for every length b<=m, yet N_G(R,R^3)>=floor(R/2^m)-1 for R>=2^m. For the L5444 schedule applied to G_m, its complete maximum excess is not o(R^(159/100)), and hence not o(R^(45/32)). Thus these local and generic properties alone do not imply either maximal estimate."
status: "proved"
tier: 0
depends_on: ["L5443", "L5444"]
created: 2026-10-27T08:45:00Z
updated: 2026-10-27T09:15:07Z
---

# Short contracting cells do not imply the complete maximal bound

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5972_short_cell_maximal_barrier/_proof|_proof]]: An explicit positive integer map retains each prescribed finite parity depth and cell contraction but has a positive-density unbounded spine.

***

This is a counterexample to a specified implication between hypotheses, not
to the Collatz conjecture or the actual-map maximal estimate.

**Dependency roles.** The proof uses the virtual-word coupling of
[[theory/models_computation/moving_scale_hubs/L5443_arithmetic_cell_contraction/_index|the cell lemma]]
and the source/stopping conventions of
[[theory/models_computation/moving_scale_hubs/L5444_adaptive_residual_consumer/_index|the adaptive schedule]].
It does not assume that schedule's global upper supplier.

The [[research/models_computation/moving_scale_hubs/local_controls|control analysis]]
identifies what is lost: full-depth parity coding and the literal modulo-3
odd-image progression. An upper proof using those additional actual-map
facts is outside this obstruction's hypotheses.


The complete argument is in [[theory/models_computation/moving_scale_hubs/L5972_short_cell_maximal_barrier/_proof|the retained proof]].

## How to verify

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]]
reconstructs the declared finite witnesses and exact enclosures. Run:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --maximal-only
~~~

The infinite implication is a prose argument. Finite tests establish no
asymptotic upper estimate.

## Roadmap

Author-recorded at tier 0; no independent verification or proof of boundedness
is claimed. The associated upper suppliers remain open.
