---
name: theory/models_computation/recursive_capture/L5861_two_run_exceptional_strips/_proof
desc: "Exact author argument and scope for L5861."
tags: []
sources: []
created: 2026-10-28T08:30:00Z
updated: 2026-10-28T08:30:00Z
---

# theory/models_computation/recursive_capture/L5861_two_run_exceptional_strips/_proof

***

The proposed repair keeps both long runs at once:

    f_(k,l) = p o^k u o^l B,       k,l>=1.

For a candidate head with counts (k+l+alpha,k+l+beta), fix its ordered non-o
pattern, let j_i count preceding o letters, and put
K_i=4^(i-1)/3^(number of u letters through i), q=2/3. Offset equality is

    sum_i K_i q^j_i = A + D q^k + C q^(k+l),
    A=2-3^(a_B+1-alpha)2^(beta-b_B-4),
    D=3^(a_B-alpha)2^(beta-b_B-2)>0,
    C=c 2^(beta-b_B)/3^alpha>0.

The exponents are ordered, 0<=j_1<=...<=j_N<=k+l+gamma, where
gamma=alpha-(number of u letters in the head pattern).

The finite count ranges are b_B+4<=beta<=b_B+7, alpha<=beta and the strict
price inequality, with alpha>=a_B+2. Thus the number of non-o terms is bounded
independently of both k and l.

Positive-offset separation now has three scales. While the constant residual
is positive, its next exponent is effectively bounded; enumerate it. A negative
constant residual bounds k, using (D+C)q^k. A zero residual permits shifting the
remaining exponents by k; their finite lower bounds follow from positivity and
D+C. Repeat at constant D. A negative second residual bounds l; a second zero
residual gives a fully separated family with exponent blocks fixed, k+fixed,
and k+l+fixed. All ordering conditions remain explicit linear inequalities.

The latter family has the form C_0 o^(k+s) J o^(l+t) D_0. Comparing the
constant and the (3/2)^l coefficients first makes u o^l B and
J o^(l+t) D_0 a separated zero-head replacement. L5857's positive-offset
argument gives no gain in its ternary count. The first-scale monomial finish
with nonnegative deficit then cannot pay (L5853). Thus, for every fixed B,
there are effective bounds K_B,L_B such that a paying shared-companion head
requires k<=K_B or l<=L_B. This does not cover a growing suffix B, changing
companions, actual cofactor trits, or general smaller endpoints.
