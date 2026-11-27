---
name: theory/g1_tower/L11756_binary_trace_normality_counterexample/_refutation
desc: "A primitive trace decimation has singular binary diagonal border but nonsingular rational contact diagonal."
tags: []
sources: []
created: 2026-10-29T13:35:00Z
updated: 2026-10-29T13:35:00Z
---

# theory/g1_tower/L11756_binary_trace_normality_counterexample/_refutation

***

Set c=127 and beta=x^3+x^2+x, represented by14 in the indicated field.
Take tau=0 and

    q_j=Tr(beta alpha^(127+j)),  0<=j<=127.

There are 62 nonzero entries. Exact field arithmetic gives

    sum_j q_j alpha^(-j)=beta,    sum_j q_j=0,
    Tr(beta alpha^(127+j))+q_j=tau.

The first identity identifies the trace term in every bordered row;
the last identity includes the single flipped diagonal entry. Thus
(q,tau) is a nonzero binary kernel vector. The retained evidence checks
these identities directly as well as the full129-square matrix rank.
x is primitive for the displayed modulus, and gcd(7,255)=1 makes x^7
primitive too. Its order can also be checked by the prime divisors3,5,17
of255.

For clarity, the reduction to a small system is exact. In characteristic
two let

    P(beta)=sum_(m=c)^(T-1) Tr(beta alpha^m) alpha^(-m),
    S_0=sum_(j=0)^c alpha^(-j),
    s_1=sum_(m=c)^(T-1) alpha^m.

Every binary kernel vector is uniquely determined by(beta,tau) through
q_j=tau+Tr(beta alpha^(c+j)). The remaining equations are

    beta+alpha^c P(beta)=tau S_0,    Tr(s_1 beta)=0.

Expanding the trace gives a linearized polynomial. Its coefficient for
beta is c+1=0, and the coefficient for beta^(2^l), l>=1, is
sum_(m=c)^(T-1) alpha^((2^l-1)m). Thus the system has dimension2k+1.
In the example its rank is6 of 9, with independent kernel beta values
14,83,161 and tau=0. The full border therefore has nullity 3.

Over the integers, replace each of the first c+1 border rows R_i by
-2R_i+L, where L is the last row. The resulting block matrix has the
rational diagonal A_c and last diagonal entry -2. Hence

    det A_c=(-2)^c det B_c.

The explicit determinant has valuation 131 and is nonzero. Binary
singularity detects only additional powers of two; it does not force
rational singularity. For the exponent-one source at this same k the
valuation is127. These different sources are used only to test the
universal auxiliary assertion, not exchanged during a pullback.
