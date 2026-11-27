---
name: theory/models_computation/L12342_native_full_conductor/_proof
title: "Proof of L12342"
desc: "Complete original-source algebra and price for the stated native interpolation construction."
tags: []
sources: []
created: 2026-10-29T09:50:00Z
updated: 2026-10-29T09:50:00Z
---

# Proof of L12342

Author-recorded proof of the [precise statement](_index.md); no independent
verification tier is asserted.

Fix one positive ordinary original N and its literal shortcut orbit for
a=3 or5, b=1 or-1, keeping positive states where the signed control is used.
Write e_j=x_j mod2 and o_j for the cumulative odd count. Either choose

```text
z_j=x_j,       f_j=e_j*((a-1)*x_j+b),
```

or choose the complete normalized sequence

```text
z_j=x_j/a^o_j, f_j=b*e_j/a^o_(j+1).
```

Both satisfy 2z_(j+1)=z_j+f_j and z_0=N. All z_j,f_j belong to
Z_(2), and both reduce modulo2 to the same e_j. Put m=2d and
E=sum_(j<m)f_j X^j. At a unit parity order

```text
det(e_(i+j+1))_(0<=i,j<d) = 1 mod2,                 (Q1)
```

the balanced contact space has an exact original-image coordinate system,
with odd clearing only. Its two images are the slope u=A(2) and complete
endpoint quotient v=(N A(2)+P(2))/2^m. In particular every coprime odd
u,v gives a primitive original pair (u,2^m v-Nu), nonzero value2^m v,
and exact primitive conductor m. The entire polynomial coefficient bill,
including odd clearing and original content, is the explicit norm F_d(u,v).

## Exact interpolation and the complete endpoint

For A=sum_(j=0)^d A_j X^j set P=(AE) modX^m. Contact with deg P<=d
imposes d-1 equations at coefficients k=d+1,...,m-1. Telescoping the
complete native identity gives, for any coefficients in Z_(2),

```text
N A(2)+P(2)=2^m sum_(j=0)^d A_j z_(m-j).            (Q2)
```

No terminal correction or growing odd denominator is omitted. Prescribing
the two images u,v is the following square system for d+1 coefficients:

```text
sum_j A_j f_(k-j)=0,                d+1<=k<m,
sum_j A_j 2^j=u,
sum_j A_j z_(m-j)=v.                               (Q3)
```

Its matrix has entries in Z_(2). Modulo2 the second row prescribes A_0.
After fixing A_0, the remaining d equations have columns A_1,...,A_d
and rows k=d+1,...,m, the last supplied by the endpoint row. Reversing
these columns gives exactly (e_(i+j+1))_(0<=i,j<d). By (Q1) the
determinant of (Q3) is odd in Z_(2). Hence (Q3) is invertible over Q
and its inverse is over Z_(2).

Let Q0=(A0,P0) and Q1=(A1,P1) be the rational solutions with images
(u,v)=(1,0),(0,1). Their coefficient denominators are odd. Every balanced
rational contact pair is uniquely u Q0+v Q1; arbitrary rational u,v
are allowed for describing the space. Integer u,v admit odd coefficient
clearing. This is an exact low-degree interpolation, not a height bound.

The full integral contact lattice has rank two. It is saturated as the
kernel of the cleared contact equations. Localizing at2 gives the whole
Z_(2) contact lattice, since all clearing denominators are odd. For an
integral basis R1=(A1,P1),R2=(A2,P2), the polynomial determinant has
degree at most m and vanishes to order m, so it is kappa X^m. Its image
determinant is

```text
alpha1*k2-alpha2*k1=kappa,
alpha_i=A_i(2), k_i=(N A_i(2)+P_i(2))/2^m.           (Q4)
```

Each k_i is an integer: it is in Z_(2) by (Q2) and is an integer divided
by2^m. The image is all Z_(2)^2 by (Q3), so kappa is odd. Exactly one
of R1,R2,R1+R2 has alpha,k both odd. Thus cofinal unit orders do supply
a full-conductor selection from the whole contact lattice. They still do
not force the head of the particular reduced-basis differential or scalar
bordered determinant to be odd.

## Exact primitive content and the paid norm

For rational polynomials put ||A||_2=sum_j |A_j|2^j and define

```text
F_d(u,v)=N ||u A0+v A1||_2+||u P0+v P1||_2.         (Q5)
```

This is a norm on R^2 because (Q3) is injective. Choose coprime odd
integers u,v and clear the least coefficient denominator D in
R=u Q0+v Q1. The clearing D is odd. The coefficient vector of D R is
primitive: any coefficient gcd g divides both integer images D u,D v,
hence divides D; if g>1 then D/g is a smaller integral clearing, a
contradiction. Its full original affine pair is

```text
D*(u,2^m v-Nu),
gcd(Du,D(2^m v-Nu))=D.                             (Q6)
```

The second equality uses gcd(u,v)=1 and u odd. Dividing this actual
original content, not a guessed polynomial content, yields precisely
(u,2^m v-Nu), with exact value2^m v and exact valuation m. The integer
polynomial bill before the refund is D F_d(u,v); the completely refunded
bill is F_d(u,v). This does not discard D: the equality of the actual
original gcd to D is what authorizes the refund.

The odd-coset minimum

```text
mu_(N,d)=min_(u,v odd integers) F_d(u,v)              (Q7)
```

exists by coercivity. A minimizer has gcd(u,v)=1, since any larger common
odd divisor would decrease the norm. Moreover

```text
F_d(u,v)>=N|u|+|2^m v-Nu|>=2^m |v|>=2^m.           (Q8)
```

This arithmetic lower bound is the floor to contradict under a forbidden
source hypothesis. It is not an objection to a conditional contradiction
proof. The first minimum is over the full rational balanced contact space
with odd original images and exact conductor m. It is not a minimum over
all possible native generation rules, other degree allocations, or extra
valuation in even quotient v.
