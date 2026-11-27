---
name: theory/g0_cycles/L9067_arbitrary_negative_prefix_exclusion/_proof
desc: "Uniform ordinary exclusion for an arbitrary short negative prefix before powers of S4."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L9067_arbitrary_negative_prefix_exclusion/_proof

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
For n=0 the conductor is negative. Otherwise put
R(P)=295N(P)-1105D(P)>0. Full concatenation gives

    295N(P S4^n)-1105D(P S4^n)=3^(6n)R(P).

Ordinary closure requires the full D to divide R. Every prefix
ratio2^a/3^k inside S1 or S2 is<=1. If P has k odd steps, then
N(P)<=k3^k/3 and D(P)<0, whence
R(P)<3^k(295k/3+1105).

If P contains m macros, rho(P)<=rho(S2)^m. Since
rho(S2)^2 rho(S4)=2^22/3^14<1, positivity implies m<2n.
Thus k<8n and total K<14n. Equation(1) now implies, for any
ordinary member,

    3^(6n)<(520/3)(14n)^14(2360n+3315).

The reverse strict inequality holds at n=14. The ratio increases
thereafter because the successive ratio of the right side is at
most((n+1)/n)^15 and3^6*14^15>15^15. This excludes all n>=14
uniformly over arbitrary prefixes P.

For n=1..13, append S1 or S2 while positivity survives. Appending
either strictly decreases rho(P); a pruned prefix can never become
positive again. The m<2n bound proves termination and completeness.
The respective positive-prefix counts are
1,3,10,19,33,76,143,278,586,999,1908,3949,7347, totaling15352.
Each full D fails to divide R; the checker independently also
computes the full N and verifies D does not divide it.
Pure S4 powers have the fixed point221/59.

The strict bounds consume positive unit-three numerator data. The
determinant identity alone does not exclude native cycles for other
signs or multipliers; their ordinary complete divisibility remains.
