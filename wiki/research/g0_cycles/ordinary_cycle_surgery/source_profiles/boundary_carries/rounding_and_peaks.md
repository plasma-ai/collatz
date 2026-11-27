---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/rounding_and_peaks
desc: "Exact bounded rounding tests, a binary shadow maximum bound, and the obstruction to passing that bound to literal mixture components."
tags: []
sources: []
created: 2026-10-28T21:10:00Z
updated: 2026-10-28T21:10:00Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/rounding_and_peaks

The literal-mixture supplier in [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/literal_mixtures|literal mixtures]] remains open. This
page develops two attempted constructions for it: rounding to a bounded
set of prefix powers, and extracting a component with smaller maximum
from the contracted shadow. The second inference is false on a complete
native control. The first has exact positive and negative finite tests,
but no theorem forcing the whole closing residue. All results here are
author-recorded; none establishes ordinary cycle exclusion.

## Four adjacent powers and the full modulus

Keep the notation of [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/literal_mixtures|literal mixtures]]: a primitive mixed binary source
e of length K and total A, D=2^A-3^K>0, forcing c>0 odd, admission modulus
G=D/gcd(D,c), and the pole-eight vector V=V_3. Put

    mu_i=V_i/V_0, h_i=floor(log_2(mu_i)).

The nearest-power box permits target prefix exponents B_i in
{h_i,h_i+1}. The widened box permits
{h_i-1,h_i,h_i+1,h_i+2}. In both cases B_0=0, B_K=A, all successive
differences are positive, the full condition G|rho(f) is imposed, and
the original primitive rank must strictly decrease. The lower and upper
prefix bounds i<=B_i<=A-K+i are also imposed. No separate congruence at
a proper divisor replaces G.

For each of the sixteen retained sources with G not dividing 2^(A-K)-1,
the nearest-power box fails to represent V as a positive mixture of
admitted strict targets. The replay completely enumerates each such box
and checks an exact separating functional, or checks that it contains
no admitted strict target. In particular the boxes at (K,A,G) equal to
(18,30,91595) and (21,34,200063) have no such target at all. Arbitrarily
choosing the nearest powers therefore does not provide even the first
literal component.

Every one of those sixteen sources has a positive rational mixture in
the widened box. The retained coefficients reconstruct both V and its
integer cofactor J, and every component separately has the full admission,
strict primitive rank, and the stated prefix bounds. The replay checks
existence certificates for the widened boxes; it does not claim to
enumerate all their words. Numerical optimization discovered the supports,
but the retained replay uses only exact arithmetic and no optimizer.

This suggests the stronger, still open supplier:

    [GAP P8-box] The pole-eight vector of an ordinary mixed binary
    source has a positive mixture of admitted strict targets with
    B_i in {h_i-1,h_i,h_i+1,h_i+2}.                 (R1)

A component would already pay D and its primitive rank. The tested
two-half residue join constructs components in the finite native cases;
it does not explain why one exists for every ordinary source. Integral
J only supplies a weighted closing identity, not an admitted vertex.
The generic positive-shadow counterexample in [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/literal_mixtures|literal mixtures]] rules
out removing the additional literal source. No strictly weaker relation
of (R1) to L526 is established or independently confirmed.

## A maximum bound for every mixed binary source

There is a uniform geometric fact stronger than the finite maximum
observations. Let c>0 and let x_i be a positive rational cycle with
e_i in {1,2}, with both letters present. Then the pole-eight shadow
satisfies

    0 < J_i/V_i < M=max_j x_j                    (R2)

at every phase. This statement does not need integer x_i.

First all x_i>c. In the shifted variables u_i=x_i-c, a one row sends
u to 3u/2+c and a two row sends u to 3u/4. The product of their slopes
is 3^K/2^A<1 and there is positive forcing, so the closed solution has
u_i>0 at every phase. A one row then gives M>2c. Set

    U=M-c, a=c/U in (0,1), z_i=(x_i-c)/U in (0,1],
    E=2^(A-K)-1, S_i=2H_i/W_i, r_i=S_i/E-1.

The defining equation (Y-2)H=EW gives the following exact coupled rows:

    e_i=1:  r_next=r_i+1, z_next=3z_i/2+a;
    e_i=2:  r_next=r_i/2, z_next=3z_i/4.          (R3)

The cyclic r solution is strictly positive. Define

    p=9/(9-4(1-a)^2), d_i=r_i-p(z_i^2-1/8).

On a one row, z_next<=1 implies z_i<=2(1-a)/3. The function
(3z/2+a)^2-z^2 is increasing for z>=0, so

    d_next-d_i=1-p*((3z_i/2+a)^2-z_i^2) >= 0.

On a two row, direct subtraction gives

    d_next-d_i/2=p*(1-z_i^2)/16 >= 0.            (R4)

