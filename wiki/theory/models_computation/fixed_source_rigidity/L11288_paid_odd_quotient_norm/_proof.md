---
name: theory/models_computation/fixed_source_rigidity/L11288_paid_odd_quotient_norm/_proof
title: "L11288: proof"
desc: "Rational contact coordinates parameterize every odd original slope and odd value quotient, with all clearing and affine content paid and an exact finite norm minimization."
tags: []
sources: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T07:00:00Z
---

# L11288: proof

***

Use [[theory/models_computation/fixed_source_rigidity/L11287_unit_contact_conductor/_index|L11287 for the saturated basis, integer images and odd determinant]]. Write m=2d, beta=q/p, y0=(aN+b)/h, a>0 odd, h>0, N>0, b>=0, and C_s=q^s*y_s-p^s*y0>=0. For R=(A,P), put B_s(R)=p^d[p*y_s*H_beta(A)+c*H_beta(P)]. With the images (alpha_i,k_i) from that claim, put

    Delta=alpha_1 k_2-alpha_2 k_1=p c kappa,
    Q_0=(k_2 R_1-k_1 R_2)/Delta,
    Q_1=(-alpha_2 R_1+alpha_1 R_2)/Delta.

Their local (alpha,k) images are (1,0),(0,1). These are rational contact
pairs; Delta is odd, and every denominator is retained. Write
h_odd=h/2^v2(h) and K=(s+m)v2(q)+v2(h). The rational pairs

    V_0=Q_0/(a p^s),  V_1=Q_1/h_odd                (J9)

have *original* (slope, value/2^K) images (1,0),(0,1). Thus

    V(u,v)=u V_0+v V_1

has original affine image (u,2^K v-Nu). Every rational contact pair with
an integral original slope and integral value quotient arises uniquely
this way. Its coefficient denominators are odd, and their common
denominator divides

    |p c kappa| lcm(a p^s,h_odd).

This does not mean that their coefficient magnitudes are small.

The completely paid original polynomial cost of this normalized lift is

    F_(N,s,d)(u,v)=h q^s B_s(V(u,v)).                (J10)

It is a genuine norm on R^2: the coefficient weights are positive, and
the two rational basis pairs are independent. Consider the exact odd
coset minimum

    mu_(N,s,d)=min_(u,v odd integers) F_(N,s,d)(u,v). (J11)

The minimum exists by coercivity. A minimizing (u,v) has gcd(u,v)=1:
dividing a common odd divisor preserves this coset and strictly lowers
the norm. Hence gcd(u,2^K v-Nu)=1. Clear the least positive coefficient
denominator D of V(u,v). It is odd, the resulting coefficient pair is
primitive, and its complete original affine gcd is exactly D. If the
coefficient pair had gcd g>1, the coprime original image would force
g|D and D/g would clear its denominators, contradicting minimality.
Consequently (J10) is exactly the cost after clearing coefficients and
dividing all affine content. No clearing charge was omitted or counted
twice. The normalized form has nonzero value 2^K v, with exact valuation
K, and

    mu_(N,s,d) >= |uN|+|2^K v-Nu| >= 2^K |v| >= 2^K. (J12)

This optimization is over the fixed degree-d contact space and exact
conductor K, with an odd primitive slope. It is not a minimum over all
degrees, unbalanced spaces, additional accidental valuation, or every
admissible generated form. Those broader optimizations have not been
silently identified with (J11).

## Exact finite minimization

Clear a common odd denominator of V_0,V_1 and multiply their coefficient
columns by the positive integer weights in B_s. This gives two integral
weighted vectors z_0,z_1. LLL is used only for a unimodular change of
coordinates, transporting the original parity target (1,1) to some
nonzero epsilon in F_2^2. One of the three nonzero parity representatives
gives an incumbent R in weighted L1 norm.

Write A=<z_0,z_0>, B=<z_0,z_1>, C=<z_1,z_1> and D_G=A C-B^2>0.
Any coefficient vector (x,z) with norm no greater than R obeys

    |z| <= floor(sqrt(R^2 A/D_G)),

by the orthogonal projection lower bound for its squared L2 norm. For
each integer z of the required parity in this finite interval, the L1
cost as a function of x is convex and piecewise linear. Its only
breakpoints are -z z_(1,j)/z_(0,j) where z_(0,j)!=0. A minimum over
x of the required parity occurs at a nearest parity integer on one
side of some breakpoint (including a flat minimum interval). Enumerate
those neighbors and retain the least cost. This is exhaustive; LLL
supplies no assertion of optimality. Divide by the common denominator
and apply the h q^s factor only at the end.

This finite optimization proves no asymptotic height bound. The positive 3/2 control satisfies all its algebra and retains its full price.
