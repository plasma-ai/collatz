---
name: theory/models_computation/pair_trace/L7843_top_window_moment_consumer/_proof
desc: "Complete argument and precise scope for L7843."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7843_top_window_moment_consumer/_proof

***

[[theory/models_computation/pair_trace/L7842_top_window_ancestor_concentration/_index|L7842 supplies a noncyclic endpoint with at least N^(21/25) ancestors]]
for every sufficiently large N if a divergent integer exists. Its one
summand in the proposed q-moment is at least N^(21q/25), contradicting
the upper estimate along any unbounded sequence of N.

For the renewal identity retain the entire actual image Z and every
original-source multiplicity. A noncyclic endpoint cannot be visited
both before time k and at or after time k by the same source: that
would repeat the endpoint and make it cyclic. The two source sets are
therefore disjoint and exhaustive. Their cardinalities are a_p and
ell_p respectively. This proves pi_p=a_p+ell_p, without an independence
assumption. On the r_p supported image points, Holder gives

    ell_p^q <= r_p^(q-1) sum_z m_z^q b_pz.

For q=1 this is equality; zero support contributes zero. Summing proves
both displayed incidence inequalities.

[[theory/models_computation/pair_trace/L7844_inverse_block_early_moment/_index|L7844 bounds the early q-moment]]
by 64^(q-1)(k+1)^q N^(1+(8/15)(q-1)), allowing one extra time in its
upper bound. For q=2, the exponent margin below 42/25 is 11/75;
for q=3, the margin below 63/25 is 34/75. Combine this with
(a+ell)^q<=2^(q-1)(a^q+ell^q). Any sufficiently smaller positive
margin absorbs the fixed constants and powers of log N, proving the
last assertion from the first one.

No uniform estimate of R or G_q is established. Their definition can
involve an unbounded future and is not a cycle-detection algorithm.
The selected divergent endpoint is noncyclic, which is all the
conditional contradiction requires. Cyclic endpoints need separate
first-hit guards if included in an exact renewal identity.

The sufficient condition is not asserted necessary or strictly weaker
than L529. The all-W_N q=1 variant is impossible, since pi_p>=1 and
|W_N|>=N/6-1. Positive cycles and the control-map ordinary cycles remain
possible under the divergence-only consumer.
