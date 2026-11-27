---
name: theory/models_computation/moving_scale_hubs/L5448_quantified_record_transfer
title: "Record transfer preserves fixed power savings and scale quantifiers"
desc: "A positive power gap gives a polynomial record bound with the same scale quantifier; a critical little-o bound has no supplied polynomial rate."
id: "L5448"
statement: "Let theta=21/32, kappa>=1, and let S(R) be either N(R,ceil(R^kappa)) or the supremum over integers v>=ceil(R^kappa) of the number of distinct starts 1<=n<R eventually visiting v. If S(R)<=C R^rho for fixed 0<=rho<theta on cofinal dyadic R, then M*(x)<=C_prime x^(kappa theta/(theta-rho)) on cofinal x; an eventual hypothesis gives an eventual conclusion. Conversely, M*(x)<=A x^lambda cofinally (respectively eventually) implies S(R)=0 cofinally (respectively eventually) for every kappa>max(1,lambda). Thus existence of some such fixed-power-saving polynomial-height estimate is equivalent to existence of a polynomial record bound with the same quantifier, allowing parameters to change."
status: "proved"
tier: 0
depends_on: ["L5432", "L5440"]
created: 2026-10-27T08:45:00Z
updated: 2026-10-27T09:15:07Z
---

# Record transfer preserves fixed power savings and scale quantifiers

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5448_quantified_record_transfer/_proof|_proof]]: A positive power gap gives a polynomial record bound with the same scale quantifier; a critical little-o bound has no supplied polynomial rate.

***

Here \(M(n)=\sup_{t\ge0}T^t(n)\), possibly infinite, and
\(M^*(x)=\max_{1\le n\le x}M(n)\) for \(x\ge1\).
Cofinal means an unbounded sequence of scales with constants fixed along
that sequence. Eventual means every sufficiently large scale.

**Dependency roles.** [[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|The uniform boxed floor]]
provides the exponent and root dependence, and
[[theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer/_index|the early fertile-root construction]]
puts that root before the high crossing.

The [[research/models_computation/moving_scale_hubs/maximal_potential|complete maximal sketch]]
uses the distinction: cofinal \(o(R^\theta)\) proves boundedness, but the
transfer here supplies no fixed polynomial record rate from that critical
little-o assumption. The converse concerns high hubs with a small source
window; it does not estimate the diagonal count \(E(a)\).


The complete argument is in [[theory/models_computation/moving_scale_hubs/L5448_quantified_record_transfer/_proof|the retained proof]].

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
