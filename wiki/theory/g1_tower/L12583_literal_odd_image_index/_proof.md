---
name: theory/g1_tower/L12583_literal_odd_image_index/_proof
title: "Literal point images can have unbounded odd index \u2014 proof"
desc: |
  A complete four-dimensional native lattice has normalized point-image index 2^(6+2r)(2^r-1)^2.
tags: []
sources: []
created: 2026-10-30T08:26:28Z
updated: 2026-10-30T08:48:11Z
---

# Literal point images can have unbounded odd index — proof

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

For any integer r>=1 put H=2^r, a=H-1, b=Ha and d=H^2 a. At m4 take the complete
literal prefix

    (c0,...,c5)=(a,0,b,0,0,d).

Its three even blocks have length r, at odd indices0,2,5. Its cumulative
sums plus1 are H,H,H^2,H^2,H^2,H^3. In Y=X-a coordinates the ENTIRE
native integral lattice has the basis

    Y^2-b z^2 Y,
    zY^2-aY+ab z^2,
    z^2Y^2,
    zY-bz^3.                                     (OB)

To see completeness, write A=Q0+Q1Y+Q2Y^2. The caps persist under the
translation. Write Q1=x0+x1 z+x2 z^2 and Q2=y0+y1 z+y2 z^2. The order4
and order5 contact equations are

    b x2+b^2 y0=0,    d x0+b^2 y1=0.

Thus x2=-b y0 and x0=-a y1, with y0,y1,y2,x1 arbitrary integers. Lower
contact rows give Q0=ab y1 z^2-b x1 z^3. This proves (OB) integrally;
it is not a finite-index sublattice or a rational nullspace.

The normalized point rows in Y coordinates are

    (0,4b,9), (12ab,9a,6), (0,0,4), (-8b,-6,0).

Translation to X acts on these normalized coordinates by an integral
unimodular triangular matrix. The absolute nonzero maximal minors are
192ab^2,192b^2,128b^2, so the index is

    64 b^2 = 2^(6+2r)(2^r-1)^2.                  (OI)

In particular r3 gives index200704=2^12*49. The odd index is unbounded.
The shared evidence checks the full basis against native HNF and all maximal minors for r1 through12.

This counterexample decides a simplification of the whole
image, not the supplier. Indeed z^2(X-a)^2 in (OB) is positive at every
negative X and has full price rho^2 H^2. It is within the bare allowance
(1+a+rho^2 b)^2(4/3)^3. The source mass can pay for these odd factors.
The example is finite literal data, not a divergent integer orbit.

The argument is author-recorded. [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|The shared evidence checks the finite constructions and exact arithmetic at their stated scope]].
