---
name: theory/models_computation/source_elimination/L13040_fixed_source_even_minima/_proof
title: "Complete even-budget minima at a fixed original: proof"
desc: "Complete native inverse recurrences through sixteen even letters have minimum equal to the unchanged original at one anchor and a larger power minimum at the next anchor."
tags: []
sources: []
created: "2026-10-29T22:45:00Z"
updated: 2026-10-29T22:47:47Z
---

# Complete even-budget minima at a fixed original: proof

***

[[theory/models_computation/source_elimination/L13040_fixed_source_even_minima/_index|The claim card fixes the exact statement and its dependency roles]].

This is an author-recorded exact computation with an explicit complete
finite reduction. It is not a general donor-exclusion theorem.

For a positive integer z, F_d(z) is the least h+1 among positive odd
heads h reaching z by a native word with at most d even letters.
L5268 gives its complete inverse recurrence. L5270 proves that before
an inverse doubling it suffices to retain the last H(d)+1 positions
of an initial inverse odd run, where

    H(1),...,H(16)=0,1,1,1,2,2,3,4,5,6,9,9,12,13,13,14.

The entry point independently recomputes this table from the exact
shadow recurrence in L5270. The pruning bounds whole continuations,
not just current intermediate values, so it preserves F_d exactly.

Set t*=7429+2^2048, N=527+243*2^3940*t*,
n=(512*2^N-1129)/729 and S_N=3^N-1. By L12887 this is one specified
positive odd ordinary original. At S_N the initial inverse odd run
has length N. L5270 compresses all but its last H(d) positions. The
remaining shifted state is

    (3^H(d)/2^H(d))*2^N.

Every subsequent shifted state is stored exactly as (A*2^N+B)/D,
with integral A,B,D and D>0. Inverse E sends (A,B,D) to
(2A,2B-D,D); inverse O^j sends it to (2^j A,2^j B,3^j D).
Whole ternary divisibility is computed by modular powers of 2, without
expanding2^N. The actual N is stored as an ordinary integer.

Comparison of two candidates reduces to the sign of a*2^N+b. If a=0
it is exact integer comparison. Otherwise an exact bit-length bound
certifies dominance at this fixed N; the calculation refuses an
uncertified comparison. Every attained path is replayed through all
native guards, including the compressed initial run.

The complete d=16 recurrence gives F_16(S_N)=n+1. The inverse word

    O^(N-1) E^2 O^3 E O^4

returns n, using exactly three E letters. Thus monotonicity in d gives
F_d(S_N)=n+1 for every 3<=d<=16. All smaller E budgets are contained
in the d=16 domain, so none supplies a smaller original either.

For the separate comparison anchor S_(N+1)=3^(N+1)-1, the same
complete calculation gives F_16(S_(N+1))=2^(N+1). The direct inverse
word O^(N+1) attains that value without E, so it is the minimum for
every 0<=d<=16. The threshold remains n+1, not the larger original
obtained by replacing N with N+1 in the formula for n.

This comparison anchor has a literal source connection. Since N is
odd,

    S_N --E O--> (3^(N+1)-1)/4 <--E E-- S_(N+1).

An affordable donor into the comparison anchor would pay the source
two steps later, but the stated E-budget bank supplies none. The
calculation does not enumerate every donor directly entering that
common source cut.

For the distinct t0=7429 and N0=527+243*2^3940*t0, let
n0=(512*2^N0-1129)/729. The exact recurrence gives

    F_4(S_N0)=F_8(S_N0)=(4096*2^N0-6116)/6561.

This is q0+1 for the paid OOE predecessor q0=(8n0-5)/9. It is a
positive calibration, not an interchange of t0 and t*.

The `minimum` evidence group runs these exact recurrences, replays
their attaining words, recomputes H, and compares the compressed
minimum with a separate unpruned literal recurrence on 2,592 small
ordinary cases. Failure of a state or valuation cap aborts the check;
no truncated minimum is reported as complete. The dependence on
L5270's shadow bound is explicit and remains at its author standing.
