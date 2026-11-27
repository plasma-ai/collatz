---
name: theory/g0_cycles/nonlinear_supported_generation/L12424_sharp_polynomial_conductor/_proof
desc: "Complete author proof and exact scope of L12424."
tags: []
sources: []
created: "2026-10-29T13:26:56Z"
updated: 2026-10-29T13:44:39Z
---

# theory/g0_cycles/nonlinear_supported_generation/L12424_sharp_polynomial_conductor/_proof

***

Write T_a(x)=(3x+1)/2^a for a positive integer letter. For a word w
of length N and sum A, write T_w(x)=(3^N x+C_w)/2^A,
D_w=2^A-3^N and q_w=C_w/D_w. A positive cyclic word has D_w>0.
Its reduced denominator is coprime to 6. Put R=Z[1/6].

Let q=Y/d in lowest terms, gcd(d,6)=1, and e>=1. Set

    g=e_(d)=product_(p|d) p^v_p(e).

**Sharp coefficient theorem (proved).** A rational r with denominator
coprime to 6 is the center value of a nonconstant degree-e polynomial
F(x)=a(x-q)^e+r in R[x] if and only if den(r)|dg. One can take F in Z[x].

Necessity: for p|d, s=v_p(d), the linear coefficient gives
v_p(a)>=(e-1)s-v_p(e). The constant gives v_p(r)>=-s-v_p(e). At primes p>=5
not dividing d, evaluation of an R-polynomial at q is integral.

Sufficiency: write r=Z/(dg), choose a positive integer b with

    b*(-Y)^e+Z == 0 (mod dg),

Such a positive b exists since gcd(Y,dg)=1. Set a=b*d^(e-1)/g. The constant coefficient is integral. For j>=1,
the coefficient valuation at p|d is at least

    (j-1)s-v_p(e)+v_p(binomial(e,j))
    >= (j-1)s-v_p(j) >= 0,

using binomial(e,j)=(e/j)*binomial(e-1,j-1). No other primes cause
denominators. The leading coefficient is nonzero.

Consequently two same-ratio literal cycles admit a free polynomial
intertwiner between some repetitions exactly when the target denominator's
prime support is contained in the source denominator's prime support. Choose
e to pay its increased powers and repetitions k,l with e*k*N=l*M. The
centered identity and equal slopes prove the result. These are denominator
primes, not the source-state support of GAP S.