The product of these row coefficients around the cycle is
2^(-number of twos)<1. Iterating (R4) and the one-row inequality around
any phase therefore proves d_i>=0. Also

    p(1+2a)>=9/5,

because 5(1+2a)-(5+8a-4a^2)=2a+4a^2>=0. If z_i^2>=1/8, it follows that

    3(1+2a)r_i-5z_i+2
      >= (27/5)z_i^2-5z_i+53/40
       = (27/5)(z_i-25/54)^2+181/1080 > 0.       (R5)

If z_i^2<1/8, strict positivity of r_i instead gives the lower bound
2-5/sqrt(8)>0. Finally the exact pole-eight formula is

    J_i/V_i=(5x_i-3c(r_i+1))/(2+3r_i),
    M-J_i/V_i=U*(3(1+2a)r_i-5z_i+2)/(2+3r_i).

This proves (R2); positivity of J,V is already established by the positive
cyclic inverse. In particular the proof uses a whole closed rational
source and the binary row restrictions, but makes no integrality claim.

The bound also holds at every real pole lambda>=8. Indeed let
L=E(Y-2)^(-1), so H=LW and J_H=LC=EC-cH. The operator L is a
positive linear combination of all twisted shifts, so J_H/H is a strict
weighted average of the nonconstant source states. Both its maximum and that of J_3/V_3 are below M, and

    V_lambda=V_3+(lambda-8)H,
    J_lambda=J_3+(lambda-8)J_H

express every corresponding ratio as an average of those two ratios.

## Why the maximum bound cannot select a component

The complete counterexample is already K=3,A=5,c=5. The binary source
e=(1,2,2) has odd states (23,37,29) and M=37. Its pole-eight data are

    V=(9,36,96), J=(285,900,2880),
    J/V=(95/3,25,30).

Every same-count positive word is one of the three rotations of (1,2,2)
or the three rotations of (1,1,3). All are integral at c=5. The former
have maximum 37 and the latter have states (19,31,49) up to rotation,
with maximum 49. Thus there is no same-count literal target with maximum
below 37, even before imposing a rank decrease.

Nevertheless there is an exact strict-rank mixture:

    V=4*T_(1,1,3)+2*T_(1,3,1)+3*T_(3,1,1).      (R6)

The same coefficients reproduce J from the component cofactors. Every
component has maximum 49, while every shadow coordinate is below 37.
Different phases carry the different components' peaks. Neither a full
integer cofactor nor the exact maximum contraction can pass a maximum
bound from the average to an individual complete cycle. This failure has
G=1, so no unpaid admission modulus explains it.

For the larger E9 guard, all 495 admitted strict same-count words have
maximum at least 23897, while the binary source has maximum 21209.
The evidence exhausts its 3003 positive same-count words. This second
guard retains nontrivial G=5. Both failures concern changed forcing;
they do not refute an ordinary-only selector or a different-count target.

## Nonbinary geometry and its exact repair

Uniform pole eight also fails geometrically beyond binary sources. At
e=(1,1,2,3), c=47, the source states are (73,133,223,179), all above c,
but the first pole-eight shadow state is 925/4>223. The failure is in
the maximum estimate, not in shadow positivity or the integer cofactor.

A larger pole always repairs this geometric issue for any fixed positive,
nonconstant source. Put Z=MH-J_H>0. The strict maximum condition is
exactly

    lambda > max_i (YZ)_i/Z_i.                  (R7)

Positivity of Z follows from L(MW-C)>0. Choosing a dominating power of
two above this finite threshold makes both the shadow and its maximum
bound valid. For the displayed nonbinary source the threshold is 689/82;
pole sixteen gives maximum 357/2<223. This is an exact first test and
a general source-dependent geometric repair. It supplies no literal
target: the large-pole old-rotation expansion and the nonbinary rank
trap in [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/literal_mixtures|literal mixtures]] still apply.

## Consequence for the whole-cycle sketch

The primitive-rank consumer stays separate from the maximum consumer.
(R2) closes a shadow estimate, and (R6) kills the attempted inference
that it supplies a smaller-maximum literal component. The next live
binary obligation is (R1), or the less restricted P8: derive admitted
strict generators from the full ordinary source. Nearest rounding is
false on the stated native sources; the wider construction has sixteen
exact first tests but no uniform residue argument. Nonbinary least-rank
sources require another operation, since their same-count forcing-uniform
supplier already has an empty target set.

The maximum proof's positivity c>0, multiplier three and binary source
are explicit. The 3x-1 controls violate the forcing/sign hypotheses, and
the 5x+1 controls do not have these coupled rows. The native 3x+5
counterexample is deliberately retained. Rational geometry is never
substituted for the integrality of one ordinary source and its complete
target. L526, nonzero source-current survival, P8, (R1), and nonbinary
coverage remain open.
