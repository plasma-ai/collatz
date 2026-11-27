---
name: theory/g1_tower/L10748_finite_tail_positive_guard/_proof
desc: "Complete author argument with exact source, content, parameter and scope conditions."
tags: []
sources: []
created: 2026-10-28T20:23:41Z
updated: 2026-10-28T20:23:41Z
---

# theory/g1_tower/L10748_finite_tail_positive_guard/_proof

***

Use the complete source defined in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/tail_parameters/source|the literal-prefix source and valuation formulas]].

For every k>=1 choose any integer J_k>k and set

    g_k=h_(J_k)-h_k,
    W_k=1/g_k,
    A_k(X)=W_k B_k(X).

Choose the J_k independently; they need not form a periodic or monotone
schedule. Let D_(N,a)(X)=det(A_(a+i+j)(X)), a>=1. Clear every complete
row by its least positive denominator and divide the gcd of all resulting
coefficients; denote the positive-leading primitive polynomial by P_(N,a).

The tail comparison is uniform in J_k:

    1 <= g_k/f_k <= 1/(1-2z1 q^k).

For every center k>=2 this implies

    W_(k-1)W_(k+1)/W_k^2
      >= (r/q)(1-2z1 q^(k-1))(1-2z1 q^(k+1))
      >= (r/q)(1-2z1 q)(1-2z1 q^3).

Also B_(k-1)(X)/B_k(X)>175/179 and B_(k+1)(X)/B_k(X)>=1
for X>=0. Indeed the largest relevant added deposit is c f_1<4/5,
and the base value is at least 35. Exact rational substitution gives

    (r/q)(1-2z1 q)(1-2z1 q^3)(175/179) > 41/10.

The cubic t^3-5t^2+4t-1 is positive at 41/10 and increasing for t>=4;
thus 41/10 is above the published strict-total-positivity threshold.
The leading and constant Hankel matrices are symmetric positive definite.
It follows that D has degree N, every root is negative real, and all its
coefficients are positive. Hence

    P(M)>0 for every M>=0,     ||P||_1=P(1).

This supplies the nonzero-value condition for an entire class of finite
complete-tail weights. It supplies neither source precision nor a useful
primitive norm. In particular replacing the weights is not a free local
restart. Least denominators and all specialized content still belong to P.
