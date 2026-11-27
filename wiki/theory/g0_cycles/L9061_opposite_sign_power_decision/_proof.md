---
name: theory/g0_cycles/L9061_opposite_sign_power_decision/_proof
desc: "An effective finite decision for ordinary cycles in fixed opposite-sign two-power families."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L9061_opposite_sign_power_decision/_proof

***

For w=(e_0,...,e_(K-1)), write s_i=sum_(j<i)e_j and
N(w)=sum_(i=0)^(K-1) 3^(K-1-i)2^s_i. Then
N(UV)=3^K(V)N(U)+2^A(U)N(V), and
2^e_0 N(rotation(w))=3N(w)+D(w).
Thus the full gcd with D is unchanged by rotation. For the empty word,
K=A=N=D=0. Every nonempty positive-exponent word has odd numerator and
conductor prime to six. At a closed rational point the successive odd
states have exactly the prescribed valuations.

The consumed external premise is [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's
qualified effective measure]], namely
abs(log_2(3)-A/K)>1/(360 K^(143/10)). Its published Rhin input is
consumed with that page's provenance qualification; it is not re-derived here.
If D=2^A-3^K>0, put lambda=A log(2)-K log(3). Then
lambda>log(2)/(360 K^(133/10))>1/(520 K^14), because
log(2)>9/13 and K>=1. The elementary log bound follows, for example,
from the first three terms of 2*sum_(j>=0) (1/3)^(2j+1)/(2j+1).
Consequently

    D=3^K(exp(lambda)-1)>3^K/(520 K^14).                 (1)

Only the polynomial exponent 14 and constant 520 are used below.
Put R_r=D(V)N(PQ^r)-N(V)D(PQ^r). The complete determinant identity
gives ordinary closure =>D(PQ^r V^n)|R_r.
If R_r=0 and PQ^r is nonempty, it has the same rational fixed point
as V. The deterministic exact valuation sequence at that odd rational
point is periodic with both words. They are powers of the same
primitive word, at the same cut. The converse and empty case follow
directly. Since rho(Q)=2^A(Q)/3^K(Q)<1, positivity of PQ^r bounds
these exceptional r independently of n. Each exceptional family is
ordinary exactly when D(V)|N(V).

The stronger claim that an exception forces r=0 is false:
P=22,Q=1,V=221,r=1 has PQ=V and R_1=0, with point37/5.

For the other cases let

    C=D(V)*(N(P)+2^A(P)*N(Q)/abs(D(Q)))
      +N(V)*max(2^A(P),3^K(P)).

The formula for N(Q^r), together with 2^(rA(Q))<=3^(rK(Q)),
bounds abs(R_r)<C*3^(rK(Q)). Choose positive integers H,L by
exact rational comparisons

    rho(P)*rho(Q)^H<1,  rho(V)*rho(Q)^L<1.

Positivity forces r<H+Ln. Write c=K(P)+H K(Q) and
d=K(V)+L K(Q), so K<c+dn. From (1), a nonzero ordinary resultant
would require

    3^(K(P)+n K(V))<520 C(c+dn)^14.

Find n_star>=14 where the reverse strict inequality holds. This
search terminates by exponential growth. The ratio increases
thereafter, because K(V)>=1, 3*14^14>15^14, and
(c+d(n+1))/(c+dn)<=(n+1)/n. Only n<n_star and r<H+Ln remain.
Test the entire N,D for each such word; decide zero-resultant
families separately. This supplies an effective algorithm, not a
claim that every family has an empty remainder.

Exact evidence retains twelve specified examples, including the
zero-resultant counterexample. Eleven nonexceptional sample choices
have thresholds70,16,16,90,90,81,22,87,14,70,20. No inference uses
a floating cutoff. Native unit cycles are retained by the exceptional
branch or by the finite ordinary checks.
