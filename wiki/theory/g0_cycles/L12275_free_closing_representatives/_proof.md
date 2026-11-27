---
name: theory/g0_cycles/L12275_free_closing_representatives/_proof
desc: "Free paired closing representatives detect nonclosure at coprime totals; matched components retain an essential lcm qualification."
tags: []
sources: []
created: 2026-10-29T09:30:00Z
updated: 2026-10-29T09:30:00Z
---

# theory/g0_cycles/L12275_free_closing_representatives/_proof

***

Write B_j=sum_(i<j) a_i and

    S=sum_(j<K) mu^(K-1-j) 2^B_j,   D=2^A-mu^K.

The unique closed rational solution of the ordered rows is
mu x_j+c=2^a_j x_(j+1), with D x_0=cS. Each denominator is prime
to 2mu and each label is a unit at those primes. Both seams are included.

## Coprime totals

Suppose gcd(A,K)=1. Rotate to the unique minimum of K B_j-Aj and put
 e_j=K B_j-Aj>=0, f(z)=sum z^e_j. Let beta^K=2, alpha^A=mu,
 gamma_beta=beta^A-mu and gamma_alpha=alpha^K-2. The binomials are
Eisenstein and |Norm gamma|=|D| in both orders.
The latter identity follows by multiplying the closing binomial over all
roots; coprimality permutes the roots of unity.

In the beta order, evaluation gives

    Z[beta]/gamma_beta Z[beta] = Z/D Z,
    beta -> r=2^u mu^v,     uK+vA=1.                      (1)

The integers 2 and mu are units modulo D, and r^K=2, r^A=mu.
This is a surjective map and both sides have |D| elements by the norm
index, so its kernel is exactly gamma_beta Z[beta]. Moreover,

    f(r)=mu^(-(K-1)) S mod D.                             (2)

Indeed r^e_j=2^B_j mu^-j. In the alpha order the analogous evaluation
uses r=mu^u 2^v, uA+vK=1. Its closing equations are again r^K=2 and
r^A=mu. Therefore r^e_j=2^B_j mu^-j, and (2) holds there as well.

If D divides cS, (1)--(2) make cf a gamma multiple in both orders.
Every nonzero F=cf-gamma Q has norm divisible by D. This implication
uses the integral power-basis order and does not discard an order index.

Conversely fix p|D, e=v_p(D), t=v_p(cS)<e. It divides neither native
prime. At least one of K,A is prime to p; choose that presentation
rho^n=b. Its defining polynomial is separable modulo p, so the
completed order is a product of unramified discrete valuation rings.
Exactly one factor contains gamma: the two closing equations have a
unique common root because their exponents are coprime. That root is
in F_p, so the factor has degree one. Since |Norm gamma|=|D|, its
gamma valuation is e. Evaluation modulo p^e in (1)--(2) shows that
cf, and hence cf-gamma Q for every Q, has valuation t at this factor.

On every other factor gamma is a unit. Modulo p choose
Q=(cf-1)/gamma on those factors. Then F is a unit there, and its
whole norm has valuation exactly t. Coefficient CRT combines these
conditions over all primes assigned to the chosen presentation.
Arbitrary prescribed coefficient congruences at powers of 2 and mu
can be included, since their moduli are coprime to D. Apply the same
construction in the other presentation. The gcd of their norms then
fails divisibility by D whenever cS does. Only existence of these
choices is proved: other Q may create nonclosing prime factors.

To ensure both norms are nonzero, let M be the combined coefficient
modulus and replace Q by Q+tM. The norm of cf-gamma(Q+tM) is a
nonzero polynomial in t of degree n, with leading coefficient
(-M)^n Norm gamma. At least one t in {0,...,n} avoids zero and retains
all congruences. This also applies when no deficient prime was assigned.

## Matched components at arbitrary totals

Put g=gcd(A,K), k=K/g, a=A/g. For each d|g set

    P_2,d(T)=Phi_d(T^k,2^a), P_mu,d(U)=Phi_d(U^a,mu^k),
    D_d=|Phi_d(2^a,mu^k)|,
    R_2(T)=sum 2^B_j T^(K-1-j),
    R_mu(U)=sum mu^(K-1-j) U^B_j.

Both R polynomials evaluate to S at their closing integers v=mu,2.
The absolute values of P(v) are D_d. Work in each monic polynomial
order, whether or not it is a field, and put F=cR-(T-v)Q.
If D_d|cS, evaluation modulo T-v shows F is a multiple of T-v in
this order. Hence every multiplication determinant is divisible by D_d.
Zero determinants are not certificates.

For the converse take p|D_d with v_p(cS)<v_p(D_d). If p does not
divide d, the cyclotomic polynomial is separable at the closing ratio.
Since gcd(a,k)=1, at least one composed polynomial has a simple
closing root v modulo p. Its Hensel root differs from v by an element
of valuation v_p(D_d). The closing factor of F therefore has valuation
v_p(cS). Choosing Q to make F=1 on the other factors modulo p gives
that same valuation for the whole determinant. Other factors may be
inseparable; only the closing root needs to be simple.

If p|d, then p is odd and prime to 2mu. Write d=p^j d_0, p not
dividing d_0. A divisor at the closing ratio forces d_0 to be its
multiplicative order modulo p. The odd-prime lifting identity for
X^(d_0 p^j)-Y^(d_0 p^j) makes successive positive p-power levels differ
in valuation by one. Dividing those levels in the cyclotomic factorization
gives v_p(D_d)=1. Thus cS is a p-unit. Remove all powers of T-v
from P modulo p; T-v is invertible on the remaining factor. Choose Q
to make F=1 there. F(v)=cS is already a unit on the entire closing
factor, so the whole determinant is a p-unit. CRT and the degree-n
nonvanishing argument again finish the construction.

Consequently a free pair fails the d-th component test exactly when
D_d does not divide cS. Across all d the criterion is

    lcm_(d|g) D_d does not divide cS.                      (3)

Although product_(d|g) D_d=|D|, replacing the lcm by this product
requires an extra argument. Five repetitions of (3) give
D=32525, S=6505, D_1=5, D_5=6505. All component tests pass, although
D does not divide S. This word is nonprimitive; a primitive-only
product claim is not refuted by this example and is not proved here.

## Quantifier and height limits

For w=(2,3,3,2,1,2,1,1), D=26207=73*359 and S=120655.
The unmodified beta and alpha norms are 82271 and 5473837840.
Both are divisible by 73 although S is not. These are nonclosing
factors, so the every-Q whole-norm valuation assertion is false.
The word (1,1,1,1,7) has K=5,A=11,D=1805,S=211; at p=5 the
alpha presentation supplies the unramified repair.

CRT can require modulus rad(D) even before native congruences. If J
is a common native modulus, coefficients may require order rad(D)J,
and the nonvanishing adjustment pays up to n additional such moduli.
In the beta basis,

    ||F||_1 <= |c| ||f||_1
                 +(mu+2^(floor(A/K)+1)) ||Q||_1,
    |Norm F| <= (2 ||F||_1)^K.                            (4)

Every conjugate of beta has modulus 2^(1/K), proving the second
bound. The first pays the wrap in multiplication by beta^A. These
bounds are generally too large for a strict normalized norm. Free
existence neither rules out a useful bounded-cost selection theorem
nor proves an individual strict size certificate.

## Verification scope

This is an author-recorded argument, with no independent grade.
[[research/g0_cycles/cyclic_lag_minors/closing_norms/representatives/evidence/_index|The executable evidence reconstructs the declared finite controls and counterexamples]].
