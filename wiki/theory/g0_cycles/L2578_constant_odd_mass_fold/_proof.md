---
name: theory/g0_cycles/L2578_constant_odd_mass_fold/_proof
desc: "Weighted source rows, common odd mass, literal closure and all-prime conductor transfer."
tags: []
sources: []
created: 2026-10-28T14:14:46Z
updated: 2026-10-28T14:14:46Z
---

# theory/g0_cycles/L2578_constant_odd_mass_fold/_proof

***

This proves [[theory/g0_cycles/L2578_constant_odd_mass_fold/_index|the constant odd-mass fold]]. The conductor is the common reduced odd denominator of the rational phases.

Let the source have
`K=n*t`, `A=n*a`, n>1. Set S(0)=0, S(i+1)-S(i)=e_i and extend
by S(i+K)=S(i)+A. Put

    h_(i,j)=S(i+j*t)-S(i)-j*a,       0<=j<n,
    q_i=sum_j 2^h_(i,j),
    u_i=sum_j 2^h_(i,j)*x_(i+j*t),  z_i=u_i/q_i.

Define the odd part Q_i of the positive dyadic number q_i by
`q_i=Q_i*2^r_i`, Q_i a positive odd integer. The exact source equations give

    h_(i+1,j)-h_(i,j)=e_(i+j*t)-e_i,
    2^e_i*u_(i+1)=3*u_i+b*q_i,
    2^e_i*(q_(i+1)/q_i)*z_(i+1)=3*z_i+b.               (F)

Also `h_(i,n)=0`, and shifting i by t cyclically permutes the n terms and
multiplies u_i and q_i by the same `2^(-h_(i,1))`. Thus `z_(i+t)=z_i`.

For positive source values, (F) is a literal single odd-step equation at
every phase **if and only if all Q_i agree**. Indeed a nonzero target point
forces `q_(i+1)/q_i` to be a power of two. Conversely, when Q_i=Q,

    v_i=e_i+r_(i+1)-r_i

is an integer, and `2^v_i` is the positive weighted mean of the numbers
`2^e_(i+j*t)`, with weights `2^h_(i,j)/q_i`. Every number being averaged is
at least two, hence v_i>=1. The seam identity for q gives `sum_(i<t)v_i=a`.
All target edges and closure now follow from (F), rather than from a seed
or denominator computation alone.

If the source conductor is Q_w, every z_i belongs to
`(Q*Q_w)^(-1) Z[1/2]`. Literal closure also makes its denominator divide
`d=2^a-3^t`. Therefore

    Q_target | gcd(|d|, Q*Q_w).

In particular `gcd(Q,d)=1` gives `Q_target | Q_w`, with all prime powers.
For an ordinary positive unit source, the target is positive and ordinary.
It is nontrivial: its points are positive weighted averages of source points
all exceeding one (also a<2t). Its primitive odd period is at most t<K.
This is strict rank descent against the original primitive source. No repetition is used to manufacture rank.

The positivity assumption prevents cancellation of a target value in the necessity argument. The statement does not say that arbitrary ordinary sources have constant odd mass.
