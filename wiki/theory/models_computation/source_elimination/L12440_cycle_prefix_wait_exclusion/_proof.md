---
name: theory/models_computation/source_elimination/L12440_cycle_prefix_wait_exclusion/_proof
title: "Complete cycle-prefix and final-wait exclusion at two packet sources: argument"
desc: "At two fixed ordinary packet parameters, arbitrary native cycle-block prefixes followed by one unrestricted E-run and O-run never pay the original."
tags: []
sources: []
created: 2026-10-29T20:21:45Z
updated: 2026-10-29T20:21:45Z
---

# Complete cycle-prefix and final-wait exclusion at two packet sources: argument

[[theory/models_computation/source_elimination/L12440_cycle_prefix_wait_exclusion/_index|Claim and standing]]

Throughout, T(x)=x/2 for even x and (3x+1)/2 for odd x. A canonical rank
is a positive even integer coprime to 3; its head is one less. Put

\[
D=3^{23}=94143178827,\quad C_0=452462283127,\quad
N=181549864782+188286357654j,\quad
R=\frac{2^{N+36}-C_0}{D}+1.
\]

For every ordinary j>=0, R is canonical and
2^(N-1)<R<2^N. The literal word W0=(OOE)^10 EOOO has length 34,
23 odd letters, and physical constant C0-5*2^34. It sends R-1 to
2^(N+2)-5; its shifted endpoint is H0=2^(N+2)-4.
The full-divisor and parity argument is also supplied in
[[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_proof|L12433's packet construction]],
which is the dependency used here, not its guarded post-exit payer.

For completeness, P=188286357654=2D satisfies 2^P=1 modulo 3D,
and 2^(N0+36)=C0 modulo 3D. Hence the original head is odd and
divisible by 3. Its binary residue modulo 2^34 is
-C0/D, which yields W0. The inequalities 2^36<D<2^37 and
(2^37-D)2^39>C0-D prove the displayed price bounds since N>=N0>40.
All these small comparisons are recomputed in the evidence.


## Exact symbolic states and finite closure

Write n=N+2. Keep every inverse state as the exact triple (u,c,e)
representing (u*2^n+c)/3^e, starting from (1,-4,0). E maps the
triple to (2u,2c-3^e,e), and O to (2u,2c,e+1). O is native
precisely when the current integer is divisible by 3. The checker
computes its valuation by successively sufficient modular precision;
a zero residue triggers more precision, never a zero-valuation answer.
The checked inequality |c|<2^n ensures the symbolic numerator is not
zero. Thus every valuation used is exact and finite.

For a block W of length l and odd count b, write
F_W(H)=(2^l H-B_W)/3^b and d_W=2^l-3^b. Since d_W is a ternary
unit, W^k is native exactly when

\[
3^{bk}\mid d_W H-B_W.
\]

To see this, subtract the fixed center B_W/d_W. Then F_W^k
multiplies the difference by 2^(lk)/3^(bk), and d_W is invertible
modulo 3. A negative intermediate ternary valuation cannot be
repaired, so full endpoint integrality implies every division was
native. The exceptional zero numerator is a true fixed point with
unlimited repetitions; it must not be assigned a finite valuation.

Starting from H0, the evidence performs a queue closure under all
17 blocks, retaining every admitted partial block as well. It
recomputes, without a clock cutoff, the following finite graph:

| Parameter | Block-boundary states | All native prefix states | Longest native prefix |
| --- | ---: | ---: | ---: |
| j* | 148 | 532 | 54 |
| j*+2^256 | 358 | 1323 | 124 |

The queue empties in both cases. The defensive 5000-state limit is
checked not to have been reached; reaching it would fail the
certificate. Every native partial block is checked even when its
next O is forbidden. This is exhaustive because any word in the
language consists of complete block transitions and at most one
partial block. Duplicate symbolic triples have identical successors;
their binary coefficient u=2^length also retains their exact clock.

For the full original price, the sign of H-R is the sign of

\[
(Du-2^{34}3^e)2^n+Dc-(D-C_0)3^e.
\]

The checker verifies the absolute constant term is less than 2^n;
an integer nonzero leading coefficient therefore determines the sign.
When that coefficient vanishes, the constant determines it exactly.
All retained states are at least R. Full divisors are retained; this
is not a rational-shadow substitution for the ordinary state.

## Exhausting an arbitrary final wait

For any such state H>=R, a final E^r O^v has endpoint

\[
Q_0=(2/3)^v\bigl(2^r(H-1)+1\bigr).
\]

If native and below R, then Q0 is a positive multiple of 2^v, so
v<N because R<2^N. If r>=v, then
Q0>(4/3)^v(R-1)>R for R>4. Every payer thus requires
0<=r<v<N.

If H=1 modulo 3, no O is admitted after any E run. Otherwise H-1
is a ternary unit. Since 2 generates the units modulo 3^v, there
is one admitted exponent class r=r_v modulo 2*3^(v-1). This
generation fact follows inductively from 4=1+3 and

\[
2^{2\,3^{v-1}}=1+3^v\pmod {3^{v+1}}.
\]

The least representatives satisfy
r_(v+1)=r_v+k*2*3^(v-1), k in {0,1,2}, and never decrease.
For a fixed v, Q0 strictly increases with r, so the least
representative is the only one that needs testing. Once r_v>=N,
all later v<N fail the necessary price inequality; v>=N was
already excluded by 2^v. This is a proof of termination of each
completed certificate, not an arbitrary search horizon.

For all 532 and 1323 starting prefixes respectively, fresh exact
lifts reach the stopping criterion with no payer. The largest
required lift levels are 195 and 192. The code's 5000-level guard
would report failure if reached; it is not part of the conclusion.
The case v=0 is harmless because E only increases H. Appended
canonical normalization is already part of the allowed O run.

## Positive and cycling controls

At the separate ordinary parameter j*+2^1160 the same method finds
twelve decompositions giving three distinct normalized native words.
They are retained and replayed with source clock 34 and donor clocks
72, 76 and 89. This positive computation is stopped after payment;
it is not described as an exhaustion of every longer paying word.

For mx+c use H=(m-2)x+c, so inverse E is 2H-c and O is 2H/m.
The complete 3x-1 cycles through 5 and 17 and 5x+1 cycles through
13 and 17 have shifted H=4,16,40,52. Their full reversed words
have B=-4,-2224,120,156 and exactly
(2^l-m^b)H-B=0. They therefore admit unlimited repetitions. The
checker replays each complete cycle; no finite-valuation argument
forces a control cycle to terminate.
