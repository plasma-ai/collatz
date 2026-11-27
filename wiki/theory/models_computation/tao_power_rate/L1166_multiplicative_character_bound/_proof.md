---
name: theory/models_computation/tao_power_rate/L1166_multiplicative_character_bound/_proof
title: Proof of the multiplicative character bound
desc: A primitive character linearizes on the head-scale unit subgroup; the independent tail is bounded by Parseval and the head atom concentration.
tags: []
sources: []
created: 2026-10-24T17:53:25Z
updated: 2026-10-24T17:53:25Z
---

# Proof of the multiplicative character bound

***

Use the dyadic rational Y_j in the statement, interpreted modulo any odd
modulus when necessary, and write

    Phi_N(eta,tau)=E e(-eta Y_N/3^N)exp(i tau A_N),
    e(t)=exp(2 pi i t).

Splitting after k letters gives

    Y_n=Y_k+3^k 2^(-A_k)Y'_N
       =Y_k(1+3^k w Y'_N),
    w=2^(-A_k)Y_k^(-1).

The independent suffix has the joint law of (Y_N,A_N).
Every Y_k is a unit modulo three.
Since 2k>=n, multiplication on 1+3^k Z modulo 3^n corresponds
to addition modulo 3^N. The restriction of a primitive character chi
therefore has the form

    chi(1+3^k y)=e(-c y/3^N),    3 not dividing c.

Primitivity follows from nontriviality on 1+3^(n-1)Z.
Conditional expectation over the tail gives

    E chi(Y_n)exp(i tau A_n)
       =E_head[chi(Y_k)exp(i tau A_k)Phi_N(cw,tau)].

If nu is the distribution of cw modulo 3^N, Cauchy--Schwarz bounds
the modulus by

    sum_eta nu(eta)|Phi_N(eta,tau)|
       <=sqrt(max nu * sum_eta |Phi_N(eta,tau)|^2).

For the complex measure
lambda_(N,tau)(x)=E[exp(i tau A_N)1_(Y_N=x mod 3^N)],
one has |lambda_(N,tau)(x)|<=P(Y_N=x mod 3^N). Parseval
therefore bounds the last sum by T_N. Inversion and multiplication by
c permute the units, so max nu=m_(k,N).

Modulo 3^N, terms with index greater than N vanish in
2^(A_k)Y_k. Hence

    2^(A_k)Y_k=2^(A_k-A_N)V_N mod 3^N.

The factor 2^(A_k-A_N) is independent of V_N and is a unit.
An independent random permutation cannot increase the largest atom.
This proves the second inequality and completes the claim.

## Conditional consequences and limits

If max P(V_N=y)<=C2^(-N) and T_N<=CN, the square-root bound is
exponentially small at a proportional split. Alternatively, if both
V_N and Y_N have maximum atom O(2^(-N)), then

    T_N<=3^N max_y P(Y_N=y),
    m_(k,N)T_N<=C(3/4)^N,

which also suffices. The V_N estimate alone does not imply the Y_N
estimate: the multiplier 2^(-A_N) relating them is correlated with V_N.
Nor does the trivial bound T_N<=3^N give the desired conclusion.

Sign reversal conjugates the relevant offset information and does not
affect the bound. The character calculation also works for the geometric
5-adic model with the corresponding collision quantity; it makes no
downward-drift or individual-orbit assertion.
