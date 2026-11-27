---
name: theory/models_computation/weak_proper_interpretations/L5308_algebraic_normalized_state_counterexample/_proof
desc: "A bounded irrational rotation produces infinitely many normalized full-support tropical states."
tags: []
sources: []
created: 2026-10-26T16:30:00Z
updated: 2026-10-26T16:30:00Z
---

# theory/models_computation/weak_proper_interpretations/L5308_algebraic_normalized_state_counterexample/_proof

***

Let F and T be the matrices in the statement. From a row (0,g), with
0<=g<1+sqrt(2), the first coordinate after either matrix is
max(0,g-4)=0. If g<sqrt(2), multiplication by F gives second coordinate
g+1. If g>=sqrt(2), multiplication by T gives second coordinate
g-sqrt(2). In both selected cases the alternative path of weight -4
cannot win. Therefore use the deterministic rule

    read F if g<sqrt(2); otherwise read T.

The new gap is g+1 modulo 1+sqrt(2), represented in [0,1+sqrt(2)).
Starting with g=0, these gaps are all distinct: an equality at two different
times would make a nonzero integer a multiple of 1+sqrt(2), which is
irrational. The normalized rows are (-g,0) and are all distinct as well.
There are infinitely many F steps, since a tail using only T would eventually
make g negative. Their normalized rows are therefore an infinite subset.

F has full Boolean support, which is already an idempotent relation. Thus a
full-support marker and a bounded spread do not make the normalized state
set finite over Q(sqrt(2)). The same sequence has bounded row maxima; this
example is itself nonproper. It identifies the precise failure of extending
an integer finite-control argument solely by compactness of coordinate
ranges.
