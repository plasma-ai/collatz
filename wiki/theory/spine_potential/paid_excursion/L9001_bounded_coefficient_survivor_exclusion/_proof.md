---
name: theory/spine_potential/paid_excursion/L9001_bounded_coefficient_survivor_exclusion/_proof
desc: "Proof of L9001."
tags: []
sources: []
created: 2026-10-28T07:13:00Z
updated: 2026-10-28T07:13:00Z
---

# theory/spine_potential/paid_excursion/L9001_bounded_coefficient_survivor_exclusion/_proof

***

Suppose 1<=lambda_u<=M. The exact affine carry gives

    x_u=lambda_u*(m+sum_(v<u, x_v odd)1/(A lambda_v)),
    x_u<=M(m+u/A).

A positive cycle has total multiplier strictly below one: its affine
equation is x=L x+c with c>0, since every positive cycle contains an
odd step. Repetition would force a coefficient below one. Thus all
x_u are distinct under the present hypothesis.

For a large H set X=ceil(M(m+H/A))+1 and q=floor(log_2 X). Lose
the first q orbit states. Each remaining state below X is the endpoint
of a q-letter word with o odd letters, and

    1/M<=A^o/2^q<=M.

Put alpha=log_A 2. There are O_(A,M)(1) possible integers o, each
equal to alpha*q+O_(A,M)(1). Each fixed word has affine form
(A^o n+B)/2^q. Its integer endpoint lies in one residue class
modulo A^o, because 2 is invertible modulo the odd integer A^o.
There are at most binomial(q,o) such classes, counted with overlap.
Since 2^q/M<=A^o<=M2^q, a class contains at most 2M+1 integers
in [1,X).

Let h(t)=-t log_2 t-(1-t)log_2(1-t). The elementary entropy bound
binomial(q,o)<=2^(q h(o/q)) and smoothness near the fixed alpha
give binomial(q,o)<=C_(A,M)2^(q h(alpha)). For example the entropy
bound follows by bounding one summand of the binomial distribution
with parameter o/q by one. The finite O(1) shift in o changes its
exponent by O_(A,M)(1). Therefore

    H-q<=C_(A,M) X^h(alpha)=O_(A,M,m)(H^h(alpha)).

For odd A>=3, alpha is in (0,1) and is not 1/2: that equality
would require A=4. Thus h(alpha)<1, a contradiction as H tends to
infinity. Ordinary positive integer heights and distinctness enter
the count; a general 2-adic source has no such height. The lemma
also holds for native five and does not exclude unbounded five-map
coefficients.
