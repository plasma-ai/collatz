---
name: theory/g2_divergence/L4572_binary_padic_affine_rigidity/_proof
title: "Proof: Finite cylinder moments force identity or complement"
desc: "The first two moments of the finite cylinder representatives determine the normalized affine map, because averaging loses fewer valuation bits than the denominator supplies."
tags: []
sources: []
created: 2026-10-27T23:45:00Z
updated: 2026-10-27T23:45:00Z
---

# Proof: Finite cylinder moments force identity or complement

***

Write U(s)=(1-rho) sum s_i rho^i. If two binary tapes first differ
at position m, the difference of their values has 2-adic valuation
vm: its leading coefficient is a unit and every later term has at
least v additional bits. In particular U is injective and the
nonzero distances in C are exactly Q^-m for m>=0. The set C is
compact, as the continuous image of the compact binary product.

Both 0 and 1 belong to C. If chi(z)=alpha z+beta embeds C into C,
the distance of chi(0) and chi(1) shows that v_2(alpha)=vj for an
integer j>=0. All image points have the same first j digits, so
chi(C) lies in one cylinder r_w+rho^j C. Normalize to

```text
psi(z)=(chi(z)-r_w)/rho^j=A z+B.
```

Here A is a 2-adic unit, B is integral and psi is an isometric
self-embedding of C. Such an embedding of a compact metric space
is surjective. Indeed, if x is outside its image, its distance from
the compact image is some epsilon>0. For n>m, isometry gives
d(psi^m(x),psi^n(x))=d(x,psi^(n-m)(x))>=epsilon, contradicting
compactness. Thus psi permutes the length-n cylinders for every n.

Let r_u be the canonical representative of a length-n cylinder,
with all later digits zero. A cylinder permutation pi satisfies

```text
psi(r_u)-r_pi(u) in Q^n Z_2.
```

The exact finite mean and variance of these 2^n rational numbers are

```text
m_n = 2^-n sum r_u = (1-rho^n)/2,
V_n = 2^-n sum (r_u-m_n)^2
    = (1-rho)(1-rho^(2n))/(4(1+rho)).
```

For completeness, averaging each bit gives mean 1/2; distinct
centered bits have zero average product and each square has average
1/4. Hence V_n=(1-rho)^2 sum_(i<n) rho^(2i)/4, the displayed
geometric expression. These are finite algebraic identities.

Averaging the permutation errors loses at most n valuation bits.
The mean error therefore has valuation at least (v-1)n and tends
to zero. The raw second-moment error has the same lower bound:
the difference of squares is the error times the sum of two integral
numbers. Since v>=2, taking limits in Q_2 gives

```text
A/2+B=1/2,
A^2 V=V,       V=(1-rho)/(4(1+rho)) != 0.
```

The second equality follows by subtracting the squared mean from
the raw second-moment identity. Thus A=1,B=0 or A=-1,B=1.
Undoing normalization gives exactly the two stated forms. Conversely,
prefixing w and optionally complementing every subsequent digit
constructs both embeddings.

## The complete-alphabet control

When Q=2, every z in Z_2 has a binary expansion of the stated type.
Choose s=z modulo 2, set z'=(Pz-(P-2)s)/2 in Z_2, and iterate;
the remaining term (2/P)^n z_n tends to zero. Thus C=Z_2.
Multiplication by 3 preserves C. Its slope has valuation zero, so
a claimed prefix representation would have j=0 and slope 1 or -1,
which is impossible. Correspondingly the error bound (v-1)n is
zero and the moment argument no longer passes to the limit.

## Whole input cylinders and ordinary sources

If a rational affine map sends an entire cylinder
r_u+rho^n C into C, applying the theorem to its restriction gives
a prefix/shift identification or a complemented one. On an ordinary
integer source y>=2 with an infinite binary future, the tail F^n(y)
is an integer greater than one. In the complemented case its image is

```text
y'=r_w+rho^j(1-F^n(y)) < 1,
```

since 0<=r_w<=1-rho^j. It cannot be an integer y'>=2.
The other case gives F^j(y')=F^n(y). This consequence assumes the
whole-cylinder premise. Membership of a single image point in C,
even an ordinary integer point, does not imply that premise.
