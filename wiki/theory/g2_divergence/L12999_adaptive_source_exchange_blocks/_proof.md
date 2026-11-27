---
name: theory/g2_divergence/L12999_adaptive_source_exchange_blocks/_proof
title: "Complete adaptive reset witnesses"
desc: "An exact original-row replay checks three finite schedules and distinguishes adaptive auxiliary support from fixed-return support."
tags: []
sources: []
created: 2026-10-30T09:59:31Z
updated: 2026-10-30T09:59:31Z
---

# Complete adaptive reset witnesses

Write P_t=3^s_t/2^t, X_t=T^t(n). A positive primitive original(A,B)
has q=(An+B)/A. Its primitive transported row(a,b) is obtained by reducing

    (2^t A, 3^s_t B-A C_t),  2^t X_t=3^s_t n+C_t.

Its local value is(aX_t+b)/a=P_t q and its leading is a. These are the
conventions of [[theory/g2_divergence/L12988_paid_source_schedule_compactness/_index|L12988]].

## Exact edge check

For incoming and outgoing rows(a,b),(c,e), let N=aX+b, N'=cX+e,
g=gcd(cN,aN'), and form the primitive triple

    (cN/g,-aN'/g,(aN'-cN)/g).

The checker multiplies its three non6 cores and then multiplies by
g/(ac) to obtain Jstar. It separately checks that this equals

    (P_t q/S) non6(R)non6(S)non6(R-S), q'/q=R/S.

All body inequalities are integer or rational comparisons: a^2,c^2<=X^3,
0<N/a,N'/c<=2X, 2 max(N/a,N'/c)>=X,
Jstar^16<=X^15 and4Jstar<X. Transport of the outgoing original to the
specified next cut is recomputed from the actual prefix and checked again.
No discovery-bank or stored pass result supplies any obligation.

Let U0=non6(A0 n+B0). A claimed supported integer is reduced by gcds
with U0 and every nonzero X_j-X_i, 0<=i<j<=t, removing all powers of
each available prime. The final remainder must be1. This checks whole
outgoing numerator support and both parts of each affine coefficient.
It allows arbitrary multiplicity of an available prime, but does not
assume that prime presence pays the price.

Since R and S are coprime,

    lambda=2(S-R)/S,  q'=q+lambda(q/2-q),

has exactly the nonnative support of R-S and S. The checker also requires
non6(S)|non6(An+B). Native rescaling q/2 is an auxiliary, not an acquired
edge; its current leading and value body are nevertheless checked in
all the displayed cases. Flattening this recursive identity into a fixed
observed-return basis can introduce unsupported coefficients.

## Three witnesses

The input files in `evidence/assets/` give all original pairs, acquisition
cuts, terminal cuts and exact arithmetic fields. The replay rebuilds each
from the ratios in the statement and compares the independent primitive
calculation with those fields.

In the five-edge path, r/z=513=19*3^3 and

    w/r=2^25/(7*3^14), w/z=19*2^25/(7*3^11).

The interior recovery uses divisor1 and the next edge consumes7.
At143 both leadings equal53192736063043683687071744. At144 the
incoming leading is106385472126087367374143488 and the outgoing
leading is3170534137668829184; the latter becomes6341068275337658368
at145. The direct z-to-w comparison has Jstar>X at143 and144.

For the other paths the last ratio is

    (27516277*2^31)/(287*3^30),
    59090754911338496-59090754911164263=174233.

For h=16, (3^h-1)/64=672605=5*17*41*193. The unit step adds41,
which the last edge consumes in287=7*41. This block exhausts qB's one
factor7. For h=48 the unit core also contains exactly one factor7;
the final row retains v7=1. Their net ratios are

    2^37 ((3^h-1)/64) 27516277 / (287*3^(h+30)).

Exact fraction comparisons give the two stated sides of1 and the
3*10^(-8) interval. Direct composition fails the complete price at both
tested cuts, so it cannot replace the paid two-edge block.

Every original and triple is compared for freshness within its own path.
The actual orbit is generated through its first1 at658; its first value
below n is at149. Thus these are finite arithmetic constructions on a
convergent ordinary source. They prove neither an unbounded schedule nor
the full H2/leastness forcing implication.
