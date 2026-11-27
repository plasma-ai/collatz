---
name: theory/models_computation/burst_compression/L12729_symbolic_zero_image_descent/_proof
title: "Symbolically zero original Q admits an integral degree descent \u2014 argument"
desc: "Below a quadratic cutoff, the symbolic zero-image operator factors integrally and lowers shifted degree without increasing height."
tags: []
sources: []
created: 2026-10-29T22:12:46Z
updated: 2026-10-29T22:12:46Z
---

# Symbolically zero original Q admits an integral degree descent — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the common profile conventions]].

Let S shift coordinates right, with W_(2n)=0. Regard R as the
polynomial sum_k R_k(Y)X^k over Z[Y]. The hypothesis says it vanishes
at X=(2/3)Y^a. The primitive divisor 3X-2Y^a divides it in Q(Y)[X],
and Gauss's lemma in the unique factorization domain Z[Y] makes the
quotient W integral. In coordinates,

    W_0=-R_0/(2Y^a),
    W_k=(3W_(k-1)-R_k)/(2Y^a),
    R_(2n)=3W_(2n-1).

Read these equations from the right to obtain
ord W_k>=o_(k+1): inductively the next term has order at least
a+o_(k+2)>o_(k+1), since o_k-o_(k+1)<=n<a. Thus Y^n W meets every
lower window. Reading from the left gives deg W_k<=s_k+t-a:
the previous coordinate has degree at most s_(k-1)+t-a<=s_k+t,
because s_(k-1)-s_k<=2n-1<a. Therefore

    deg(Y^n W_k)<=s_k+t-(7n+2).

The n kernel equations yield

    3 Lambda_(i-1)(W)=2Y^a Lambda_i(W), i=1,...,n,
    Lambda_0(W)=(2/3)^n Y^(an) Lambda_n(W).

Every Lambda here is a polynomial with nonnegative powers. Since
Phi(-k)<=k(k+1)/2 and max_k(s_k+Phi(-k))<=2n^2+n,

    deg Lambda_0(W)<=2n^2+n+t-a<an.

Consequently Lambda_0=0, and then all Lambda_1,...,Lambda_n vanish.
The maximum coordinate l1 norm satisfies the reverse triangle bound

    H(R)>=3H(SW)-2H(Y^aW)=H(W)=H(Y^nW).

The operator is injective on point vectors supported before the last
coordinate, so if R(q) is nonzero then W(q), and hence X(q), is nonzero.

For the complete originals, the Q shift identity is immediate. The
difference between P(SW) and tau P(W) is the final truncation coefficient,
proportional to Lambda_0(W), so it is zero. Thus
(P,Q)(SW)=tau(P,Q)(W), with tau=(2/3)q^a, and the displayed operator
annihilates both originals on specialization. This also explains why
symbolically vanishing G is a useful diagnostic but not useful original
nonvanishing.

Replacing 3 by odd b>=3 proves the stated extension; q_b=8/b^2 and
z_b=128/b^5 give the same shift identity. No dynamical distinction follows
from this factorization. The complete native-five price remains separate.

Repeated descent decreases shifted degree. Along with coordinatewise
division by 9Y-8, it can normalize a cheap row to have a nonzero point
and nonzero symbolic G, without increasing H or the nonnegative cutoff.
L12730 shows that even both normalized properties together do not force
nonzero complete originals. A quantitative section modulo specialization
is still missing.
