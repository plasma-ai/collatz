---
name: theory/models_computation/growing_burst_arithmetic/L8173_small_twisted_height_full_rank_example/_proof
desc: "Two independent small points at one small twisting parameter; complete author proof and scope."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T16:31:59Z
---

# theory/models_computation/growing_burst_arithmetic/L8173_small_twisted_height_full_rank_example/_proof


For rational points define the twisted height by

\[
H_Q(z)=\prod_v\max_i\bigl(|L_{iv}(z)|_v Q^{-c_{iv}}\bigr).
\]

The weight sums at every place are zero and the sum of the local maxima
is 1/2. Both local form matrices have determinant one. Any nonzero
2 by 2 determinant selected from their combined rows is 1 or -1, so
the joint determinant height is one as well.

At infinity the maximum for both stated points is one. At every finite
prime other than two it is also one. At two, for z_+=(1,1), the two
weighted values are (1/2)sqrt(2) and 1/sqrt(2); for z_-=(1,-1), they
are zero and 1/sqrt(2). Thus both heights equal 2^{-1/2}, strictly less
than 2^{-1/4}. Their determinant is -2, so they cannot share a proper
rational subspace. The small-parameter cutoff 2^{1/delta} at delta=1/4
is 16, strictly above Q=2.

The relevance is the literal single-space quantifier in Evertse--Ferretti,
Theorem 2.2 and Proposition 4.4. The
[[../library/evertse_ferretti_2013_quantitative_subspace/_index|source record]]
distinguishes that printed wording, the finite-union reading of the proof,
and the elementary replacement used in the research sketch. This example
is an author-recorded mathematical qualification, not a published erratum
or a refutation of their large-parameter theorem.
