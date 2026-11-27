---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/power_reference_banks/fractional_repairs
title: "Fractional entry repairs and moving guards"
desc: "Complete one-block and four fixed-periodic repairs fail at compatible small heads; the unrestricted changing two-wait guard remains open."
tags: []
sources: []
created: "2026-10-30T07:48:05Z"
updated: 2026-10-30T11:28:32Z
---

# Fractional entry repairs and moving guards

***

These are exact restricted constructions and failures for the fixed
ordinary input, at author standing. The source remains n=(512X-1129)/729,
X=2^N. No negative result here excludes every donor or every source cut.

[[theory/models_computation/source_elimination/L13113_first_integer_reference_entry/_proof|The first-integer proof defines the fixed input, the ten admitted entry rows, and H(X)=(8192X-13690)/2187 at the least entry]].

## Complete terminal and one-E-block repairs

For an ordinary actual y>=n+1, inverse E^a O^v gives

    q+1=(2^v/3^v)*(2^a*y+1),
    3^v divides 2^a*y+1.                                (P8)

For a>=1, payment forces a<v<N: a>=v makes the result too large, and
v>=N makes the positive integer q+1 a multiple of 2^v exceeding n+1.
If 3 divides y, no O is possible after any E block. Otherwise the least
positive exponent a_v lies in [1,2*3^(v-1)] and lifts uniquely by adding
zero, one or two periods. It is nondecreasing. Once a_v>=N, all later v
are excluded by the necessary bounds. Other solutions a only increase q.
The a=0 run and all interruptions are checked separately. A precision
ceiling without this closing proof raises an error, never a negative verdict.

`evidence/util/head_terminal.py` applies (P8) to all 21 ordinary-head rows, reducing their
dyadic multiples to 12 canonical intermediates. None pays for any a>=0,v>=1.
Seven Hensel computations close at v=4702,...,4706; five intermediates are
divisible by 3. These are mathematical stopping points, not length caps.

The stronger fractional repair starts with the mandatory inverse O at each
admitted head and allows an E block AFTER this first fractional step. There
are ten heads and fourteen native initial O interruptions. Every resulting
actual intermediate remains >=n+1. `evidence/util/fractional_entry.py` applies (P8) to each:
ten Hensel computations close at v=4702 or 4703; four intermediates are
multiples of 3. None pays with any subsequent a>=0,v>=1.

Hence no payer whose first ordinary reference integer is <=100000 has a
fractional inverse prefix with at most ONE E block after its first fractional
step. Both O-run lengths and the E-block length are unrestricted. Trailing
E letters cannot repair payment: removing them gives a still smaller native
donor. The three heads 21669,43333,86679 have a stronger immediate failure:
their first fractional O lands at an unpaid multiple of 3, so every later
inverse letter must be E and no fractional continuation can pay. Seven
admitted rows survive this immediate test. No all-word exclusion is claimed
for those seven or for h>100000.

## Repeated negative-cycle motifs with arbitrary preloads

A separate repair uses inverse motifs EOO,OEO,OOE,EEEOOOEOOOO, with fixed
points -5,-7,-10,-17. Write W(y)=(2^l*y-C)/3^o, Q=3^o-2^l>0 and c=C/Q.
Inverse E^a followed by m repetitions of W satisfies

    W^m(2^a*y)+c=(2^l/3^o)^m*(2^a*y+c),
    3^(om) divides Q*2^a*y+C.                            (P9)

The second condition is equivalent to nativity of the entire repeated word;
earlier inverse denominators cannot cancel. The factor Q cancels
algebraically because 2^(lm)=3^(om) modulo Q.

For the tested actual heads y>=n+1 and y>=3c. Payment implies a<om:
otherwise q>=(4/3)^(om)*y-c>=y. Put B=bit_length(Q+C). For a payer,
the positive integer Qq+C is a multiple of 2^(lm) and is less than
2^(N+B), so m<N+B. A least positive Hensel preload reaching o*(N+B)
therefore closes every later repetition. The zero preload is checked from
the exact valuation of Qy+C. The C in all four motifs is a ternary unit.

