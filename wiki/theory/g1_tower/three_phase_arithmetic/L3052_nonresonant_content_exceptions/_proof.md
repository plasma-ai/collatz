---
name: theory/g1_tower/three_phase_arithmetic/L3052_nonresonant_content_exceptions/_proof
desc: Exact coefficient gcds and local-order certificates prove two nonresonant exceptions;
  formal-variable elimination isolates the first-confluent defect.
tags: []
sources: []
created: 2026-10-26T06:44:00Z
updated: 2026-10-26T06:44:00Z
---

# theory/g1_tower/three_phase_arithmetic/L3052_nonresonant_content_exceptions/_proof

***

The exact content computation gives the following two exceptions:

| n | p | m=ord_p(3/2) | generic Phi_m order | specialized p-content |
|---|---|---|---|---|
| 35 | 211 | 5 | 5 | 7 |
| 49 | 29 | 7 | 7 | 8 |

L1465 supplies the generic lower orders. For their matching upper bounds,
evaluate q=omega+ell, X=7 modulo ell^40, where omega is a primitive
m-th root and ell=1000081 or 1000133, respectively. The evidence verifies
simple-root lifting, determinant orders 5 and 7, and precision. If the
generic Phi_m order were larger, every such evaluation would have larger
valuation; thus the upper certificates prove equality. They do not compute
the entire generic coefficient gcd at these orders. The quotient is integral
because the cyclotomic polynomial is monic, so no auxiliary-prime denominator
can invalidate this upper-certificate argument.

At p=211, 2^15=63, so the prime is nonresonant. The particular Fourier
polynomial has gcd T^2+58T+14 with T^15-1. L3051 gives the annihilator
(E^15-1)(E^15-63)/(E^2+159E+151), which is monic of degree 28. Hence
211^{max(0,n-28)} divides the coefficient content. At n=35 this explains
the exact seventh power. At p=29 the argument below explains a different
type of defect.

Author-recorded exact finite calculation, with its algebraic implication.
This is not a theorem about all n or all primes.

The complete coefficient calculation at n=49 gives v_29(content_X)=8,
whereas the generic Phi_7 order is 7. At p=29, q_0=3/2=16 has order
m=7, H=21, epsilon=1, and 2^H=17!=1. Both zero-order Fourier
sequences have all 21 modes. Thus no mode is missing in either packet.

The following first-confluent matrix identifies the next defect, while
keeping X formal throughout. Work in F_p[X] and let w_j(q,X) be the
polynomial moment at d=1, eta=1. Set z=2^H and let

    F_0=1-(epsilon+z)B^H+epsilon z B^{2H}.

At q=q_0 it annihilates w_j for every j>=2H, coefficientwise in X.
For n>=2H, apply F_0 to each row i>=2H of the Hankel matrix; leave
earlier rows unchanged. This is a unit triangular row transformation.

Writing q=q_0+t, the bottom n-2H rows are divisible by t. After
factoring one t from each, the t^0 matrix is

    J_{i,j}(X)=w_{i+j}(q_0,X),                         i<2H,
    J_{i,j}(X)=F_0 (partial_q w_{i+j})(q_0,X),          i>=2H.

Therefore

    [t^{n-2H}] W_n(q_0+t,X)=det J_n(X),
    t^{n-2H} divides W_n(q_0+t,X) in F_p[X,t].

No ordinary q-derivative of F_0 is taken: its coefficients are fixed at
q_0. The derivative in the bottom rows is exactly the coefficient of t
after the constant row transformation.

[The evidence driver](evidence/main.py) builds this matrix with the formal variable X and computes
its rank over F_p(X) by fraction-free polynomial elimination. Every
division is checked for zero remainder. It finds:

| p | q_0 | n | forced t-order n-42 | rank J_n over F_p(X) |
|---|---|---|---|---|
| 29 | 16 | 48 | 6 | 48 |
| 29 | 16 | 49 | 7 | 48 |
| 29 | 16 | 50 | 8 | 50 |
| 71 | 37 | 49 | 7 | 49 |

Thus the first-confluent leading polynomial at (p,n)=(29,49) vanishes
identically in X. In characteristic 29, the local q-order at q_0=16 is
at least 8, not merely 7. For the original rational specialization, the
known characteristic-zero factor Phi_7(q)^7 and this additional vanishing
give p-content at least 8; the full exact coefficient gcd supplies equality.
The implication uses the integral quotient by Phi_7^7 and the simple root
q_0 of Phi_7 modulo 29, rather than treating arbitrary derivatives as a
p-adic valuation oracle.

The neighboring full ranks rule out a uniform rank cap of 48 for these
confluent matrices. They do not classify the complete higher-jet support.
The defect is present in the particular finite leading minor even though
every zero-order Fourier weight is nonzero, so a census of those weights
alone would miss it.

There is also a residue-branch distinction. The six primitive seventh
roots modulo 29, in the order 16^k, k=1,...,6, are

    16, 24, 7, 25, 23, 20.

Their order-49 first-confluent ranks are respectively

    48, 49, 49, 49, 49, 49.

This is a local order increase at the selected root q_0=16, not an
extra factor of the whole Phi_7 in characteristic 29. The formal-X
calculation is necessary: evaluation at the 29 residue values of X alone
could not establish that a degree-49 polynomial is zero.

The next possible repair is to classify these confluent finite-minor
degeneracies as arithmetic functions of (m,n,p), then sum their primewise
content valuations without overlap with G_n. This first test proves that
such degeneracies exist and distinguishes them from missing Fourier modes.
No uniform valuation estimate or sufficient cubic accumulation is proved.

All of this concerns the polynomial family. It neither constructs an
integer orbit nor excludes one. The original-seed-7 root control and
L1464's separate nonvanishing at the compatible initial bank are unchanged.
