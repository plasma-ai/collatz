---
name: theory/models_computation/source_elimination/L12339_four_even_payment_guards/_proof
title: "Two four-even payment guards: proof"
desc: "Two exact congruences give native cheaper canonical mergers at the fourth actual cut, with both clocks retained."
tags: []
sources: []
created: 2026-10-29T10:30:00Z
updated: 2026-10-29T10:30:00Z
---

# Two four-even payment guards: proof

***

Let R be any ordinary positive rank with R=12 mod16. Its actual first four
steps are OOEO, and their shifted endpoint is

    H=(27R+12)/16.

The merger uses this actual source cut directly; no later boundary
assumption is needed.

**Guard A.** If 3^6 divides 64R-43, the native tail

    EE O^3 E O^3 E O^3

gives Q0=(512R-344)/729. To see the complete divisibility, EE O^3 first
gives 2R, the next E O^3 gives 8(4R-1)/27, and the final E O^3 divides
(64R-43)/27 by another 27. The assumed congruence already makes
v3(4R-1)=3. All earlier divisions are consequently native.

**Guard B.** If 3^6 divides 8R-5, the native tail

    O E O EE O E O^6

passes through 3R/2 and 4R-2, and gives Q0=(512R-320)/729. The final
six divisions are precisely the stated full guard; the earlier ones are
native from R=12 mod16 and the guard's implied R=1 mod3.

In both cases Q0 is positive and even and Q0<R. Put s=v3(Q0) and
Q=(2/3)^s Q0. This finite normalization is native, canonical and still
strictly cheaper. It gives the literal identity

    T^4(R-1)=T^(13+s)(Q-1).                        (4)

Finiteness of s uses that Q0 is one positive ordinary integer. A formal
3-adic zero endpoint would not justify this operation.

## Family corollary

For nonnegative integer j set D=3^23, C0=452462283127,
N(j)=181549864782+188286357654*j and
R(j)=(2^(N(j)+36)-C0)/D+1. Native source construction is the one in
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_templates|the fixed-source account]].
Let j_star=j*=1459496671757834122103436258709470307111638647474261862182822545006511862668855.
Put H0=2^(N+2)-4 and P=O^3 E^2 (OOE)^8 O;
its endpoint is H=(27R+12)/16.

For the family, the identity v3(4^m-1)=1+v3(m), with
period P0=2*3^23, gives

    v3(R(j)-R(j'))=1+v3(j-j')       (j!=j').

Indeed v3(4^m-1)=1+v3(m) follows by first checking 3 does not
divide (4^u-1)/3 when 3 does not divide u, then repeatedly cubing
1+3^r*v with 3 not dividing v. Dividing the exponential source
difference by3^23 leaves the displayed valuation.

Guard A is therefore exactly j=7 mod243, and Guard B is j=156 mod243.
At j=0, direct modular reduction gives integrality and R=12 modulo16,
R=1 modulo3. The period preserves integrality; since all N are large,
the residue modulo16 is unchanged as well. The base modular checks at
j7 andj156 establish these two guards, and the valuation formula
extends them to all ordinary j in the classes. Both are outside the
j25 mod27 three-E guard. On j7 and j156, respectively, Q0 is already
canonical. The full H0 words have p=29,e=14. In the exact price
3^p*D*(R-Q0)=2^N*L+K, they have common
L=1403874987234359796301824; their K are respectively
-4271275281213783753374124 and -4483985796085443779676420.
For j*, these fixed words fail native admission at letters 38 and 39.

This is a proved payment on additional domains, not a classification of
all four-E tails and not an assembly theorem. Forty small ordinary canonical
inputs independently check the literal clocks in (4); modular tests retain
the astronomical family unchanged. The exact infinite-guard argument is
the algebra above, not the finite sample.


## Controls and integrality

The full divisions, finite s=v3(Q0), ordinary positive endpoint and the
literal clocks are part of the claim. They cannot be read as statements
about an arbitrary 2-adic zero or formal parity word. The control odd
inverses are (2H+2)/3 and (2H+2)/5, so the two displayed tails have
different affine formulas there. The shared check replays all four
nontrivial control cycles and does not infer their termination.
