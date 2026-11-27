---
name: theory/g1_tower/three_phase_arithmetic/L3330_first_confluent_minor_reduction/_proof
desc: A fixed annihilator removes the particular first jet, and a confluent Vandermonde expansion leaves the homogeneous finite minor.
tags: []
sources: []
created: 2026-10-26T14:35:30Z
updated: 2026-10-26T14:35:30Z
---

# theory/g1_tower/three_phase_arithmetic/L3330_first_confluent_minor_reduction/_proof

***

All calculations use the [common moments](../moments.md), with X formal.
Put H=3m, epsilon=(-1)^(m+1), z=2^H. The hypothesis is z!=epsilon
and the field has characteristic zero or characteristic at least five
not dividing m. Consequently both node polynomials below are separable.

## The periodic solution and its first jet

Write h_j=q_0^p_j. Direct subtraction of exponents gives

    p_(j+H)-p_j=mj+3m(m+1)/2+dH,
    h_(j+H)=epsilon h_j.

The coefficient q_0^(d+ceil(j/3)) in the first-order recurrence is
H-periodic. The operator

    b_j -> b_j-(q_0^(d+ceil(j/3))/2)b_(j-1)

is invertible on H-periodic sequences: after H steps its homogeneous
multiplier is epsilon/z, which is different from one. There is a unique
H-periodic b solving this recurrence with right side one. Since
w_0=X-eta, the moment decomposition is

    w_j(q_0,X)=(X-eta kappa)h_j-eta 2^j b_j,
    kappa=1-b_0.

For the first jet, set q=q_0+t. A particular solution through order t
has the form -eta 2^j(b_j+t c_j), where c_j is an H-periodic
quasipolynomial of degree at most one in j. Indeed the derivative of
q^(d+ceil(j/3)) has that degree, and the displayed difference operator
is invertible on degree-at-most-one periodic quasipolynomials. One solves
the leading and constant periodic coefficients successively using the
same nonzero multiplier 1-epsilon/z. This argument uses no infinite
analytic expansion or factorial denominator.

The remaining homogeneous solution is C(t,X)q^p_j, with
C(0,X)=X-eta kappa. Therefore the first derivative is a sum of

    (X-eta kappa) p_j h_j/q_0,

an old homogeneous sequence, and a degree-at-most-one particular
quasipolynomial times 2^j. Apply the fixed operator

    F_0=(1-epsilon B^H)(1-z B^H).

Its particular factor lowers the degree-one particular sequence to
degree zero; the other factor keeps it in the old particular node span.
For the homogeneous term,

    (1-epsilon B^H)(p_j h_j)=(p_j-p_(j-H))h_j

is linear in j with slope m. Applying 1-z B^H leaves slope
m(1-epsilon z). Thus

    F_0 partial_q w_j(q_0,X)
      =c (X-eta kappa) j h_j + an old-node sequence,
    c=m(1-epsilon z)/q_0 != 0.

No derivative of F_0 is taken. Its coefficients are fixed at q_0.

## The finite minor

Let A be the H roots of x^H-epsilon and D the H roots of x^H-z.
Their union consists of 2H distinct nodes. Write

    h_j=sum_(a in A) alpha_a a^j,
    2^j b_j=sum_(b in D) beta_b b^j.

By hypothesis every alpha_a and beta_b is nonzero. Factor J_n=RC
using the column-sequence basis e_lambda(j)=lambda^j on A union D
and f_a(j)=j a^j on A. Its first 2H rows touch only e columns.
Consequently every surviving Cauchy--Binet term uses all e columns
and a k-element subset I of the f columns.

The top coefficient determinant contributes a nonzero constant times
(X-eta kappa)^H. In row i=2H+r the coefficient of f_a is

    c (X-eta kappa) alpha_a a^(2H+r)
       =c (X-eta kappa) alpha_a a^r,

because a^(2H)=1. Its k-row determinant contributes a constant times

    (X-eta kappa)^k product_(a in I) alpha_a Vand(I).

Put N(x)=(x^H-epsilon)(x^H-z). The partly confluent Vandermonde
for C contributes, up to a sign depending only on k,

    Vand(A union D) product_(a in I) a N'(a) Vand(I).

The quantity a N'(a)=H epsilon(epsilon-z) is independent of a and
nonzero. Every other factor is independent of I. Summing gives

    det J_n=u_k (X-eta kappa)^(H+k)
              sum_(I subset A, |I|=k) product_I alpha_a Vand(I)^2.

The last sum is the ordinary Cauchy--Binet expansion of
det(h_(i+j))_(i,j<k)=L_k(q_0). This proves the identity, including
k=0. Its scalar u_k is nonzero, even when L_k itself vanishes.

## Specialized valuations and their limit

Applying F_0 to rows i>=2H is a unit triangular row operation. At
q=q_0+t, each such row has zero constant coefficient. Factoring one t
from each of its k bottom rows gives

    coefficient of t^k in W_(2H+k)(q_0+t,X)=det J_(2H+k)(X).

For a rational specialization q=a/2 and m=ord_p(a/2), the generic
divisor Phi_m(q)^k holds by
[[theory/g1_tower/L1465_three_phase_hankel_content/_proof|the cyclotomic multiplicity calculation]],
since its exponent e_m(6m+k) is k for 0<=k<=3m. Its monic quotient
is integral. Here Phi_m(a,2)=2^phi_Euler(m)Phi_m(a/2), so its
p-valuation is unchanged by the dyadic clearing factor. Also Phi_m
has a simple root q_0 modulo p. Dividing
the displayed coefficient by Phi_m'(q_0)^k identifies the reduction
of this quotient at q_0, coefficientwise in X.

If L_k(q_0) is nonzero, that quotient has p-content zero. If it is
zero, every quotient coefficient vanishes modulo p. With
s=v_p(Phi_m(a,2)), this proves respectively exact content ks and
content at least ks+1. In the second case no upper bound follows:
higher vanishing or additional prime powers have not been counted.
The conclusion concerns X-content. When p does not divide a, the
bank substitution X=-a^d M preserves it.

The determinant L_2 and L_3 vanish identically: the first two rows
of their homogeneous moment matrices are proportional, since
h_0,h_1,h_2,h_3 form a geometric progression. Other zeros can depend
on the selected residue root. In particular at p=29,m=7 the six
primitive roots, ordered as powers of 16, are 16,24,7,25,23,20;
L_7 vanishes at the first only. At p=71 the selected root is 37
and L_7 is nonzero. The [evidence](evidence/main.py) checks these
small minors and their formal-X confluent determinants.

For the explicit polynomial F of
[[theory/g1_tower/three_phase_arithmetic/L3051_nonresonant_fourier_defects/_proof|the zero-order Fourier support condition]],

    gcd(3^7-2^7,F(2^7))=1,
    3^7-2^7=2059=29*71.

Thus the zero-order support omits this selected-root mechanism. It does
not follow that the total first-confluent surplus is quadratic: the
support of the primes and their weights are different questions.

## Controls and integrality

Both signs change only nonzero Fourier weights and the center
eta kappa. The argument also applies at q=5/2; it uses no coefficient
inequality specific to 3. The concrete residues 16 and 37 and the
polynomial F comparison are the 3-specific inputs. This is a formal
polynomial argument. It has no positive integer orbit premise, and
does not prove a cofinal primitive margin or exclude any orbit.
