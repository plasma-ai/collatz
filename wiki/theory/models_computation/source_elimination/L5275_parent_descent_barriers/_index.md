---
name: theory/models_computation/source_elimination/L5275_parent_descent_barriers
title: "Fixed-horizon and monomial parent descent fail"
desc: "Actual powers of two obstruct every fixed parent horizon, and valuation recharge obstructs every proper separable monomial height."
tags: []
sources: []
id: L5275
statement: >-
  For every k>=1 there are unbounded ranks R such that P^j(R)>R for all 1<=j<=k. For k>=2 one may take R=2^i with sufficiently large i=1 mod4^(k-1); for k=1 take sufficiently large odd i. The iterates are P^j(2^i)=2+3^j*(3^(i-1)-1)/2^(2j-1). Moreover no height H(2^i*w)=a^i*w^beta with a>1 and beta>0 is nonincreasing on every P edge. For every such height the edge expansion ratio is unbounded; multiplication by a function bounded above and away from zero does not repair it.
status: proved
tier: 0
depends_on: [L5273]
created: 2026-10-27T03:40:00Z
updated: 2026-10-27T03:51:31Z
---

# Fixed-horizon and monomial parent descent fail

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5275_parent_descent_barriers/_proof|_proof]]: Actual powers of two obstruct every fixed parent horizon, and valuation recharge obstructs every proper separable monomial height.

***

The [proof](_proof.md) is author-recorded, tier 0. The universal
source-selection problem remains open; no independent tier or solution
of Collatz is claimed.

**Dependency roles.** [[theory/models_computation/source_elimination/L5273_fiber_parent_first_return/_index|L5273 supplies the parent formula and literal return costs]].

## Roadmap

The stated finite identities or scoped obstructions are proved here.
The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/even_budget_grammar|complete argument and remaining strict-improvement gap]]
explain what they supply toward the target.

## Evidence

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_minima/main.py

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/inverse_minima/_index|evidence scope]]
separates exact finite checks from the written arguments for all parameters.