`evidence/util/periodic_terminal.py` completes all 48 motif/intermediate cases covering the
same 21 head rows. None pays for ANY a>=0,m>=1. Twenty cases stop modulo 3;
twenty-eight reach the global cutoff at precision 4703,...,4705. Its 4800
small literal panels independently check the whole native guard and value.
The conclusion covers these fixed motifs and phases only. Changing motifs,
other phases, larger heads and different source cuts remain outside it.

## Later source cuts: one donor, with its scope retained

`evidence/util/paired_extension.py` keeps the actual original and its affordable donor
p=2^(N-1)-1. It checks all matched anchor clocks r<=32768 between S_N and
S_(N-1). Their shifted affine forms are

    T^r(S_N)+1=(3^(N+a)+C)/2^r,
    T^r(S_(N-1))+1=(3^(N-1+b)+D)/2^r.

Here N>4r+20 and 0<=C,D<=3^r. Equality is equivalent to a+1=b and C=D:
a nonzero coefficient difference is too large for the constants to cancel.
Both complete native words are reconstructed from the actual exponent
modulo the whole binary divisor. No enormous power 3^N is expanded.

There is no such matched-anchor merger through r=32768. The relative odd
exponent a+1-b is 1270 at the first shadow exit r=7442, 1262 at 7500 and
1329 at 32768. This is finite data, not a lasting drift theorem. The same
fresh decoder recovers the DISTINCT t* merger at r=7359, full clocks
N+7368 and N+7358. This test neither computes the complete later fiber nor
excludes other donors, unequal anchor clocks or subsequent cuts.

## Remaining moving guard, and its completed first test

At the least entry H(X)=(8192X-13690)/2187, its one native inverse O gives

    y=(16384X-29567)/6561.

The next concrete repair leaves TWO E waits free: inverse E^a O^v E^b O^w
after y, with a,b,v,w>=1. Its exact conditions are

    3^v divides 2^a*y+1,
    3^(v+w) divides
      F=2^(a+b+v)*y+2^(b+v)-(2^b-1)*3^v,
    q+1=2^w*F/3^(v+w), q<n.                             (P10)

The represented y still requires its entire denominator 6561 in BOTH
undivided numerator tests. A successful certificate would have source
clock N+9 and donor clock N+14+a+v+b+w. Neither the original price nor
any earlier clock is reset.

`evidence/util/joint_waits.py` first-tests 1<=a,b<=32, every admitted first O interruption,
and every second O length through its maximal-run test. It checks 24 first
interruptions and 256 native second-block endings. None pays: the least
leading ratio to the original slope is 1024/81 and every candidate exceeds
the original n. The final guard is also replayed as an undivided affine numerator.
The wait bounds are FINITE; no all-wait negative theorem is inferred.

The remaining estimate is an ordinary representative bound on this moving
joint guard, or a different native word or cut. Fixing the first block
reduces the last block to (P8); changing it changes the target, so the
monotone least-root stopping argument does not extend across that change.
Larger head lists and bounded boxes alone do not supply the missing estimate.
This two-wait repair is first-tested, not a claimed universal supplier.

[[theory/models_computation/source_elimination/L13122_nonminimal_joint_lift_bound/_index|The complete nonminimal-lift coordinate gives a ternary permutation, the original-price envelope and v<=4702 for every two-wait payer]].
The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_frontiers/joint_lifts|moving-root analysis]]
shows why that finite first-block restriction does not compare ordinary roots
across changing last waits. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_frontiers/later_fibers|complete later fibers]]
retain all negative shifts at the stated larger cuts, unlike the one-donor
test above. Neither statement supplies an affordable word at this original.


## Current verification

The complete block statements use their proved least-exponent closing
conditions, not exhausted search caps. The two-wait and later-cut tests
retain their explicit finite bounds. The elementary word identities are
checked on small literal integer cases, and the fixed actual guards are
replayed independently at selected and final precisions. None supplies
the unrestricted moving-target ordinary-height estimate.
