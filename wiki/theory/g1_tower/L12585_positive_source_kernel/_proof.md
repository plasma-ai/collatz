---
name: theory/g1_tower/L12585_positive_source_kernel/_proof
title: "A positive integral quotient parametrizes source capture \u2014 proof"
desc: |
  The quotient (F+C)/(2-3z) has positive integer coefficients and reconstructs the entire selected-zero kernel.
tags: []
sources: []
created: 2026-10-30T08:26:28Z
updated: 2026-10-30T08:26:28Z
---

# A positive integral quotient parametrizes source capture — proof

***

Put rho=2/3, N=2m-2 and

    A=P0+P1 X+P2 X^2,
    deg(P0,P1,P2)<=(m-1,m-2,m-2),
    A(z,F)=O(z^N),
    ||A||_w=sum_(j,a)|P_j[a]|rho^a.

Write Lambda_m for this native integral contact lattice, and gamma=log2(4/3).
For a binary word, a complete even block of length r after E earlier even
letters and at odd ordinal j contributes c_j=2^E(2^r-1); c_j=0 if no block
occurs there. These are its complete literal coefficients.

These are the native integral contact forms. The fixed positive cone means
(P0(rho),-P1(rho),P2(rho)) is coordinatewise nonnegative and nonzero.
It is sufficient for selection at every negative argument -C with C>0.

For an ordinary positive integer C with c_j>=0 and F(rho)=-C in Q_2,
define the formal series

    G_C(z)=(F(z)+C)/(2-3z)=sum g_j z^j.

Then every g_j is a positive ordinary integer, and

    g_j=(3^j C+sum_(k<=j)c_k 2^k 3^(j-k))/2^(j+1),
    rho^j g_j=(C+F_<=j(rho))/2.                  (GQ)

The numerator in (GQ) is an ordinary integer. The source identity makes
it divisible by2^(j+1), because the omitted tail starts at j+1 in
2-adic order. Positivity follows from C>0 and c_j>=0. For every N,

    ||G_<N||_w
      =(N C+sum_(k<N)(N-k)c_k rho^k)/2
      <= (N/2)(C+F_<N(rho)).                    (GM)

Consequently polynomial real mass gives polynomial weighted mass of G,
and of the truncated convolution GF. There is no asymptotic ordinary
integrality inference from a finite realizer: (GQ) uses one fixed
ordinary C and its full source identity.

## The entire selected-zero module

Define S_m={A native: A(rho,-C)=0}. A native form belongs to S_m iff it has the integral representation

    A=(X+C)(D0+D1 X)+(3z-2)B,                   (SK)

where deg D0,deg D1,deg B <=m-2, and

    B=G_C(D0+D1F) mod z^N,    N=2m-2.          (SH)

Indeed divide A by the monic polynomial X+C:

    D1=P2, D0=P1-C P2,
    A-(X+C)(D0+D1 X)=P0-C P1+C^2P2.

Selected-zero means that the last integer polynomial vanishes at rho.
It is therefore integrally divisible by the primitive polynomial 3z-2;
the quotient B has degree at mostm-2. Conversely (SK) vanishes at
(rho,-C). On substituting X=F, (SK) becomes

    (3z-2)[B-G_C(D0+D1F)].

Its order is the bracket's order, so native contact is exactly (SH).
There is no division of source values, no free extra contact and no
discarded convolution tail in this calculation.

Thus S_m can be reconstructed as the complete integer kernel of the
rows of G_C D0+(G_C F)D1 in degrees m-1 throughN-1. The lower rows
then determine B. Every coefficient of D0,D1 remains free subject to
those rows; this is not a prescribed-head or prescribed-point module.

The shared evidence checks the identities and equality of the entire reconstructed module with scalar HNF kernels at C4099,m4, C28,m12, and the two-point nonliteral source C3,m20. Their ranks are3,11,19. These finite cases do not supply a selected-price theorem.

The argument is author-recorded. [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|The shared evidence checks the finite constructions and exact arithmetic at their stated scope]].
