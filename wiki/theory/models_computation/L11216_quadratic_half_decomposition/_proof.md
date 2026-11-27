---
name: theory/models_computation/L11216_quadratic_half_decomposition/_proof
title: "Proof: Exact halves of the complete quadratic source"
desc: "The complete quadratic source splits into a tape-free part and a precisely retained automatic correction."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# Proof: Exact halves of the complete quadratic source

***

Let epsilon_k=popcount(k) mod 2, E_k=sum_(i<=k)epsilon_i, and
C(k)=k(k-1)/2. Put q=2^10/3^8, r=2/3, z0=2^38/3^27,
z1=(32/27)z0, c0=-51/5 and c1=(56/5)(32/27)^5. Define
S=sum_k q^C(k)r^E_k(c0*z0^k+c1*z1^k) in Q_2.
Since epsilon_(2m)+epsilon_(2m+1)=1,
E_(2m)=m+epsilon_m and E_(2m+1)=m+1. Also
C(2m)=4C(m)+m and C(2m+1)=4C(m)+3m. Hence, with Q0=q^4,
P_Q0(Y)=sum_m Q0^C(m)Y^m and y_i=q*r*z_i^2,

    S=sum_i c_i[P_Q0(y_i)+r*z_i*P_Q0(q^2*y_i)]
      -(1/3)sum_m epsilon_m Q0^C(m)(c0*y0^m+c1*y1^m).

The two terms follow by splitting k into even and odd indices and using
r^epsilon=1-epsilon/3. All sums converge 2-adically. No term is discarded.
For T_Q(Y)=sum_m epsilon_m Q^C(m)Y^m, the same parity split gives

    T_Q(Y)=T_(Q^4)(Q*Y^2)-Y*T_(Q^4)(Q^3*Y^2)
             +Y*P_(Q^4)(Q^3*Y^2).

These identities hold formally and at the stated convergent values.
They yield a growing argument family, not a finite functional closure.
Irrationality of separate terms does not establish irrationality of S.
