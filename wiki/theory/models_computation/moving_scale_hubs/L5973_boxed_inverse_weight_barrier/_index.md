---
name: theory/models_computation/moving_scale_hubs/L5973_boxed_inverse_weight_barrier
title: "A residue and one valuation cannot supply a boxed inverse power weight"
desc: "Entirely boxed, known bounded ordinary paths defeat every positive fixed-residue plus burst-valuation power weight."
id: "L5973"
statement: "Fix d>=1, Q=3^d, s>0 and any positive function g on pairs (residue modulo Q, nonnegative integer). Let f(x)=(x+1)^(-s)g(x mod Q,nu_3(x+1)). There are arbitrarily large ordinary 3x+1 paths n->n1->n2->v with v a power of two, all four vertices positive and at most v, and f(n)>f(v). Consequently no such f can satisfy inverse superharmonicity on every sufficiently large nonterminal path, even if paths are restricted to stay below their root."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-27T08:45:00Z
updated: 2026-10-27T09:15:07Z
---

# A residue and one valuation cannot supply a boxed inverse power weight

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5973_boxed_inverse_weight_barrier/_proof|_proof]]: Entirely boxed, known bounded ordinary paths defeat every positive fixed-residue plus burst-valuation power weight.

***

An inverse superharmonic inequality is required to dominate the sum of
positive predecessor weights on each included vertex. It therefore dominates
each individual included branch and, by iteration, every included path.
The claim refutes that requirement for the displayed weight class.

The [[research/models_computation/moving_scale_hubs/inverse_limits|inverse-count analysis]]
retains both the unrestricted and boxed witnesses. Its general small-window,
root-dependent and budget-dependent inverse suppliers remain open. The start
of this counterpath is about \(8v/9\), not a window \(n<R\ll v\).


The complete argument is in [[theory/models_computation/moving_scale_hubs/L5973_boxed_inverse_weight_barrier/_proof|the retained proof]].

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
