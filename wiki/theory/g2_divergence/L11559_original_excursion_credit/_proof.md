---
name: theory/g2_divergence/L11559_original_excursion_credit/_proof
title: "Full original credit for a contracting graph excursion"
desc: "Complete author argument with ordinary guards and original-source scope."
tags: []
sources: []
created: 2026-10-29T16:00:00Z
updated: 2026-10-29T16:00:00Z
---

# Full original credit for a contracting graph excursion

***

For the positive shortcut map T(x)=(3x+1)/2 on odd x and x/2 on
even x, put d(x)=v2(x+1), J9(x)=(x+1)^9/2^(8d(x)), and
D(x)=sup_(h>=0)(3d(T^h x)-2h). A source is paid when its ORIGINAL J9 is smaller.
All clocks and gains in this argument start at the stated positive integers.
S denotes the divergent positive ordinary starts with cofinally bounded D.
Author-recorded proof; no independent verification or whole-target conclusion.

PROVED, author derivation. Keep the paid AA source

    M=m+1=(459N-312)/1024,  N=n+1,
    X=T^t(n)+1,  Y=T^s(m)+1,  t-s=8.

At the first synchronized cut t=14,s=6, and thereafter, write native
y=a x+b, shifted B=b+1-a, and let P,Q be gains from the TWO ORIGINALS:

    P=3^O_n(t)/2^t, Q=3^O_m(s)/2^s, K=459/1024.

The literal two-parity recurrence proves, at EVERY actual synchronized cut,

    a P/Q=K,
    C_m=Y/Q=K C_n+B/Q,  C_n=X/P,
    H=C_m/(K C_n)=Y/(aX)=1+rho>0,
    rho=B/(aX).

For a generic positive G entry the same calculation starts with constant
K=a_0=17/36 and equal clocks. The tile and repeated-run estimates below
therefore apply to every actual G pair; the displayed459/1024 is the
additional whole-original constant for the AA construction.

For an input bit i and a source bit j, the positive ternary shifted rule gives

    C_n(next)/C_n = 1+(1-i)/X,
    C_m(next)/C_m = 1+(1-j)/Y,
    H(next)/H = [1+(1-j)/Y]/[1+(1-i)/X].             (PC)

Consequently H_final/H_initial is the exact quotient of the two complete
even-deposit products. No source gain, later slope increase, original head or
primitive cancellation has disappeared. Fractions in the checks are reduced
at every step. This identity permits signed cancellation. It does NOT assert
bounded positive variation, finite completion, source divergence, or full D:
in particular H bounded does not keep aX large when a tends to zero.

At G the input11/source00 exit has a=17/324,B=2/9,

    rho=72/(17X), P/Q=2187/256.

The immediate mismatch run input1^r/source0^r from G has r<=4. Indeed
36y=17X-112, with2^r dividing X and y; hence2^r divides112.
The bound is sharp (the script gives positive integral witnesses for r=1..4).
This controls that one run, not a sequence of different departures.

## A complete repeated excursion has a uniform charge

PROVED on the stated literal words, not on arbitrary returns. The existing
exit followed by its tested return is the following 25-step tile:

    input  1111100000000001110111110
    source 0011100001111110111000100

It has13 odd steps in each coordinate and returns exactly to G. Its native
deposits are263298995 and39996460. Its shifted maps have common
P0=1594323=3^13,Q0=33554432=2^25 and deposits

    c_x=295259104, c_y=71956569.

Thus it CONTRACTS, with multiplier1594323/33554432; expanding W or GE growth
must not be silently assigned to this tile. If X is its shifted input entry,
Y=(17X-76)/36, the entire source even-deposit product is exactly

    product_source = 1+c_y/(P0 Y).

Let V be the sum over the tile of max(0,log(H_next/H)). From(PC),

    V <= log(product_source)
      <= c_y/(P0 Y)
      <= C/X, C=191884184/1003833 <192.                 (EC)

The last inequality uses X>=32 and Y>=(17/72)X. Every positive integral G
entry has X=32 mod36 and hence X>=32. This includes ALL deposits and all
gain changes within the tile, including decreases and subsequent increases
of a. It is stronger than inspecting only the first exit's rho.

Moreover every such actual return satisfies

    X_next/X <= r=5410585/16777216 <1.

For any finite consecutive run of these tiles, if X_last is the input to its
last tile, then geometric summation of inverse entries proves

    sum V <= [C/(1-r)]/X_last
          = (3219282401951744/11410199296623)/X_last <283/X_last.   (ER)

This bound is independent of how many copies the run contains. It is the
strongest tested repair of the naive charge-per-first-exit estimate. Repeated
tiles cannot continue forever on a positive integral input, since their G
entry values strictly decrease. No choice of a refreshed source is involved.

Exact positive fixtures have1,2,4,8 copies, with extra initial A blocks as
recorded in the retained credit fixtures. The2,4,8-copy fixtures preserve both the
forward and entire odd-ancestor original J9 floors through the programmed
run; their full D values are9 and15. A single unbuffered copy violates the
forward floor, as expected. The product identity, whole-original gain and all
literal parities pass at every prefix. Positive charge is nonzero although
the signed net H change on these contracting runs is negative.

EXACT REMAINING FAILURE: for arbitrary actual excursions there is no supplied
return, no bound like(ER) on all intervening states, and no proof that the
terminal charges283/X_last are summable over infinitely many separated runs.
Divergence gives X_last tending to infinity if these are input times; that
alone does not imply a summable reciprocal sequence. Ordinary no-repeat
information also does not by itself give a summable reciprocal bound. Neither
assertion is a counterexample about an actual divergent Collatz orbit. A
complete-minimum source-conditioned inequality or signed-cancellation argument
is still needed. Full D needs its own joint argument, tested next.

The [[research/g2_original_source_carry/forced_outputs/evidence/_index|local exact evidence]] replays the
integer guards, prices and finite obligations. Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/forced_outputs/evidence/main.py
```

The [[research/g2_original_source_carry/forced_outputs/_index|whole-source sketch]] identifies the missing arbitrary-H2
acquisition and same-source infinite continuation. Finite evidence does not
discharge those hypotheses.
