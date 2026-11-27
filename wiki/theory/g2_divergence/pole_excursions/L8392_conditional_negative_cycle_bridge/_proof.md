---
name: theory/g2_divergence/pole_excursions/L8392_conditional_negative_cycle_bridge/_proof
title: "An explicit negative-cycle bridge would contract the original source: proof"
desc: "Exact argument with ordinary guards, controls, and limitations."
tags: []
sources: []
created: 2026-10-27T21:49:07Z
updated: 2026-10-28T00:28:46Z
---

# An explicit negative-cycle bridge would contract the original source: proof

***

All affine words use F_W(x)=(3^{O_W}x+C_W)/2^{|W|}, with C_W>=0.
Let B0 be the retained original 36-bit input word of weight 23 and U its
11-bit, weight-7 negative-cycle word. F_U(-17)=-17. The research page
specifies these words by their retained exact asset and the complete recipe;
they are also read by the evidence from that declared public dependency.

Define H as the suffix of whole(0)'s input after B0 U^65, followed by
E(-208,134), E(-44,200), six E(-203,120), and E(-203,62). It ends at
the first inherited -202 entry. Its exact data are |H|=2239, O_H=1365.
The supplied ordinary prefix is B0 U^q H. Its current state X must satisfy
2^25 dividing X+202 and u=(X+202)/2^14-1>0. These are the inherited
guard and positivity hypotheses, for example supplied by the subsequent
700-odd companion burst in the retained family.

Put

    w=(F_H(-17)+202)/2^14-1=N/2^2251,
    N odd, -1<w<-1/2.

The asset shadow.json retains N and the denominator exactly, and the
checker reconstructs them from H. If x is the actual source state after
B0 U^q, then

    u-w=(3^1365/2^2253)(x+17),
    v3(u-w)>=7q+1365.

The latter follows from x+17=(3^7/2^11)^q(F_B0(n)+17).
It is original ternary contact, not a guard chosen on a replacement source.
For the 17346-bit witness its valuation is exactly 9004, exceeding the
forced 8988. The exact endpoint problem is

    V in {0,1}^2251, F_V(c)=w,
    c in {-17,-25,-37,-55,-82,-41,-61,-91,-136,-68,-34}.

Equivalently, 3^a c+C_V=N where a is the number of ones in V.
The word need not follow native negative parities. Its inverse will follow
literal ordinary parities on the positive source if it exists.

## Complete original contraction, conditional on the endpoint equation

The ternary contact makes the inverse endpoint
v=c+(2^2251/3^a)(u-w) integral whenever 7q+1365>=a.
Let j=floor((1365-a)/7), r=1365-a-7j, so 0<=r<=6.
Reverse k=q+j native cycle repetitions at phase c. Since a<=2251,
q>=127 ensures k>=0. Every further ternary guard follows from
7q+1365>=a+7k. Each phase's native cycle has length 11 and weight 7.

Final integrality implies integrality of every intermediate inverse value:
once a power of 3 occurs in a reduced denominator, either inverse branch
preserves or increases it. Each integral inverse branch from a positive
integer is positive; even preimages 2x are even and odd preimages
(2x-1)/3 are odd. Thus these are ordinary positive histories, merging via
the shortening in L8390 with the original orbit. No formal infinite source
is used.

Since C_V>=0 and |c|<=136, the checked exact inequality
136*3^1415<|N| forces a>=1416. Combining every original prefix and
inverse multiplier, with P_B0=3^23/2^36, gives

    alpha=P_B0*3^r*2^(11j-2)
         <=3^28/2^126<2^-81.

At a=1416, j=-8 and r=5, giving the displayed maximum. Increasing a
decreases the factor by 1/3 until a remainder boundary; there its ratio
is 3^6/2^11<1. This proves the bound for every possible odd count.
The original U^q contribution has canceled in this full calculation.

For direct size control define
eta=(C_B0+17*2^36)/3^23. Exact arithmetic gives 0<eta<2^20.
The final ancestor is a0=c+alpha(n+eta). Its positivity was established
by literal inverse steps; c<=-17 and alpha*eta<1 give a0<n.
Finite ordinary merging transfers divergence and H2. On divergent
orbits kappa(a0)=alpha*kappa(n). The contraction is therefore of the
original source, not just a local phase or an unpaid affine root.

## Endpoint restrictions and complete decision

No word from -1 reaches w: all odd steps fix -1; the first even gives
-1/2, and both affine branches preserve [-1/2,infinity).
The greedy ternary inverse from w takes O,E,O and reaches residue 0
mod3 with a nontrivial dyadic denominator. Its all-even remainder cannot
reach a listed cycle point.

Exact dynamic programming, retaining every allowed inverse state within
[-16,0), dies after 13 steps with peak 6 states. Within [-256,0), it dies
after 33 with peak 33. Both have required depth 2251; the 50000-state
ceiling is never reached. With state b/2^d, the inverse-even numerator
at denominator 2^{d-1} is b; the inverse-odd numerator is
(b-2^{d-1})/3 when integral. No beam or numerical rounding is used.
Any bridge must therefore leave the larger strip below -256.

A native prefix on the negative cycle may be removed by changing phase c.
The first nonnative bit gives denominator 2, and every subsequent affine
branch doubles its exact dyadic denominator. The odd numerator of w
therefore reduces any such bridge to length exactly 2251.
[[theory/g2_divergence/pole_excursions/L8395_known_cycle_bridge_exclusion/_index|The complete carry decision rejects every odd count at every allowed phase]], so the endpoint equation has no solution. The bounded strips alone
do not prove this; the complete decision and denominator reduction do.
The conditional contraction above remains valid, with an unsatisfiable
endpoint hypothesis. Other contacts and actual-source coverage are distinct
questions.

The unchanged native U fixed-point residual, scaled by 2^11, is
0 for 3x+1, -4726 for 3x-1, and -1266686 for 5x+1. Thus the padding
cancellation used above fails unchanged in both controls. This is an
author-recorded conditional theorem, not a smaller keystone claim.
