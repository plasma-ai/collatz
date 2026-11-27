---
name: theory/models_computation/source_elimination/L5506_recycled_original_suppliers/_proof
desc: "An exact defect identity, short integer heads and complete guarded positive-source comparisons."
tags: []
sources: []
created: 2026-10-27T20:30:00Z
updated: 2026-10-27T20:30:00Z
---

# theory/models_computation/source_elimination/L5506_recycled_original_suppliers/_proof

***

Let U(x)=(3x-1)/2 for odd positive x and x/2 for even x. A native
U word from B to C is the native plus-sign word from -B to -C.
The three phases C=5,7,10 have period words OOE,OEO,EOO respectively.

## The residual defect and its integer head

Take a certified U head tau from odd positive B to C, with length a
and o odd letters. For a positive integer A and binary cost k put

    h=ceil((k+a)/3), b=3h-k-a, q=2h+6-o.

For r>=h, tau followed by r-h full periods takes

    c*A*2^(3r-k)/3^(2r+6)-B
      to eta=-C+c*A*2^b/3^q.

The perturbation from the integer shadow has binary valuation at least
3r-k. The prefix has length3r-k-b, so every letter is native. Its
affine multiplier proves the identity. If eta has a native suffix nu
to -1 with length ell and E_nu even letters, the complete word has

    length=3r-k-b+ell,
    even count=r+q-6-k-b+E_nu.

These costs depend on the defect state, not on the particular integer
head. Its B and native certificate must nevertheless remain attached.

Here is a sufficient head compiler preserving any such (C,b,q).
For even q set h=(q-4)/2, a=3h-k-b. If a>=7 choose s in
{1,...,6} with C*2^a+3+2^s=0 modulo9, and use O positions0,s.
For odd q set h=(q-5)/2, a=3h-k-b. If a>=1 and C*2^a+1=0
modulo3, use the single O at position0. Otherwise increase h by one;
if the resulting a>=20 choose t in {2,...,19} with
C*2^a+9+6+2^t=0 modulo27, and use O positions0,1,t.

The required exponents exist because powers of two exhaust the units
modulo9 and modulo27, with orders6 and18. For O positions s_i the
integer is

    B=(C*2^a+sum_i 3^(o-1-i)*2^s_i)/3^o.

The selected congruence makes B integral. Backward U inversion,
using 2x and (2x+1)/3, proves every intermediate input integral and
positive; successive divisibility follows by reducing the numerator
modulo decreasing powers of three. The first O makes B odd. The
definitions give exactly2h+6-o=q and3h-k-a=b. Small states outside
the displayed sufficient ranges are not asserted covered. Eligibility
must be checked again for the new original B after a head replacement.

## The two exact residual suffixes

For D=17,A=919,k=5, the head

    tau=OEOEOOOEOOEOEOOEEEOEEOOEE

sends -159 to -7, has a=25,o=13,h=10,b=0,q=13. The shorter head
OE^6 sends -299 to -7 and has a=7,o=1,h=4,b=0,q=13. Both leave

    eta=-7+919/3^13=-11159342/1594323,
    nu=EOOEEOOOOOOOOOEEOEEOOEE.

The suffix has length23,14 O and9 E, and ends at -1. Thus either
complete word W has length H+18 and E(W)=r+11.

For D=217,A=13103,k=8, OE^12 sends -19115 to -7 and has
a=13,o=1,h=7,b=0,q=19. It leaves

    eta=-7+13103/3^19=-8135817166/1162261467,
    nu=EOOEOOOOOEOOOOEOEEEOOEOOOOEOOEEEE.

This suffix has length33,20 O and13 E, ends at -1, and gives
W=OE^12 (OEO)^(r-7) nu of length H+25 with E(W)=r+18.
The displayed finite rational identities can be verified by successive
native substitution; they are also checked exactly by the evidence.

## Original eligibility and actual comparison clocks

Use the original interface from L5501. Write Z=3^(2r+3)*v' and
Delta=v'-beta. Since r>=24 and v'>=1, Delta>0 for these beta. Also

    R=(3*2^(H+64)*v'-(2^64+51079351815574102148))/3^40
      >3*2^H*v'.

Every displayed m is positive odd, and rho(m)<=m+1<R. The inequality
holds for B>=1 and D<=2^k. No equality rho(m)=m+1 is imposed.
The positive integer m differs from its rational center by
D*2^(H-k)*Delta, of exact binary valuation M=H+L-k. It follows W
and then O through clock M. If e=E(W), its exact value is

    T^t(m)=D*3^(t-e)*2^(H-k-t)*Delta-1, |W|<=t<=M.

After H letters OEO and then EOOO, the source center is

    kappa=(A/D-151)/16,

equal to -103/17 or -1229/217. Their native periods are OEOOOE and
OOEOEOOOE. Their successive center numerators are respectively

    -103,-146,-73,-101,-143,-206; denominator17,
    -1229,-1735,-2494,-1247,-1762,-881,-1213,-1711,-2458;
    denominator217.

All center values are below -1. Let E_s(t) be the source's even count
from clock64. The ratio of companion to source displacement coefficients
is (D/(27*2^k))*3^(E_s(t)-e). For D=17, at t=H+46 the source has
r+15 even letters and e=r+11. For D=217, at t=H+67 it has r+22
and e=r+18. In both cases the ratio is greater than one; later even
counts cannot decrease. The constants then give the stated comparison.
The conditions L>=51 or75 say exactly that the corresponding interval
begins before M. Source precision exceeds M by k, so its native
shadow remains valid throughout, including endpoint parity checks.

## Every source rank remains unpaid

L5501 supplies the unpaid initial word and H phase. Along EOOO the
odd ranks are (Z-5)/2. For denominator17 this also gives its initial
center state; after its next even step the center's odd-part-plus-one
valuations are at most2. For denominator217 the initial state and
the following odd state have rank (Z-5)/2; thereafter the same bound2
holds. To verify the latter assertion, the difference between the
positive source and its rational center immediately after EOOO has
ternary valuation0. Each O increases it by one, while E leaves it
unchanged. In the displayed periods it strictly exceeds the valuation
of the center's odd part plus one after those explicit exceptions.
The listed numerators give the maximum2, and every even position has
exactly one factor of two because the next center is odd.

The period multipliers are (9/8)^2 and (9/8)^3, and their least
partial multipliers are3/4 and27/32. Writing the source after EOOO
as kappa+(27Z/16-A/(16D)), these bounds show every later positive
source value exceeds Z. The resulting ranks exceed2Z/9; the explicit
exceptional ranks (Z-5)/2 exceed Z/64. Finally

    R/Z < 2^(3r+64)/3^(2r+42) < 1/64.

The last inequality at r=24 is3^90>2^142 and improves by8/9 per
increment. No unexamined even endpoint supplies a rank payment.

## Original mass and the controls

Subtract the two occupation sums up to clocks64+t and t. Applying
identity minus pushforward telescopes to

    delta_n-delta_m-delta_(T^(64+t)n)+delta_(T^t m).

Its occupation cost is at most64+2t, weighted by the unchanged
original atom4/R^2. The terminal pair is retained. A comparison does
not itself absorb this original, and taking different CRT lifts does
not continue one integer indefinitely.

The literal original guard is OO at n=3 modulo4. The 3x-1 and5x+1
maps give an even first image there and fail the second O. Their full
positive cycles through5,17 and13,17 respectively retain positive mass.
Negative rational shadows do not replace those positive control orbits.
