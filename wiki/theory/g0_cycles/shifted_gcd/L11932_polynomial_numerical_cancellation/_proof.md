---
name: theory/g0_cycles/shifted_gcd/L11932_polynomial_numerical_cancellation/_proof
title: "Proof of polynomial and numerical word cancellation"
desc: "Exact argument and scope controls."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# Proof of polynomial and numerical word cancellation

***

Let w have length m>=1, entries x_j in {0,1}, total k and prefix counts
b_j. Its full offset-one intercept and closing denominator are evaluations
at X=2,Y=3 of

    S(X,Y)=sum_(j=1..m) X^(422j+b_j)*Y^(266(m-j)+k-b_j),
    D(X,Y)=X^(422m+k)-Y^(266m+k).

Put g=gcd(m,k), n=m/g, k0=k/g, U=422n+k0, V=266n+k0.
The physical scale C/delta is unrelated to this count gcd g.
For each occurring f_j=k j-m b_j form

    H_f(T)=sum_(j:f_j=f) T^(floor(j/n) modulo g),
    W(T)=gcd(T^g-1, all H_f(T)),
    R(T)=(T^g-1)/W(T),                                (1)

with monic polynomial gcd over the rationals. Equal f values occur only
at indices separated by n, so each H_f has coefficients zero or one
and degree below g.

## Whole polynomial gcd

Two path-sum exponent vectors lie on the same line parallel to (U,-V)
if and only if their f values agree. To check this, the determinant of
an exponent difference with (U,-V) is a nonzero constant times
k0*(j-l)-n*(b_j-b_l). Thus it vanishes exactly for equal f. On a given
line, differences of j are n times integers, and the successive monomial
ratios are powers of X^U/Y^V. Modulo D these powers are precisely H_f,
up to a monomial unit and reduction modulo T^g-1. The use of j=m in
place of j=0 is harmless under that reduction.

For full factor coverage let h=gcd(U,V) and let Z=X^(U/h)Y^(-V/h).
This is a primitive Laurent monomial, which extends to an integral
Laurent coordinate system. In those coordinates D is a monomial unit
times Z^(hg)-1. Distinct lines above have independent coefficients in
the other Laurent variable. A factor Phi_e(Z), e dividing hg, divides
every coefficient exactly when H_f(Z^h) vanishes on its roots for every f.
The order of Z^h there is e/gcd(e,h). Therefore the total common factor
is W(Z^h), or equivalently W_hom(X^U,Y^V), up to Laurent monomial units.
This accounts also for nonprimitive directions h>1. No factor of the
full binomial is omitted.

Set A0=2^U,B0=3^V and write J_hom(A0,B0)=B0^deg(J)*J(A0/B0).
For a positive-closing word A0>B0, put

    G_alg=W_hom(A0,B0),       D_res=R_hom(A0,B0).

These are positive integers. They are prime to six: the monic divisors
of T^g-1 have constant term of absolute value one, and direct reduction
modulo two and three proves the assertion. Polynomial divisibility in
the Laurent ring therefore gives integer divisibility G_alg|S after
evaluation. With S_res=S/G_alg, exactly

    D=G_alg*D_res,
    gcd(D,S)=G_alg*gcd(D_res,S_res).                    (2)

No numerical multiplicity is suppressed in (2). Actual-C exclusion is
still exactly D_res not dividing C*S_res. Polynomial information alone
does not supply that assertion.

## Period of the word

Every nonempty H_f has H_f(1)>0. Hence W(1)!=0 and T-1 divides R.
For t dividing g, R divides T^t-1 if and only if every H_f is divisible
by (T^g-1)/(T^t-1). Because deg H_f<g, this is equivalent to its
coefficient sequence repeating with period t. These coefficient sequences
encode the discrepancy class of every position; therefore this is
exactly repetition of the original word with period nt. Conversely such
a word period repeats every discrepancy class. Any word period is a
multiple of n, since its B density has reduced denominator n. It follows
that

    period(w)=n*lcm{e: Phi_e divides R}.                (3)

For a primitive word with g>1, deg R>=2. If g is a prime power, (3)
forces Phi_g to divide R, so deg R>=1+phi(g). For g=1 there is no
polynomial cancellation. These statements concern structural factors,
not the numerical residual gcd in (2).

## Two exact controls

The primitive word

    010010101010001010100100110010

has (m,k,g,n)=(30,12,6,5) and

    W=T^2-T+1,
    R=(T-1)(T+1)(T^2+T+1).

It consists of six equal-count blocks formed from a period-three choice
01,01,10 and a period-two choice 001,010. Their combined word has period
30, while Phi_6 cancels. At the actual slopes gcd(U,V)=12, so the top
order-72 Laurent factor cancels too. The evaluated D,G_alg,D_res have
12672,4224,8449 bits; the residual numerical gcd is one. This refutes
top-factor protection for arbitrary primitive composite-count words.

For a numerical control take Uword=01,Vword=10, common products p,q,
D0=q-p=2b^2-3a^2 and intercepts S_U,S_V. Their difference ab is a unit
modulo D0, as is S_V. Define the compressed word by

    ell=(-S_V*(ab)^(-1)) modulo D0,
    g=D0*ell+1,
    w=Uword^ell Vword^(g-ell).

Then 0<ell<D0 and gcd(g,ell)=1. There is exactly one cyclic 00 join
and one cyclic 11 join, so the word is primitive. Its even positions
have discrepancy zero; its odd positions split into intervals of lengths
ell and g-ell. Thus W=(T^gcd(g,ell)-1)/(T-1)=1. Nevertheless, modulo D0
its full intercept is the unit p^(g-1) times

    ell*S_U+(g-ell)*S_V=0 modulo D0.

The entire 843-bit D0 cancels numerically. The exact ell and g have
842 and 1684 bits and are checked through this formula without expanding
w. The finite analog 011010 at exponents (1,2) has base D0=5 and W=1.
This does not imply closure at C; L11930 bounds the full remaining
denominator of this class above C. Nor does it refute a bound as large
as 5^m for general words.

The evidence checks (1)-(3) on all 1022 nonempty binary words through
length nine at exponent pairs (3,5),(8,13),(266,422), retaining exact
polynomials and full integer gcds. The proofs give the all-word formulas;
these finite checks are not a universal numerical-gcd estimate.
