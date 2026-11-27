---
name: theory/models_computation/pair_trace/L7761_pointwise_factor_obstruction/_proof
desc: "An explicit weighted polynomial product leaves only two cyclotomic factors, with coefficient gain larger than the logarithmic allowance."
tags: []
sources: []
created: 2026-10-27T14:20:00Z
updated: 2026-10-27T14:44:16Z
---

# theory/models_computation/pair_trace/L7761_pointwise_factor_obstruction/_proof

***

Use the actual positive orbit $x_u=T^u(27)$. Assign edge weight one at

$$
u\in\{6,8,9,10,11,13,14,15,16,17,18,22,23,24,25,29,32,35\},
$$

weight four at $u=44$, weight nine at $u=48$, and zero elsewhere.
Every selected edge and every earlier prefix is coefficient-live. Write
$k_u=v_2(x_u+1)$, $n_u=(x_u+1)/2^{k_u}$, and
$B_u(t)=\sum_j b_j(n_u)t^j$.

Direct polynomial multiplication and the same integer orbit give

$$
\sum_u w_u(k_{u+1}-k_u)=0,\qquad
\prod_u\left(\frac{B_{u+1}(t)}{B_u(t)}\right)^{w_u}
=(1+t)(1+t^2).
\tag{1}
$$

Equation (1) is an equality of rational functions; after clearing its
polynomial denominator it is an integer polynomial identity. Its complete
finite witness is the displayed weight list and the recurrence from 27.
`wiki/research/spine_potential/fixed_source_phase_discrepancy/evidence/util/digit_blocks.py`
reconstructs that recurrence and checks the cross-multiplied identity by
ordinary coefficient convolution, without a factorization oracle.

Taking multiplicities in (1) cancels every factor except $1+t$ and
$1+t^2$, each with remaining multiplicity one. Both are cyclotomic.
Evaluating at $t=2$ also gives

$$
\prod_u(n_{u+1}/n_u)^{w_u}=15.
$$

Consequently every potential in the statement obeys

$$
\sum_u w_u\bigl(F(x_{u+1})-F(x_u)\bigr)
=a\log15+c_{1+t}+c_{1+t^2}\ge0.
\tag{2}
$$

There are 31 weighted edges, of which 22 have odd input. Define the
explicit positive rationals

$$
G=3^{22}/2^{31},\qquad
Q=\prod_u\left(\frac{u+2}{u+1}\right)^{w_u}.
$$

Clearing denominators verifies $G^2>Q^3$. The same replay performs this
integer comparison. Summing the proposed pointwise inequalities with
these weights and using (2) would require
$\log G\le\theta\log Q\le(3/2)\log Q$, a contradiction.

No unknown orbit behavior is used. The witness is confined to the first
49 edges of one fixed integer. It does not exclude an inequality which
only holds after summing consecutive blocks, since its unequal weights
cannot be obtained by nonnegative sums of aligned four-step blocks.

This proof is author-recorded. Its finite arithmetic witness is retained;
it has no external mathematical premise.
