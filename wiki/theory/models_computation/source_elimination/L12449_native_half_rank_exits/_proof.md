---
name: theory/models_computation/source_elimination/L12449_native_half_rank_exits/_proof
title: "Proof of L12449"
desc: "Full-divisor half-rank prefixes give a positive-center exit and a complete exponent bound for every early negative-cycle companion."
tags: []
sources: []
created: 2026-10-30T02:00:00Z
updated: 2026-10-30T02:00:00Z
---

# Proof of L12449

***

Write D=3^23, C0=452462283127, N0=181549864782, P=188286357654,
N=N0+Pj, A=2N/3+2 and R=(2^(N+36)-C0)/D+1 for ordinary j>=0.
L12433 supplies the native packet, its canonical original and
2^(N-1)<R<2^N. The low cut is H0=2^(N+2)-4 at source clock 34;
the exit is 3^A-10 at source clock N+36.

## Literal positive-center companion

The packet has R=12 modulo 16 and R=1 modulo 3. Hence Q=R/2 is
canonical. The head Q-1 has a 53-letter native prefix, with 36 O letters, is retained
in the exact evidence. Its full constant obeys

    -3^36(C0+D)+2D*beta=2^55 D,

and its endpoint is 3^13*2^(N-18)+2. Each native EO cycle changes
3^b*2^e+2 to 3^(b+1)*2^(e-2)+2. Since N is even, after (N-18)/2
cycles the exit is 3^B+2, B=N/2+4, at full clock N+35.

There is also the canonical entrance Qnew=2*3^(B-1)+2, which reaches
that exit in one O. Its price Qnew<2^(N-1)<R follows at even N=64
by exact comparison and thereafter by the 3 versus 4 growth ratio.

For positive x and either native letter,

    T^i(x)>=x/2^i,  T^l(x)+1<=(3/2)^l*(x+1).

For H<=A-B-2=N/6-4,

    3^H*(3^B+3)<=3^(A-2)+3^(A-B-1)<3^A-10.

Thus the lower bound for any source tail of length at most H exceeds
the upper bound for any donor tail of length at most H. Longer and
unequal tails remain open.

## Same-scale negative-cycle exits

Initially Q-1=2^(N+35)/D+b_delta. Before binary reserve exhaustion,
the leading term is even in Z_2, so the shadow's parity is precisely
the actual positive donor's parity. Its first arrival at -5 has
a>=23 and actual value

    3^(a-23)*2^(N+35-ell)-5.

For the native prefix constant beta, the full divisor identity is

    -3^a(C0+D)+2D*(3^a*delta+beta)=-5*2^(ell+1)*D.

Complete OOE cycles and the r remaining O letters give the stated
exit formula at N+35. This uses the original entrance, not a new
unpriced exit value.

## Height reduction for every integer offset

Positive even delta>=2 gives b_delta>-1. Both +1 affine letters
preserve [-1,infinity), so these shadows cannot reach -5. For delta<=0
write u0=-b_delta=(C0+D)/(2D)-delta. Negating the shadow gives a
rational 3x-1 path to its first 5. Every intermediate is >1, because
(-infinity,1] is invariant for both 3x-1 letters. Its initial denominator
is exactly 3^23. Precisely the first 23 odd steps remove it, and each
has ratio (3u-1)/(2u)>1. Every later odd integer before the first 5
is at least 7, since 1 and 3 cannot reach 5; its ratio is at least
10/7>sqrt(2). Even steps have ratio 1/2. Therefore, with F0=3a/2-ell,

    log2(5/u0)>F0-23/2,  F0=(3k+5-r)/2.

If k>=-3, then F0>=-3 and u0<5*2^(29/2)<115853. Since u0>-delta,
every exception lies in -115854<=delta<=0. The exact evidence decides
all 38619 canonical even offsets in this range: 9350 reach -5 and
29269 reach the invariant region or another exact cycle, in at most
244 steps. None has k>=-3. Cap exhaustion would fail the certificate.
This complete finite reduction proves k<=-4 for unbounded offsets.

The finite table's maxima -5 at h=5,7 and -4 at h=10 are not asserted
as separate global maxima. Only the proved common bound is used.
The complete control cycles remain cycles; in particular the height
argument uses the actual basin of 5, not a universal 3x-1 assertion.
