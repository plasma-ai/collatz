---
name: theory/g2_divergence/pole_excursions/L8391_ancestor_paid_closed_return/_proof
title: "A paid closed return survives the two-even ancestor floor: proof"
desc: "Exact argument with ordinary guards, controls, and limitations."
tags: []
sources: []
created: 2026-10-27T21:49:07Z
updated: 2026-10-27T21:49:07Z
---

# A paid closed return survives the two-even ancestor floor: proof

***

Use the exact words and residual conventions in the linked research page.
Write E(p,h) for the deterministic paired block whose output is h ones
followed by zeros until J=0. Define three closed macros:

    A = E(-203,120)^6 E(-203,62) E(-202,700),
    B = E(-203,200)^7 E(-203,62) E(-202,1400),
    C = E(-203,281) E(-191,281)^9 E(-191,3) E(-260,2800).

Their intermediate endpoints are retained in the evidence asset. Each
starts and ends at J=0,c=-203. Their respective (length,common weight)
are (2135,1482), (3906,2862), (7697,5613); their periodic boundary depths
are (3,360), (3,600), (3,843), and minimum periodic output depths are
100,194,261. For a periodic word containing a zero, each phase's first
future occurrence dominates all later occurrences in the full-depth
maximum. Two full periods suffice to determine those first-occurrence
depths; the evidence computes three and checks against four.
The input/output periodic centers are negative rationals
related by x*=206y*+3. Infinite repetition gives a negative 2-adic point,
not an ordinary positive source.

## Exact ordinary source construction

Let whole(p) be the retained staggered original prefix, specified in
the research page, with input clock 36 ahead of output. Append
E(-208,134), E(-44,200), A twice, and E(-203,120), then append one extra
input bit 1. This last bit pays the terminal binary part of the 206 guard.
Take p=1024. For its full input word W of length L, weight a and carry C_W,
put Q=2^L and

    r=-C_W*3^{-a} mod Q,
    n0=r+Q*((6-r)*Q^{-1} mod103),
    n=n0+103Q*((-n0)*(103Q)^{-1} mod3),
    m=-17+9(T^36(n)+17)/206.

The retained hexadecimal integers are arithmetic witnesses, not digests.
The replay checks the construction, n=0 mod3, n=6 mod103, the original
division, every actual bit of both histories, and 0<m<n. Each displayed
source clock satisfies the exact G2 floor of L8390, hence also P_n>=1.

| input t | output s | full D_n | full D_m | v3(x_t+1) |
|---:|---:|---:|---:|---:|
|12850|12814|3|360|1|
|14985|14949|3|360|3|
|17120|17084|3|360|3|

At every boundary J=0 and x=206y+3. At the last two, G2=27/8.
Full depth at each boundary is certified on the ordinary future using
L4646's cubic cutoff; no convergence assumption is made. Backward recursion
D(s)=max(3v2(y_s+1),D(s+1)-2) from terminal D=360 gives minimum 100
through each A interval. The exact endpoint cap K_m<(n+1)/10 implies
the earlier cap by monotonicity of K_m.

Since 2^2348<3^1482<2^2349, each A increases log2 P by strictly between
213 and 214. Any finite-valued function of the listed endpoint data
cancels on the second A. This proves the stated counterexample scope.
A separate selected greedy family, stripping all available odds before
each even, also passes at every displayed clock; every walk terminates,
the maximum is 48 evens and none reaches the declared cap 64.
This selected family is not the unrestricted inverse graph.

## Why weaker witnesses are insufficient for the minimum-source premise

The same construction at p=808, without the extra mod3 lift, has 14963-bit n.
It already gives endpoint (D_n,D_m,J,c)=(3,360,0,-203), full output
floor 100 and gain above 213, with every P_n>=1. The four separately
retained A B^r A witnesses, r=1,2,4,8, have the same entrance.
Their first inherited -202 entry occurs at t=11878, where
log2 P_n(t) is about 7.633793<14. L8390 supplies the literal positive
ancestor (x_t+202)/2^14-1<n with completion factor P_n(t)/2^14<1.
Thus those witnesses do not satisfy every necessary minimum-source floor.

At p=888, using the mod3 lift, all pure-odd ancestor floors hold, but
at clock 13461 a mixed inverse with 688 odds and one even gives a
positive ancestor below n with multiplier greater than P_n(13461).
The improvement to p=1024 pays this stronger finite-family test. It
does not establish the full minimum-source condition or any divergent
ordinary realization. The actual-source supplier remains open.

## Controls

The closed paired affine identities for A and B fail for the unchanged
3x-1 and 5x+1 words: their constant residuals are nonzero. The stronger
shortening control is in L8390. These finite identities distinguish the
particular operation; they do not establish the required global coverage.
