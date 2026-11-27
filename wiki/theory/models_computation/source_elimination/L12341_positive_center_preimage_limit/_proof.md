---
name: theory/models_computation/source_elimination/L12341_positive_center_preimage_limit/_proof
title: "Positive-center preimage limit at an actual cut: proof"
desc: "All positive-center preimage parameters fail to pay two fixed ordinary originals at their first actual cut, with a guarded positive control."
tags: []
sources: []
created: 2026-10-29T10:30:00Z
updated: 2026-10-29T10:30:00Z
---

# Positive-center preimage limit at an actual cut: proof

***

## Conventions and fixed originals

Use T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n. Shifted
inverse letters are E(H)=2H-1 and O(H)=2H/3, read in written order.
Native means every division gives an integer with physical state H-1>0.
A canonical rank is positive, even and not divisible by3. Payment always
means Q<R against the unchanged original.

For j in {25,j_star}, define

    j_star=j*=1459496671757834122103436258709470307111638647474261862182822545006511862668855,
    D=3^23=94143178827, C0=452462283127,
    N=181549864782+188286357654*j,
    n=(2^(N+36)-C0)/D, R=n+1,
    H0=2^(N+2)-4, B=(2^(N+7)-209)/81.

These ordinary sources and the actual entrance are established in
[[theory/models_computation/source_elimination/L11642_finite_departure_endpoint_decoder/_index|L11642]].
They satisfy 2^(N-3)<R<2^N, R=12 modulo16, R=1 modulo3,
B=24 modulo27 and 2R<B<2^(N+1). The direct native inverse entry
O^4 E at H0 equals B. The original source reaches H0-1 at clock34.
The exact shared input is
`wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/late_boundary/assets/fixed_source.json`.


## Native guard and complete height reduction

Use the actual first cut Hs=T(n)+1=3R/2. For a>=1, the native E^(2a)O lift gives

    Qa=4^a n+(4^a+2)/3.

It is the ordinary odd-preimage family, with Qa=4R-2 at a=1. To acquire
more reserve, use the expanding inverse EO cycle centered at 2 and then
normalize. Put b=2a and consider all

    W=E^b O (EO)^v O^w, b>=2 even, v,w>=0,
    Q=(2/3)^w [2+(4/3)^v(2^b n+(2^b-4)/3)].        (8)

The full native guard is

    2^b(3n+1) = 4-2*3^(v+1)*4^(-v)
                     modulo 3^(v+w+1).             (9)

Reducing to w=0 gives the prefix guard. The endpoint ends O and is even.
If b>=w, its coefficient on n is at least (4/3)^(b+v)>=16/9, while
its remaining constant is positive. Since n>=2, it exceeds n+1=R.
Thus a payer needs b<w. Its final binary valuation gives w<=N-2,
so b<w<N. This is a complete price bound, not a heuristic exponent cutoff.

Lift the prefix target 4/(3n+1) until its least b reaches N, cutting off
v. For each earlier v, lift the target in (9) until its least b reaches N,
cutting off w. Test all earlier representatives 2<=b<w. There are none
on either j* or j25. The outer cutoffs are v=187 and v=28 respectively;
215 inner certificates have largest w cutoff 188. This closes all
a>=1,v,w>=0 in (8) on these two sources.

This construction really can pay elsewhere. At j=156 it has b=2,v=1,w=5,
recovering Guard B, with the required exponent retained by the same lift
procedure. That is a positive control for both the decoder and the pricing.
The source clock here is 1 and the donor clock is b+1+2v+w. Its exact price
for general word coefficients is

    2dD(R-Q)=(2d-3u)2^(N+36)
                  +(2d-3u)(D-C0)+2D beta.           (10)

The positive-center and negative-center obstructions have different actual
entries and do not imply each other. Neither covers arbitrary actual cuts.


## Ordinary integrality and controls

The final native positive endpoint is divisible by2^(w+1); this is
where an ordinary positive integer supplies the binary height bound.
A 2-adic endpoint alone supplies no such bound. The exact source divisor
D is retained in every modular reduction. The cutoff computation uses
monotone least roots of fixed targets and enumerates every representative
below the necessary price bound; it is not a bounded-word search.

The 3x-1 and 5x+1 odd inverses are (2H+2)/3 and (2H+2)/5.
Their positive cycles do not retain both this center2 formula and this
3x+1 source congruence. All four control cycles are replayed with their
own formulas by the shared evidence. No forced termination is inferred
from admission alone.
