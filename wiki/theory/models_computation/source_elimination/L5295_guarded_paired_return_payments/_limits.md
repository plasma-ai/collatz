---
name: theory/models_computation/source_elimination/L5295_guarded_paired_return_payments/_limits
title: Limits of fixed meeting words and mixed induction orders
desc: Complete rank-derived finite exclusions and two literal order obstructions delimit the tested source-payment repairs.
tags: []
sources: []
created: '2026-10-27T00:00:00Z'
updated: '2026-10-27T00:00:00Z'
---

# Limits of fixed meeting words and mixed induction orders

***

These are supporting author calculations for the guarded-payment argument,
not universal inverse-source exclusions. The exact evidence is shared with
the payment claim.

## Complete one- and two-even-run families at a fixed window

Fix R=494130268160=2^11*241274545, U=42741061823115.
Consider all 29 actual states through the word
EOEEEO EE OOOOOOOOOO EEE OOO E O EE from U-1. There is no
canonical Q<R reaching any of them with at most two nonempty even runs.
This includes unrestricted lengths in those word families; it does not
exclude three even runs or a later meeting. The same original is paid
at clock 36 in the main proof.

For one run every candidate O^s E^e O^t, s,e>=1,t>=0, is exactly
parameterized by

    0<=t<=v3(y+1), z=2^t*(y+1)/3^t-1,
    A=2^e*z+1, s=v3(A)>=1, Q=2^s*A/3^s.

Canonicality forces the full ternary valuation s. Reversing these
identities verifies all native guards. If H=floor(log2(R-1)) and Q<R,
then s<=H and

    2^(e+H)*z < 3^H*R,                           (1)

because 2^e*z+1=(3/2)^s Q<(3/2)^H R. This bounds e before testing
any valuation. It is not a chosen inverse budget. The full odd-only
inverse source, when even as a rank, is checked separately.

For two separated even runs O^s E^e O^t E^f O^r, all exponents
except r are positive. Put z=2^r*(y+1)/3^r-1, with r<=v3(y+1),
and then

    1<=t<=v3(2^f*z+1), x=2^t*(2^f*z+1)/3^t-1,
    A=2^e*x+1, s=v3(A)>=1, Q=2^s*A/3^s.

This again gives every native canonical source in the family. Define

    M1=floor(3^H*(R-1)/2^H),
    M2=floor((M1-1)/2)+1, J=floor(log2(M2)),
    M3=floor(3^J*M2/2^J)-1.

From a paying source the first odd endpoint n1 satisfies n1+1<=M1.
After its nonempty even run n2+1<=M2. The following odd run has
t<=J, so its endpoint n3<=M3. Since n3=2^f*z, only 2^f*z<=M3
can pay. Equation (1) with x in place of z then bounds e.

The exact enumerations have maximum e=22 and f=56, with 930 one-run
and 4705 two-run native candidates and no strict payment. They are finite
because of the proved bounds, not because a traversal cap was reached.
Positive controls recover the earlier i=10 merger and the rank14 word
13 --OEEOEEEO-->2 below reference16. The evidence recomputes every
candidate, both controls and all 29 actual meeting states.

## Mixing rank and endpoint induction is circular

Ranks8 and 10 have canonical endpoints27 and 15. The native identities
9 --OE-->7, 7 --OOO-->26 and 9 --OEOOO-->26 let rank10
use8 by decreasing rank and rank8 use10 by decreasing endpoint.
There is no common induction justified just by choosing either order.

This is unbounded. For Q=2^j v, j>=3, gcd(v,6)=1 and Q=2 or 8
mod 9, let S=(4Q-2)/3. Then S is canonical with v2(S)=1,
S>Q, U_S=2Q-1<U_Q=3^j v, and S-1 --OE-->Q-1.
Appending O^j gives the reverse endpoint-order permission. The smallest
example's OE guard fails for both 3x-1 and 5x+1.

Even restricting to actual canonical-parent edges does not permit every
weight F(2^i w)=w*H(i) with H positive. Two exact edges are

    703 --O^6 E-->4009,   P(704)=4010;
    253 --OEE-->95 <--O--63,   P(254)=64.

The first requires H(6)>(2005/11)H(1); the second requires
H(6)<127H(1). They contradict 2005/11>127. The same edges rule
out w^gamma H(i) for every gamma>=0, with opposite strict inequalities
also at gamma=0. The OEE/O identity fails its E guard under both
controls. No theorem here excludes dependence on the full unit or
history, or a decrease only across selected larger segments.
