---
name: theory/models_computation/relational_induction/L8244_unbounded_bank_separation/_proof
desc: "An ordinary CRT family sends the source arbitrarily far above all seven supplied companions before source descent."
created: 2026-10-28T01:11:29Z
updated: 2026-10-28T01:11:29Z
---

# theory/models_computation/relational_induction/L8244_unbounded_bank_separation/_proof

***

Use [[theory/models_computation/relational_induction/L8243_seven_head_refill_bank/_index|L8243's seven supplied heads]]
and its constants V,B,A,D,e_i,p_i. Fix r=13 and q=5. Put

    delta=A-D,
    Cq=19*3^34*(A^5-D^5)/delta,
    kappa=2^146*D^5/(3*A^5*3^91),
    beta=-2^146*Cq/(3*A^5*3^91)-47/3.

At the exit of the five B blocks, the source is X=3Y-17 and

    Y=(A^5*3^91*w+Cq)/D^5,
    n=kappa*Y+beta.                                (1)

Exact rational comparison gives 1/2<kappa<1 and beta<-6.

## Ordinary integer witnesses for every long odd run

For each integer s>=84, impose

    Y=5+4^s U, U positive odd.                      (2)

To show that this is compatible with every original guard, solve

    w = (D^5*(5+4^s)-Cq)/(A^5*3^91)
          modulo 2^(285+2s+1),
    w = 47/2^146 modulo 9.

All divisions here invert odd units in the respective modulus. The first
class is odd and supplies the complete B^5 guard as well as (2). Ordinary
CRT supplies arbitrarily large positive w. Formula (1) then gives a
positive integer U; since v3(Y)=34 and 4^s=1 modulo 3, U=1 modulo 3.
For later use, the complete reachable ternary progression is

    Y=Ystar modulo 3^273,
    Ystar=(A^5*3^91*w3+Cq)/D^5 modulo 3^273,
    w3=47/2^146 modulo 9.                          (3)

Conversely, (3), together with the binary class in (2), reconstructs an
integer w with the original modulo 9 condition. The exponent 273 equals
91+5*36+2. Each witness is one ordinary positive integer; no infinite
trajectory is assembled from different CRT realizations.

The source follows E O^(2s-1) from 3Y-17 to

    X_s=9^s U-1.                                  (4)

This is immediate from 3Y-17=3*4^s U-2. The binary valuation of
delta*(3Y-17)+(70*3^35-17D) is exactly 6, since its value at Y=5
has valuation 6 and the perturbation has valuation 2s. Thus the displayed
B run is maximal; this is its sixth-letter defect.

## All seven companions

At Y=5, the seven H_i values are

    40,1937102444,55138,8,38,125,28.

Their literal native words of length 168, stored in `separation_words`
of the paired-refill witness file, all end at 2. Reconstructing their
native guards gives exactly Y=5 modulo 2^168. Comparing coefficients
and constants, then appending (EO)^(s-84), gives the bank values at
clock 2s:

    3^(s+a_i)U+2,  a=(0,21,5,1,1,8,1).             (5)

The appended words are native because the remaining coefficient has the
necessary factor 4^(s-84), while the constant follows the positive
2,1 cycle. Thus (5) is an exact identity for every s>=84, not an
extrapolation from a finite orbit sample.

The ratio of (4) to the largest value in (5) is

    (9^s U-1)/(3^(s+21)U+2).

It tends to infinity uniformly over U>=1. Meanwhile every value in
(5) is below m=(n+1)/2. The full inequalities at s=84,U=1 and the
coefficient inequalities kappa*4^84/2>3^(84+a_i) are exact finite
checks. Increasing s scales the respective coefficients by 4 and 3;
increasing U increases their positive difference. The constants do not
change, so those checks prove the whole assertion.

Every nonempty source prefix from n through (4) exceeds n. For the fixed
prefix OOE V^13 B^5 E, each affine coefficient exceeds the original
coefficient and the whole margin is positive at w=1. Hence it is
positive at every w>=1. The remaining odd steps strictly increase every
positive input. This supplies the non-descent claim uniformly.

Consequently no fixed multiplicative bound by these seven synchronous
companion trajectories can control the source through every departure.
The result does not preclude their eventual co-orbiting, an adaptive set
of companions, or another sound induction. Its evidence and proof remain
author-recorded.
