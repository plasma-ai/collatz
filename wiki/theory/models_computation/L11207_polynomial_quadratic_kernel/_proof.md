---
name: theory/models_computation/L11207_polynomial_quadratic_kernel/_proof
title: "Proof: Polynomial kernels for the complete quadratic source"
desc: "A maximal-minor degree bound gives short integral polynomial relations and an explicit complete specialization price."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Proof: Polynomial kernels for the complete quadratic source

***

Let F=Q and R=F[Q]. Strict rearrangement of the exponents tj gives
for any n-minor a unique smallest and largest exponent. All w_k are nonzero,
so neither extreme coefficient cancels. The least order among all n-minors
is A_n, attained by the leftmost columns; the greatest degree is
d*C(n)-A_n, attained by the rightmost columns.

## Primitive complementary minors

The image of K is a free R-module, since R is a PID. Thus the exact sequence
from R^(d+1) onto that image splits, and ker K is a direct summand of rank k.
Choose a kernel basis whose leading coefficient rows are independent: if they
are dependent, an elementary polynomial row operation cancels a leading term
and decreases the sum of row degrees. This process terminates.

The maximal minors of a basis of a direct summand have gcd one, since the
basis extends to a unimodular matrix. The exterior-power identity for the
annihilator says that complementary kernel minors are proportional, over
F(Q), to the n-minors of K. Divide the latter by their polynomial gcd G.
Both resulting minor vectors are primitive. Bezout identities for their
coordinates show that the proportionality factor and its inverse lie in R;
hence it is a nonzero field constant. Now deg G>=A_n, so every primitive
complementary minor has degree at most d*C(n)-2*A_n.

Independence of the leading rows makes some kernel minor have degree exactly
sum delta_i, while no such minor has larger degree. This proves the degree
sum bound. The same leading-row independence gives predictable degree:
if P=sum f_i*b_i is nonzero, deg P=max_i(deg f_i+delta_i). Counting the
allowed coefficients of f_i proves the dimension identity and its lower bound.

## Integral coefficient counting

At the stated d,J,D, there are N unknown integer coefficients. The coefficient
matrix has rational rank at most

```text
R0=n(D+1)+d*C(n)-2*A_n,
N-R0 >= n^3/300+(17/50)n^2+(17/12)n+1,
R0 <= (377/300)n^3+(1/2)n^2+(13/12)n.
```

Use d<=3n/2+1/2, d+1-n>=n/2+1 and
21n^2/25<=D<21n^2/25+1. In particular R0/(N-R0)<=377.

The source weights are

```text
w_k=2^E_k*N_k/[5*3^(3k+E_k+15)],
N_k=7*2^(5k+28)-51*3^(3k+15).
```

For each row t, clear by 5*3^(3k_max+E_(k_max)+15), with
k_max=J+t+d. Each integer coefficient has size less than

```text
2^[5k_max+32+(5/3)E_(k_max)-(2/3)E_k]
<=2^[(20/3)k_max+34] <= B.
```

Here 0<N_k<2^(5k+32), E_(k_max)<=k_max+1, and 3^3<2^5.
Select independent original coefficient rows; their kernel is the full
rational kernel, with no elimination height. If their rank is R, compare
(H+1)^N integer points in [0,H]^N with at most (2NBH+1)^R images.
For H=(3NB)^377, R/(N-R)<=377 gives strictly more points than images.
Subtracting two gives a nonzero integral kernel tuple of coefficient
supremum at most H.

If every coordinate vanishes at q0, divide by ell(Q)=6561Q-1024.
The rational root theorem and Gauss's lemma keep the quotient integral;
cancellation of ell keeps it in the polynomial kernel. Solving coefficients
from the highest degree downward bounds its coefficient supremum by
H/(6561-1024). Repeat until evaluation is nonzero. Degree strictly decreases,
so this terminates and never increases the coefficient bound.

## Full specialization price

The stated multiplier clears the evaluation denominators 6561^D and the
inverse z0 column denominators 2^(38j). The row identity
A_(t,j)=z0^(J+t+j)*K_(t,j)(q0) proves membership in Gamma.
Since 0<q0,z0<1 and L_j=C(j)+Jj is nondecreasing,

```text
|P_j(q0)|<=H/(1-q0),
2^(38d)*z0^(-j)<=2^(38d)*z0^(-d)=3^(27d).
```

This gives the claimed weighted norm without dropping the column scale,
polynomial denominator or inverse-q weights. It contains both source
components throughout. No conclusion about lambda_n modulo 2 follows.
