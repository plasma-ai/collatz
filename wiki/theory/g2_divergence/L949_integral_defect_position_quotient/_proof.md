---
name: theory/g2_divergence/L949_integral_defect_position_quotient/_proof
title: Proof of the integral defect quotient
desc: |
  The whole cross polynomial determines all quotient congruences.
  Unit leading and constant coefficients pay an integral section,
  and the reciprocal weight pays a transported selector.
tags: []
sources: []
created: 2026-10-21T13:44:56Z
updated: 2026-10-21T13:44:56Z
---

# Proof of the integral defect quotient

***

Use the notation of the [statement](_index.md). All truncations
include their indicated endpoint. Since G(0)=1, formal division
by G preserves integer coefficients. Since its leading coefficient
is a unit, polynomial division by G also preserves integrality.
These are different operations and both are needed.

For Q of degree at most 2r, the change in the order window is exactly

```text
M_h Q=M_0 Q+delta(0,...,0,q_0,...,q_h),               (1)
```

where M_0 is the matrix of F0, without any defect. Indeed its
changed entry satisfies 2r+1+i-k=3r-h, or k=i-(r-h-1).
The notation M_0 in this proof always means the unmodified matrix;
the defect at h=0 is still a modification of it.

## The entire cross polynomial

Suppose Q is in Kh and set A=trunc_h Q and P=trunc_(2r)(QF0).
Then, as a formal congruence,

```text
QF0-P=-delta X^N A modulo X^(3r+1).
```

Multiplication by G and GF0=J modulo X^(3r+1) give

```text
QJ-PG=X^N[-delta trunc_h(GA)+bX^(h+1)]               (2)
```

for one integer b. Both products on the left have degree at most
3r+1. Thus the degree 3r+1 coefficient is the only coefficient
not already fixed by the congruence; none is discarded. Reducing
(2) modulo G gives W=rem_G(U_h B). If Q is integral, W is
integral, so every defining congruence of L_h is necessary.

Conversely, take any z in L_h. The stated W_z is integral and
the stated Q_z has initial coefficients A_z. Its degree is at most
e+h<=2r. By construction Q_z J-X^N B_z is divisible by G.
Its quotient P is integral and has degree at most 2r. Dividing
this identity formally by G gives

```text
Q_z F0-P=X^N B_z/G modulo X^(3r+1).
```

Since B_z/G=-delta A_z modulo X^(h+1), the coefficients on
[2r+1,3r] are precisely those required by (1). Thus Q_z is in
Kh. This proves sufficiency of every congruence and pays the lift.

For an arbitrary Q in Kh with these parameters, Q-Q_z is divisible
by G in Z[X]. The equality of their first h+1 coefficients and
G(0)=1 make its quotient divisible by X^(h+1). The degree limit
then gives exactly the free S in the statement. Conversely every
such free term is in Kh: its base product has numerator of degree
at most e+r-1=2r, and its first h+1 coefficients vanish.
The parameter b is unique in (2), so this decomposition is unique.

The quotient of Kh by these free shifts is therefore isomorphic
to L_h as an abelian group. In particular the free shifts are
saturated in Kh, a conclusion of the integral construction rather
than an assumed property. The lattice L_h contains d Z^(h+2)
and hence has rank h+2. Together with its r-h-1 free shifts,
Kh has rank r+1.

Evaluation of (2) at 1 yields J(1)Q(1)=B_z(1). Here J(1)
is nonzero because G(1)=0 and G,J are coprime. The free shifts
have sum zero, so this is the full quotient character.

## Denominators and an exact basis algorithm

Multiplication by X is an automorphism of the free abelian group
Z[X]/(G). Its inverse is the integral polynomial

```text
-(G-1)/X modulo G.
```

Indeed multiplying it by X gives 1 modulo G. Thus multiplication
by X or its inverse preserves the least denominator of a rational
class in this group. The least denominator of U_h is consequently
independent of h, and gcd(d, coefficients of u_h)=1.

Let C be the e by (h+2) integer matrix whose columns are
rem_G(u_h B_z) for the coordinate unit parameters z. Then
L_h={z in Z^(h+2): Cz=0 modulo d}. The following terminating
algorithm supplies a basis without a saturation assumption. Begin
with a basis matrix B=I, whose columns span the current parameter
lattice. For each row c of C, form w=cB. If w=0 modulo d,
leave B unchanged. Otherwise use successive extended gcd operations
to find a unimodular V with

```text
w V=(s,0,...,0),  s=gcd(w_1,...,w_(h+2))>0.
```

One may first reduce the entries of w modulo d; this preserves
exactly the congruence being intersected.
Replace B by B V diag(d/gcd(d,s),1,...,1). A coordinate vector
in the old basis satisfies the new congruence precisely when its
first coordinate in this transformed basis is divisible by the
displayed factor. This proves the invariant that B spans exactly
the intersection of all processed congruences. After e rows it
spans L_h. Integral column Hermite reductions may be inserted;
they are unimodular basis changes and preserve the invariant.
The index is the product of the displayed factors. Neither that
product nor this basis algorithm is used to assert a height bound.

## A paid triangular transport

Let k=Q*(0). Membership of Q* in the final-defect kernel gives
M_0 Q*=-delta0 k e_last. All polynomials G T with deg T<=r-1
lie in the unmodified kernel, since deg JT<=2r. Put

```text
T_h=trunc_h((epsilon k X^h-Q*)/G).
```

The polynomial Q_h=Q*+G T_h is integral, has degree at most
max(deg Q*,e+h)<=2r, and has initial jet epsilon k X^h.
Equation (1) now gives M_h Q_h=0 because delta epsilon=delta0.
Also Q_h(1)=Q*(1).

Writing H*=H(Q*), each coefficient of trunc_h(Q*/G) is bounded
by I_h H*. Also trunc_h(X^h/G)=X^h. Consequently

```text
H(T_h)<=H*(|epsilon|+I_h),
H(Q_h)<=H*[1+W(G)(|epsilon|+I_h)].                    (3)
```

This bounds every original coefficient after reconstruction. If a
prime does not divide Q*(1), it does not divide Q_h(1); the same
prime is retained without any rational normalization.

This transport alone does not produce a full span when h>0.
As a rational map on the final-defect kernel, its kernel is exactly
G times the polynomials of degree at most h with zero constant
coefficient, namely span(XG,...,X^hG). To see this, an output of
zero forces Q* divisible by G; final-defect membership then forces
k=0, and the correction removes exactly the quotient's first
h+1 coefficients. Thus the image dimension is r+1-h. The
[[theory/g2_divergence/L950_surplus_defect_selection/_proof|literal
application restores the missing directions by backward shifts]].

**Verification record.** Complete elementary author argument. The
finite controls on L950 test both the congruence construction and
the original coefficient equations; they supply no independent tier.
