---
name: theory/g2_divergence/L4733_mixed_paid_entry_family/_proof
title: Proof and finite maximum certificate for the mixed family
desc: Literal affine word equations supply the all-parameter merger; complete finite forward resolution certifies the two small ancestor maxima.
tags: []
sources: []
created: 2026-10-28T22:37:28Z
updated: 2026-10-28T22:37:28Z
---

# Proof and finite maximum certificate for the mixed family

***

**Verification.** Author-recorded argument and finite computation only; no independent review.

The following words meet at 18569:

    7335:  11101
    5151:  11111010111100.

Their affine maps are

    T_u(n) = (81n+73)/32,
    T_v(y) = (59049y+73097)/16384.

Equality gives the exact construction

    y=(512n-441)/729,
    Q_v/P_u=729/512.

Literal parity and positivity hold for the family

    n=23328t+7335,   y=16384t+5151,   t>=0.

Selecting t=256z gives a normalized GE head and the complete next GE block:

    n=5971968z+7335,
    y=4194304z+5151,
    m_head=279936z+343,
    head=36m_head+31=10077696z+12379.

The original reaches this head at shortcut time 4, with price 27/16.
The original 11-bit word is 11101101110; the competitor's 20-bit word is
11111010111100101110. Both end at 19131876z+23503. Therefore

    P_original = 3^8/2^11,
    Q_competing = 3^14/2^20,
    Q_competing/P_original = 729/512 > 1.

All prices include the original prefix before the head. If n were a
minimum in a divergent merger-closed class with positive potential, this
ordinary common-tail construction would contradict minimality. This is
a conditional application, not an existence claim for a divergent source.

At z=0 the complete paths to the common endpoint are:

    7335,11003,16505,24758,12379,18569,27854,13927,
    20891,31337,47006,23503

    5151,7727,11591,17387,26081,39122,19561,29342,
    14671,22007,33011,49517,74276,37138,18569,27854,
    13927,20891,31337,47006,23503.

These paths also certify the all-parameter literal guards. A shortcut
word of length L has one parity cylinder modulo 2^L, since its odd
multiplier is invertible modulo 2^L. In the shorter family the increments
23328 and 16384 preserve the first five and fourteen parities. In the
displayed z family the increments 5971968 and 4194304 are divisible by
2^11 and 2^20 respectively, preserving both complete words. Positivity
holds for every z>=0 and throughout each actual path. The endpoint and
head formulas follow by substituting these sources in the affine maps.

An exhaustive finite calculation of the entry maxima gives

    M(12379)=27/16,       source 7335,
    M(23503)=4782969/1048576, source 5151,
    M(23503)/[(243/128)M(12379)]=729/512.

The exact maxima are computational clauses, checked by resolving every
possible source at most its target to that target or to 1. Unresolved
trajectories fail the evidence. For these targets, reaching 1 cannot later
reach the target. The positive affine inequality Q*y<=x excludes every
y>x from Q>=1. Two exact implementations give the same maxima; their
agreement remains author evidence, not independent verification. These
are complete finite maxima, not depth-limited inverse lower bounds.

## Failure of recurrence and controls

The family requires m=343 modulo 279936. But 128*343=164 modulo 243,
whereas a head preceded by a normalized GE block requires 128m=106 or
107 modulo 243. Thus this guard cannot recur inside an established GE
chain. It hits no retained head of the three finite test histories.
Forty examples check the literal words and prices; only z=0 is claimed
completely resolved after the common endpoint. The all-z statement
instead follows from the affine word congruences and positivity above.

The L4730 factorization of the z=0 witness is

    x=12379, y_entry=4x+1=49517, (s,d)=(2,1),
    G(5151 to 49517)=19683/2048,
    (G/4)/(27/16)=729/512.

This pays a real entire entry. It does not supply a covering argument for
an arbitrary original. Repeating this particular residue guard is ruled
out; unbounded source-dependent word changes are not.

For 3x-1 the same formal word equation is y=(512n+441)/729. Positive
cycles have zero limiting potential and yield no positive-minimum
contradiction. For native 5x+1 its ratio is 15625/512 and source relation
y=(512/15625)n-3205811/9765625, with different literal congruence guards.
The ternary ordinary family is not imported into either control map.
