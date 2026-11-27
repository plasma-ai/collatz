---
name: theory/spine_potential/paid_excursion/L11423_paid_pade_source_elimination/_proof
title: "L11423: Proof"
desc: "Complete integer source divisibility and a Pad\u00e9 cofactor identity isolate a nonzero direction, with normalized approximation order."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L11423: Proof

***

Fix coprime integers p>q>=2 and a finite integer trajectory
qZ_(n+1)=pZ_n+a_n, with 0<=a_n<=A and A>0. Write rho=p/q,
beta=q/p and B=A/(p-q). For nonzero c=(c_0,...,c_K), put

    R_i=sum_j c_j a_(i+j),   S_i=sum_j c_j Z_(i+j).

Every row refers to the original trajectory. Direct substitution gives
qS_(i+1)=pS_i+R_i. If R_i=0 for 0<=i<h, then q^h S_h=p^h S_0.
Both state sums are integers and gcd(p,q)=1, so q^h divides S_0.
The terminal sum includes Z_(h+K); no terminal term is dropped.

Iteration of the scalar trajectory gives

    |Z_j| <= rho^j |Z_0|+B(rho^j-1).

Therefore, for M=||c||_infinity and K>=1,

    |S_0| < (K+1)M(|Z_0|+B)rho^K.

A relation with S_0!=0 and this upper price below q^h is impossible.
For binary native carries a_n=(p-q)e_n, B=1 is valid. A full alphabet
needs its actual A; B=1 is not valid for arbitrary carries.

Let E(z)=sum a_n z^n be any continuation of the paid finite carry word,
ct(z)=z^K c(1/z), and P=(E ct mod z^K). The row equations say
E ct-P is divisible by z^(K+h). Define

    N=sum_j c_j p^j q^(K-j),
    Q=p^(K-1)P(q/p).

These are integers. Expanding each Z_j in terms of the original Z_0
and its first j carries, and collecting the coefficients, gives

    q^K S_0=Z_0 N+Q.                                      (1)

For two such relations with common h,K, put
Delta=P_1 ct_2-P_2 ct_1. The common product E ct_1 ct_2 cancels,
so Delta=z^(K+h)D for an integer polynomial D. Since deg P_i<K and
deg ct_i<=K, deg D<=K-h-1. For K>=h+1, evaluation of (1) gives

    p^(K-h-1)D(q/p)=s_1 N_2-s_2 N_1,
    s_i=S_0(c_i)/q^h.                                    (2)

Indeed ct_i(beta)=N_i/p^K and P_i(beta)=Q_i/p^(K-1), so
Delta(beta)=q^(K+h)(s_1N_2-s_2N_1)/p^(2K-1). This proves (2),
including its sign. If both complete prices are below q^h, then s_1=s_2=0
and D(beta)=0. Conversely D(beta)!=0 guarantees a nonzero source value
for at least one relation, whose full price must then be at least q^h.

If a nonzero integer D vanishes at q/p, its lowest nonzero coefficient
is divisible by q: divide out its initial power of z and clear p to
reduce the evaluation equation modulo q. Its leading coefficient is
divisible by p. Thus ||D||_infinity<q implies that D(beta)=0 only when
D is the zero polynomial (the bound <p also suffices by the leading term).

When Delta=0 the two Padé forms represent the same rational function.
The approximation order needs its boundary correction. If r=ord_0(ct),
then P is also divisible by z^r and division gives

    E-(P/z^r)/(ct/z^r)=O(z^(K+h-r)).

The denominator after division has nonzero constant term. The corrected
order is K+h-r, not necessarily K+h. At h2,K4, word00010110 and
c_1=(1,0,0,0,0), c_2=(0,1,0,0,0), both P are zero and D=0,
but E first differs from the common zero rational function at degree3.
The word is admitted at Z_0=4111872, original m=8223739, and the
retained evidence replays every digit. No eventual recurrence or native
exclusion follows without an additional propagation or price argument.
