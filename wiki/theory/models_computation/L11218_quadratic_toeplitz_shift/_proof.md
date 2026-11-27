---
name: theory/models_computation/L11218_quadratic_toeplitz_shift/_proof
title: "Proof: Complete source-pair shift identity"
desc: "A width-increasing q-shift preserves the exact source pair up to a scalar on the row-zero kernel."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# Proof: Complete source-pair shift identity

***

Write C(k)=k(k-1)/2 and retain

    q=2^10/3^8, r=2/3, z=2^38/3^27, rho=32/27,
    c0=-51/5, c1=(56/5)rho^5, c=2^11/3^7,
    epsilon_k=popcount(k) mod 2, E_k=sum_(i<=k) epsilon_i,
    h_k=r^E_k z^k(c0+c1 rho^k), f_k=q^C(k)h_k,
    H_j=sum_(k<j)f_k, S=sum f_k in Q_2, xi=-(35+cS)/27.

Q is a formal polynomial variable, distinct from q. The numerical dyadic-half base is q^4. With L_j=C(j)+Jj,

    R_t(lambda)=sum_j q^(tj) h_(J+t+j) lambda_j,
    mu_j=q^(-L_j)lambda_j, U=sum mu_j, V=sum mu_j H_(J+j),
    Lambda=SU-V=sum_(t>=n)q^C(J+t)R_t(lambda),
    27U xi+35U+cV=-c Lambda,

when the first n rows vanish. Every head and both original coordinates remain.

A source-exclusion contradiction is conditional on xi=M for one fixed positive ordinary
integer M (or xi=p/s for a fixed rational in the stronger conclusion).
It is not an unconditional construction of an impossible integer at every M.
A nonzero primitive pair with growing K-log2 height contradicts that same
fixed source price. Changing finite congruence lifts supplies no such argument.


For a vector lambda indexed 0,...,d and a rational kappa, define
(S lambda)_0=0 and (S lambda)_j=kappa*q^(j-1)*lambda_(j-1) for
j=1,...,d+1. Direct reindexing gives

    R_t(S lambda)=kappa*q^t*R_(t+1)(lambda),
    U(S lambda)=kappa*q^(-J)*U(lambda),
    V(S lambda)=kappa*q^(-J)*(V(lambda)+q^C(J)*R_0(lambda)),
    Lambda(S lambda)=kappa*q^(-J)*(Lambda(lambda)-q^C(J)*R_0(lambda)).

For U use L_(j+1)=L_j+j+J. For V additionally use
H_(J+j+1)=H_(J+j)+f_(J+j), and
f_(J+j)=q^(C(J)+L_j)*h_(J+j). The last identity follows from Lambda=SU-V.
The map increases the width by one; a fixed-width version needs a zero
last input coordinate. When R_0=0, both full source-pair coordinates are
multiplied by kappa*q^(-J). Shifted copies therefore supply no new image
direction. At the formal polynomial level kappa=z^(-1) gives
Pprime_j(Q)=Q^(j-1)P_(j-1)(Q). Coefficient supremum is preserved,
but Q-degree and specialization prices must still be paid.
