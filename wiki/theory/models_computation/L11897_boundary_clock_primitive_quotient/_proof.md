---
name: theory/models_computation/L11897_boundary_clock_primitive_quotient/_proof
desc: "A boundary defect prices the last kernel coordinate by an exact finite polynomial quotient."
tags: []
sources: []
created: 2026-10-30T01:53:42Z
updated: 2026-10-30T01:53:42Z
---

# theory/models_computation/L11897_boundary_clock_primitive_quotient/_proof

***

All indices below begin at0.Let e^0 be a binary word of length3m, let
N=3m, n=2m, d=m-1, and let delta_j=e^0_(j+1)-e^0_j. Suppose a monic
polynomial P of degree d has its two leading coefficients equal to1 and
annihilates this difference sequence at all available shifts. Suppose also
that the leading d-by-d Hankel matrix

    H=(delta_(i+j))_(0<=i,j<d)

is nonsingular. Assume e^0_(N-2)=0, and change just that digit to1, keeping
the last digit unchanged. Write Q0 and Q for the old and new m-by-n
difference Hankel matrices. Their difference is confined to the last two
rows and columns, where it is

    E=[[0,1],[1,-1]].                                      (P2.1)

The coefficient vector of P is a left null vector of Q0. Its scalar product
with the new equation Qc=0 therefore gives

    c_(n-2)=0.                                             (P2.2)

Put t=c_(n-1). Divide the polynomial c by monic P over Z[x], leaving a
remainder R of degree less than d. The first d rows of Qc=0 say exactly

    H R = -t e_(d-1).                                      (P2.3)

Let T be the least positive denominator of H^(-1)e_(d-1). Consequently the
last-coordinate image of ker_Z Q is exactly T Z. Necessity follows from
(P2.3). For sufficiency use the integer remainder
R=-T H^(-1)e_(d-1) and the explicit polynomial

    C=R+T(x^m-x^(m-1))P.                                  (P2.4)

Its last coefficients are0,T. It solves all the first d equations, and the
last follows from the left-null identity and (P2.1). In particular every
complete independent integer family for ker Q contains a vector of height
at least T. This is a primitive lower bound, not a large determinant or an
LLL upper bound.

There are m-1 surviving cheap vectors

    P,xP,...,x^(m-2)P.                                    (P2.5)

They have zero last two coordinates. Together with C they are an integer
basis of the full kernel: subtract the required multiple of C from any
kernel vector, then use monic division by P. The quotient's degree is at
most m-2. The first d columns and the new penultimate column show rank Q=m.
If P has height one, (P2.5) supplies precisely m-1 independent height-one
directions while (P2.3) prices the remaining primitive direction.

This is an exact last-coordinate price, independent of basis-reduction heuristics.

## Exact quotient formula for binary clock words

Here is a construction satisfying the hypotheses. Take integers ell>=2, s>=1, b_i>=2 and0<=a<sum_i b_i. Let

    S_t=1+x+...+x^(t-1),
    D0(x)=prod_(i=1)^s (1-x^b_i), B=sum_i b_i,
    m=ell+B, n=2m, a>=0,
    d_j=[x^j] x^a/D0(x).

Choose a period p=(p_0,...,p_(ell-1)), and define the initial unmodified word
by

    e^0_j=p_j                         (j<ell),
    e^0_(j+ell)-e^0_j=d_j.

This is used only when the first3m digits are binary and the penultimate digit
is0. These are checked, not inferred merely from the rational generating
function. Let p(x) be the period polynomial. Directly from the generating
function for e^0, the difference sequence has rational generating function

    sum delta_j x^j = q(x)/D(x),
    D=S_ell D0,
    q=((p-p_0 S_ell)D0)/x + x^(ell+a-1).                  (P3.1)

The numerator is a polynomial because p-p_0 S_ell has constant coefficient0.
For a<B its degree is less than deg D=m-1. The monic recurrence polynomial is

    P=(-1)^s D=(x-1)^s S_ell prod_i S_(b_i).              (P3.2)

All coin sizes here exceed1, so the two leading coefficients of P are1.

The exact primitive index in (P2.3) is the exponent of the finite abelian
ring

    G=Z[x]/(S_ell,h),     h=D0 p+x^a,                    (P3.3)

provided gcd(S_ell,h)=1 over Q. Equivalently T is the least denominator of
h^(-1) modulo S_ell. The proof keeps integer content. First,
q mod D0 is the unit x^(ell+a-1); thus (q,D0)=1 over Z[x], and

    Z[x]/(D,q) = Z[x]/(S_ell,q) = Z[x]/(S_ell,h),

the last equality using the unit x and xq=h modulo S_ell. For the connection
to H, set F=x^(d-1)q(1/x). Since x^d D(1/x)=P(x), the Laurent expansion
F/P has moments delta_j. On Z[x]/P, the pairing taking the coefficient of
x^(d-1) of a product is unimodular (its matrix is triangular about an
anti-diagonal of ones). The moment identity is

    delta_j = coefficient_(x^(d-1)) (F x^j mod P).

It follows that H^(-1)e_(d-1) represents F^(-1) mod P. Reversal x -> x^(-1)
is an integer ring automorphism here; x is a unit and the reciprocal of P
is P up to sign. Hence its denominator equals the least denominator of
q^(-1) mod D, and therefore that in (P3.3). Finally the additive order of1
in this finite ring equals its exponent: if T*1=0, multiplication by any
polynomial shows that T annihilates every element. This proves the claim.

Coprimality in (P3.3) also proves nonsingularity of H. Otherwise a polynomial
of degree less than d annihilates d successive moments. The order-d
recurrence propagates these zeros to all subsequent moments, contradicting
the reduced denominator D of (P3.1). This supplies the rank hypothesis in
the boundary lemma, including in the large examples where no dense HNF calculation is used.

The evidence checks exact Bezout identities and compares the rational inverse denominators with direct dense Hankel solves. The general statement is the algebraic argument above.
