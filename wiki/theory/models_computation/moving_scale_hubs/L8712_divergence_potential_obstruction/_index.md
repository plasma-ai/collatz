---
name: theory/models_computation/moving_scale_hubs/L8712_divergence_potential_obstruction
title: "Finite obstruction to residue-height divergence potentials"
desc: "Exact rational source witnesses rule out continuous height interpolation at modulus nine, even when constraints are restricted to escaping sources."
id: L8712
statement: "For each pair (c,L) in {(1,16),(1,32),(-1,16)}, let T_c be the ternary shortcut map, let A range over {256,512,1024,2048,4096}, and put k_A(n)=1[2n>=A]+1[4n>=3A+c,n congruent c mod3]. There is no array of real knot values z_(r,j), r=0,...,8, j=0,...,L, independent of A, whose continuous piecewise-linear interpolants F_r on knots j/L satisfy 2k_A(n)-1 <= F_(n mod9)(n/A) - sum_(0<u<A:T_c(u)=n) F_(u mod9)(u/A) for every source 1<=n<A whose first value at least A exists. No sign restriction on the knot values is imposed."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T22:27:07Z
updated: 2026-10-27T22:27:07Z
---

# Finite obstruction to residue-height divergence potentials

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L8712_divergence_potential_obstruction/_proof|_proof]]: Positive rational weights cancel every interpolation knot and leave a negative right side on actual escaping integer sources.

***

The [proof](_proof.md) uses positive rational combinations of actual integer
constraints. Every knot coefficient cancels, while the right side is strictly
negative. All selected sources really escape their stated cutoffs.

**Standing.** Author-recorded, tier 0, with exact executable certificates.
There is no independent review. The statement concerns these finite systems
and this fixed family of interpolants, not all possible potentials.

## How to verify

Read the [certificate argument](_proof.md), then from the repository root run:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --scale-only
~~~

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]]
reads every rational witness from `assets/exit_divergence_certificates.json`,
reconstructs the integer rows and interpolation coefficients, and checks escape
status and the contradiction without a solver.

## Roadmap

The finite obstruction has no remaining author-proof gap. It does not settle
[[theory/models_computation/moving_scale_hubs/L8711_reinforced_return_bound/_index|the complete joint return-cost bound]].
The [[research/models_computation/moving_scale_hubs/exit_returns|repair analysis]]
retains actual return components, source masses and absorption rather than
assuming that reinforcement can be bounded separately by these potentials.
