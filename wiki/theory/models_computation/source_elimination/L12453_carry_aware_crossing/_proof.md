---
name: theory/models_computation/source_elimination/L12453_carry_aware_crossing/_proof
title: "Proof of L12453"
desc: "An exact no-crossing product gives a sufficient descent test; the packet homogeneous threshold is valid with an explicit clock cap."
tags: []
sources: []
created: 2026-10-30T05:40:00Z
updated: 2026-10-30T05:40:00Z
---

# Proof of L12453

***

Use the shortcut map T(x)=x/2 for even x and (3x+1)/2 for odd x.
A canonical rank is a positive even integer not divisible by 3, with head R-1.
The packet supplied by
[[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_index|L12433's literal source construction]]
has ordinary j>=0 and

    D=3^23, C0=452462283127,
    N=181549864782+188286357654j, A=2N/3+2,
    R=(2^(N+36)-C0)/D+1, z=3^A.

Its actual low cut is H0-1=2^(N+2)-5 at source clock 34 and its peak exit
is z-10 at clock N+36. The original rank is canonical and
2^(N-1)<R<2^N. All prices below refer to this original R.

## The additive scaling obstruction

For a literal suffix of length t and o odd letters,

    x_t=(3^o x_0+b_t)/2^t,
    b_next=3b_t+2^t at O, and b_next=b_t at E.

The bound b_t/2^t<=3^o/3 does not imply

    x_t <= 3^o(x_0+1/3)/2^t.

The latter has divided the additive term by 2^t a second time. Even the word
EO has b=2, o=1, disproving the b<=3^o/3 bound needed for that inference.
The positive R320 calibration, 719=3^6-10, supplies a literal endpoint
counterexample to this general estimate (it is not an astronomical packet
member): at t=25 it has o=13, b=28086883 and x_t=35, whereas

    35*2^25 = 1174405120 > 3^19 = 1162261467.

This refutes the displayed intermediate inequality, not the conjectural
packet-payment statement. An unrestricted packet-payment conclusion cannot be deduced from this inequality.

## The exact all-clock crossing consumer

Let x_0>0 be an ordinary source cut and let K>=2 be the original threshold.
Let o_t be its actual odd count through time t. If

    2^t K^(o_t+1) > x_0 (3K+1)^o_t,                 (D*)

then some x_i, 0<=i<=t, is less than K.

Proof: otherwise all x_i>=K. Every odd step has multiplier
(3+1/x_i)/2 <= (3+1/K)/2, and every even step has multiplier 1/2. Hence

    K <= x_t <= x_0 (3+1/K)^o_t / 2^t < K,

a contradiction. The conclusion is a crossing at some time at most t;
it is not necessarily a bound on the final endpoint after an earlier
crossing. No carries, intermediate parities, or real height are discarded.

For this packet take x_0=z-10 and K=R-1. Strip the even factors of a
positive crossing value to get an odd n<K. Its canonical head has rank
Q=(n+1)(2/3)^v3(n+1)<=n+1<R. Its full literal odd ancestry gives the
donor clock, and source clock is at most N+36+t plus the finite stripping
time. Thus (D*) pays the original R.

Equivalently the sufficient corrected drift is

    t-o_t log2(3+1/K) > log2((z-10)/K).             (D*')

C implies that this eventually holds: after reaching the 1,2 cycle,
each OE pair adds 2-log2(3+1/K)>0. Payment alone does not imply this
without a convergence premise for the smaller donor.

## A capped homogeneous packet test

Put

    B(N)=(2 log2(3)/3-1)N+25 log2(3)-35,
    Delta_t=t-o_t log2(3).

For the actual packet, if 1<=t<=K and Delta_t>B(N), then there is a
crossing below K by time t, and R is paid.

Proof: let S=2^(N+35)/D. The drift inequality gives

    3^(A+o_t)/2^t < S.

Assuming no crossing, the preceding product estimate gives

    x_t < S (1+1/(3K))^o_t <= S (1+1/(3K))^K < (3/2)S.

The last bound follows by expanding the binomial and bounding its kth term
by (1/3)^k, strictly for positive k. For N>=40,

    K=2S-C0/D > (3/2)S,

because 2^(N+34)>C0. Contradiction. Every packet has N>=N0>40 and N<K,
so t=N is a valid application. No unrestricted homogeneous-clock claim is made. The exact inequality (D*) is available when t>K.

This repair retains the useful fixed-horizon digit test without the false
additive estimate. It does not establish that the test fires on any arbitrary
specified packet member.

## Complete signed-map controls

The complete 3x-1 cycles through 5 and 17 have words OOE and OOOOEOOOEEE,
homogeneous multipliers 9/8 and 2187/2048. A valid upper multiplier for
their negative-carry odd step above a threshold is 3/2; the test does not
force either cycle below its minimum.

The 5x+1 cycles are

    13,33,83,208,104,52,26       (OOOEEEE),
    17,43,108,54,27,68,34       (OOEEOEE).

Both have homogeneous multiplier 125/128<1. An unrestricted homogeneous
drift threshold will eventually fire along either nonterminating cycle.
At K equal to its minimum, the corrected odd upper multiplier is
(5+1/K)/2, and (D*) with 3 replaced by 5 never fires. Thus the positive
carry is essential even when its effect per letter is small. Boundedness
and positive homogeneous drift do not by themselves imply termination.

The exact checker tests 190880 source/threshold/time cases for (D*) and
four complete periods of each control. These tests support the derivation;
the proof above, not the sample, establishes its quantified scope.
