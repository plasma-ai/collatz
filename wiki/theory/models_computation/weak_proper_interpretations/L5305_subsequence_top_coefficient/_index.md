---
name: theory/models_computation/weak_proper_interpretations/L5305_subsequence_top_coefficient
desc: "Every weak subsequence potential has a nonpositive top pure-t coefficient."
tags: []
sources: []
id: L5305
statement: |
  For every integer d >= 1, let P(w)=c_empty+sum_{1<=|p|<=d} c_p N_p(w) over {f,t,0,1,2}, with arbitrary real coefficients. If P is nonincreasing at every canonical occurrence of the eleven rules specified in L5300, then c_(t^d) <= 0. In particular no homogeneous positive-degree subsequence potential, with an optional constant term, is uniformly proper on binary words.
status: proved
tier: 0
depends_on: ["L5300"]
created: 2026-10-26T16:30:00Z
updated: 2026-10-26T19:30:38Z
---

# theory/models_computation/weak_proper_interpretations/L5305_subsequence_top_coefficient

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5305_subsequence_top_coefficient/_proof|_proof]]: Leading contextual inequalities and a telescoping beta integral bound the top pure-t coefficient.

***

## Scope and dependency roles

[[theory/models_computation/weak_proper_interpretations/L5300_weak_properness_consumer/_index|L5300 specifies the contextual rules]]. The bound concerns
the coefficient of t^d at the chosen total degree d. It does not permit deleting
mixed degree-d terms when that particular coefficient is zero.

## Standing

Author-recorded, tier 0. The [proof](_proof.md) uses four leading inequalities
and an integral of the t2 carry inequality. No computer output or unrefereed
external theorem is a premise.

## How to verify

Expand scattered subsequences across the prefix, local rule, and suffix,
then check the beta-integral telescoping in the proof.

## Roadmap

The stated top-coefficient result has no remaining mathematical gap. The
[[theory/models_computation/weak_proper_interpretations/L5309_all_degree_subsequence_collapse/_index|all-degree collapse theorem]]
additionally removes every mixed top-degree coefficient and excludes all
inhomogeneous finite degrees. That stronger result has its own argument;
the proof here establishes only the displayed top-coefficient bound.
