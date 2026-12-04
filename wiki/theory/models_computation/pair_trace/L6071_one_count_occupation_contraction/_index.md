---
name: theory/models_computation/pair_trace/L6071_one_count_occupation_contraction
desc: "An exact all-length offset law has positive deep one-count increments at s=3/2."
tags: []
sources: []
id: L6071
statement: |
  For s=3/2 let z=2^(-s), rho=3^s/(2^s-1), and let mu_P
  be the all-length normalized-carry law of L6070. For every
  P>=1 and integer 1<=B<3^P one has
  rho*mu_(P+1)({1,...,B})<=mu_P({1,...,B}).
status: refuted
tier: 0
depends_on: [L6070]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:39:02Z
---

# theory/models_computation/pair_trace/L6071_one_count_occupation_contraction

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6071_one_count_occupation_contraction/_refutation|_refutation]]: The exact P=3, B=5 witness refutes the statement, with every geometric gap length included.

[[theory/models_computation/pair_trace/L6071_one_count_occupation_contraction/evidence/_index|evidence/]]: Exact quadratic-field probabilities and the all-length one-count counterexample.

***

At P=3,B=5 the left/right ratio is approximately 1.00451432178;
at B=10 it is approximately 1.34425179403. Both counts are already
deep. This is not a shallow-to-deep transition or a depth truncation.
The [refutation](_refutation.md) gives the exact probabilities and
their finite all-length evaluation.

**Dependency role.** [[theory/models_computation/pair_trace/L6070_deep_occupation_split/_index|L6070 identifies this law with the exact positive deep occupation sum]].
The witness refutes only monotone one-count contraction. It does not
refute a cumulative or bounded-block renewal estimate, nor the
all-start JOIN target.

## Verification

Author-recorded, tier 0. The [exact checker](evidence/_index.md)
constructs the probabilities in Q(sqrt(2)) and verifies the strict
inequality without floating-point signs. For count P, the gap weights
are summed exactly modulo the order 2*3^(P-1) of 2 modulo 3^P:
the weight for e modulo that order is (1-z)z^e/(1-z^order).
Thus this finite computation includes every nonnegative gap length.
Independent direct chronological carry composition on finite gap
products checks the recurrence with the omitted mass retained.

## Roadmap

Allow positive increments and bound the whole tail
sum_(P>floor(log_3 B))rho^P mu_P([1,B]) uniformly in B.
Fixed-B finiteness is already known and supplies no such uniformity.
Any renewal price must retain the complete entry correction and the
original-27 head (t,O_t,x_t)=(45,33,4616). No renewal bound is
constructed here.
