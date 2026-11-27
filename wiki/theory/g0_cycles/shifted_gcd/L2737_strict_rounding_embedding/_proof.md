---
name: theory/g0_cycles/shifted_gcd/L2737_strict_rounding_embedding/_proof
title: "From the closed integer recurrence to binary prefixes"
desc: "Author-recorded argument for L2737, with its hypotheses and limitations."
tags: []
sources: []
created: 2026-10-27T10:24:13Z
updated: 2026-10-27T10:24:13Z
---

# From the closed integer recurrence to binary prefixes

***

For a hypothetical counterexample, set r=d/M in (0,1). Its exact rows are

    2^e U_next=3U+r(2^(e-1)-1).

The forcing is the ordinary integer d t_i. For e=1 this implies U even and
U_next=3U/2. For e>1 it is positive and odd, so U is odd. Its size is strictly
less than 2^(e-1)-1, proving the graph inequalities and the ceiling formula.
No e=2 edge is possible since no positive integer is strictly below one.
All phases and the closing row use the same U sequence. The enlarged graph
forgets the common r, a deliberate loss of a constraint, not an equivalence.

For odd u, n=2u-1 is 1 modulo four, so f=v_2(3n+1)>=2. If R=2^e v-3u,
then in n coordinates

    3n+1 = 2^e nprime + (2^e-2-2R).

The parenthesized quantity is positive and less than 2^e, and is nonzero.
Hence f<e. Division by 2^f gives m=2^(e-f)nprime+h with h odd,
1<=h<2^(e-f), proving nprime=floor(m/2^j), j=e-f>=1. Conversely any
positive odd proper prefix gives

    R=2^(e-1)-1-2^(f-1)h,

which is positive and strictly less than 2^(e-1)-1: the largest permitted h
still leaves 2^(f-1)-1>=1. Thus all and only the displayed prefixes occur.
If m>1 its leading binary digit is a positive odd proper prefix; if m=1
there is none. Terminality therefore means 3u-1=2^(f-1). Modulo three, f-1
must be odd, giving exactly u=(2^(2a+1)+1)/3.

**Controls.** The unit vertex u=1 is terminal in the strict graph, while its
true unit-cycle forcing ratio is the excluded boundary r=1. The positive
q=5 word (1,1,3) has r=5/3; the denominator-13 and denominator-47 controls have
r=13/7 and 47/7. The sign-changed cycle u=2,3,2 has r=-1. None is accidentally
excluded in its own domain. With multiplier five, u=4,10,25,4 and exponents
(1,1,5) give a strict graph cycle at r=1/5; hence a proof must use three.
The path 169,32,48,72,108,162,243 at r=5/7 is admitted and is not closed.

The exact evidence checks the prefix dictionary on all 63,168 odd-u edges
whose starting u is at most 20,000 and on their full successor sets. Separate
all-branch first-descent tests of 42 structured odd seeds have no height cutoff;
a node cap would report an inconclusive result. These are finite tests only.
Global acyclicity and a global first-descent theorem remain open.
