---
name: theory/models_computation/annular_gluing/L9319_root_radius_orientation/_proof
title: "Root location orients a sufficiently long binary prefix: argument"
desc: "Exact author-recorded argument with its hypotheses and limitations."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Root location orients a sufficiently long binary prefix: argument

***

Take A and B coprime over Q[X], as in the statement. The coefficient
of BF_L-A vanishes below L. For k>=L its absolute
value is at most H=||B||_1, so

\[
|B(u)F_L(u)-A(u)|\le H u^L/(1-u).
\]

For the roots zeta of B, the triangle inequality gives

\[
\frac{H}{|B(u)|}
\le\prod_{\zeta}\frac{1+|\zeta|}{|\zeta|-u}
\le\left(\frac{1+\rho}{\rho-u}\right)^r.
\]

The exponent r may exceed deg B since the factor on the right exceeds
1. Since F_L(u)>=u^a, the stated strict inequality makes the error less
than this positive lower bound and proves the sign. Also a<=deg A<=r:
the first nonzero coefficient of BF_L is b0 at index a.

At rho=4/5 the exact constants are

\[
\kappa=2187/332,\quad c=\kappa u^3=2097152/2178252<1,
\quad c^3u/(1-u)<1.
\]

If r>=3 and L>=4r+1, the guard is at most c^r u/(1-u)<1.
For r=0 the ratio is the constant binary digit. For r=1,2 represent the
rational series A/B by a linear state of dimension at most r+1: polynomial
division adds a finite initial part, representable by nilpotent states,
to the proper rational part. More explicitly, if deg B=q, the quotient
has degree at most r-q, hence needs at most r-q+1 such states, while
the proper part needs q states.

If z_n is a coefficient of a linear state of dimension s, then z_n^2-z_n
is a coefficient of its symmetric square direct sum the original state,
of dimension s(s+3)/2. Cayley--Hamilton gives a homogeneous recurrence
of that order. The first s(s+3)/2 binary values make that many initial
terms of z_n^2-z_n zero, and all later terms are zero. For s=2 and 3
the lengths are 5 and 9, exactly 4r+1. Thus the whole rational series
is binary in these two cases. Its generating series is analytic in the
unit disk and satisfies A=B times that series. Coprimality therefore
excludes B(u)=0. The ratio converges at u and is positive if the
observed prefix is nonzero. A zero prefix of length greater than r
instead forces A=0 directly.

Coprimality matters in the low-degree cases where no root hypothesis is
imposed. For example A=B=243X-128 and F_L=1 have a binary prefix of
arbitrary length but the unreduced ratio at u is 0/0. Cancellation gives
the positive constant 1; it does not justify evaluating the unreduced pair.

## Collapsed-space consumer

[[theory/models_computation/annular_gluing/L9318_comparison_module_dichotomy/_index|The module dichotomy]]
supplies a reduced generator matching N-s>=4r+1 digits whenever the
full comparison space collapses. If its denominator has no root inside
the disk of radius 4/5, this theorem makes its common ratio nonnegative.
The short-comparison existence and root-removal arguments in
[[research/models_computation/annular_gluing/coupled_payment/original_bank/comparison_algebra|the polynomial construction]]
give a row with U!=0 and H<=(N+1)^2 for N>=17. Orient U>0. For one
actual positive native y, D=243yU+115V>0 and the source-height consumer
applies. No height bound on the generator itself is needed. Neither
universal root exclusion nor a short pair in the rank-two case is proved.

## Exact sufficient root certificate

For q=deg B form C(z)=z^q B(rho/z), clearing denominators. It is enough
to certify all roots of C strictly inside the unit disk. Write l=C(0)
and h for its leading coefficient. Require |l|<|h| and replace C by

\[
C_1(z)=(hC(z)-l z^q C(1/z))/z.
\]

Its degree is q-1 since h^2-l^2!=0. On the unit circle the reversed
real polynomial has the same absolute value as C. A boundary zero of C
would also be a boundary zero of C1. Inducting from a nonzero constant,
C1 has no boundary root; hence neither has C, and Rouche's theorem
shows that hC-l C_rev and C have the same number of interior roots.
The numerator equals z C1, giving all q roots inside. Primitive-content
division changes no roots. This proves the strict integer certificate.
Failure to obtain that certificate is not recorded as an exhibited root.

The family G_p=1/(1-X^p)+X/(1-X^(p+1)) has
A=1+2(X+...+X^p), B=(1+...+X^(p-1))-(X^(p+1)+...+X^(2p)),
with roots of B on the unit circle. For every p>=9, its N=8p+4 first
coefficients are binary, its degree r=2p satisfies r+floor(3N/4)<N,
and the guard applies. Coefficient p^2 is nevertheless 2. Positivity
has not been confused with indefinite binary continuation.
