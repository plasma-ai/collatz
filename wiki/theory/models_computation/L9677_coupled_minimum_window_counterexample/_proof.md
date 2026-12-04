---
name: theory/models_computation/L9677_coupled_minimum_window_counterexample/_proof
desc: "A complete positive source retains one ordinary candidate through every eligible short mixed window and every proper height cap."
tags: []
sources: []
created: 2026-10-29T07:08:00Z
updated: 2026-10-29T07:08:00Z
---

# theory/models_computation/L9677_coupled_minimum_window_counterexample/_proof

***

This is the author-recorded proof of [[theory/models_computation/L9677_coupled_minimum_window_counterexample/_index|L9677]].

## Complete coupled input

The full word is held at
`wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/evidence/assets/coupled_4255.json`.
It uses the actual first seventeen odd forward steps from 4255 and
seventeen actual odd predecessors, placed at the end in forward order.
The remaining 272 letters interpolate the required counts of ones and
twos. The asset retains the full input and the interpolation parameters.
No separate realizers or freely chosen CRT residues enter the check.

A mixed window uses its actual equations
2^E x_f=3^f x_0+c_f and 3^b x_(-b)=2^H x_0-c_b. Its least odd
representative r in [1,2^(E+1)3^b) solves
r=(2^E-c_f)3^(-f) modulo 2^(E+1) and
r=c_b2^(-H) modulo 3^b. Empty windows have zero weight and offset.

Original numerator recurrence gives x_0 approximately 3465.80791961038,
all block quotients at least approximately 108.3377474878, and the
exact strict inequalities x_0>3, x_0<4255, q_s>1. Exact cyclic power
comparisons give the unique record and minimum. The record cap U has
least larger power of two theta=131072.

The checker enumerates every pair in the finite triangle f+b<=17,
forms its actual affine offsets, and verifies both congruences defining
its odd representative. Every one of the 92 pairs meeting the modulus
threshold has representative 4255. The ordinary forward and backward
segments are separately checked by integer division and oddness.
Every valid lower cap on x_0 is at most x_0<4255, so none can exclude
this candidate by the lower-end test alone.

## Why all proper height transports can retain a candidate

For any positive source with unique record zero, each proper forward
prefix has multiplier lambda_j>1: consecutive records are first
contraction endpoints, and there is no other record. If F_j is that
forward affine map and n is in [x_0,U], positivity of the offset gives

    F_j(n)>n,   F_j(n)<=F_j(U),   0<j<K.

For a backward map G_j(t)=a_j t-b_j, the record condition gives a_j>1.
Since x_0 is the actual minimum,

    G_j(n)-n=(a_j-1)(n-x_0)+G_j(x_0)-x_0 >= 0,
    G_j(n)<=G_j(U).

Thus the entire interval [x_0,U] survives these real height tests, with
all windows sharing the same candidate. The finite checker verifies every
proper window at n=4255. The actual forward integer itinerary first
disagrees at edge 19: it reaches 18431, whose exponent is one, while
the word prescribes two. The complete real affine return is about
4254.19366917451, not 4255. These facts expose the missing integer
compatibility; they do not assert a surviving closed integer candidate.

## Longer actual windows repair the finite instance

The forward-twenty/backward-eight formula gives the literal vector

    -3900975x_20-1964x_298-31922495x_0+43119260x_1.

Direct source evaluation proves its image lies in (-2,0), approximately
-1.500000000112, and verifies the stated mass, height and support.
The repeated block (1,2)^5 at index 18 supplies the smaller cost
173156 vector displayed in
[[theory/models_computation/L9675_expanding_repeat_literal_residual/_index|L9675's complete-source example]].
These are finite repairs, not universal cost estimates.

The conclusion refutes the short-window-or-small-quotient dichotomy on
its rational positive-source domain. It also refutes the claim that
coupling every proper real height cap must reject every ordinary candidate.
It does not refute the ordinary-source supplier or arbitrary growing
windows, and supplies no reason a closed ordinary source must disappear.
