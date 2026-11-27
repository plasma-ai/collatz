---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/traces
title: "Ordinary entrances and exact paired traces"
desc: "Explicit ordinary source and paid-head formulas, their finite cycle lift, 26 decreasing centered returns, and the noncentered adjacent repair."
tags: []
sources: []
created: 2026-10-29T19:45:00Z
updated: 2026-10-29T20:03:05Z
---

# Ordinary entrances and exact paired traces

***

This page derives the entrance used by the paired-carry claims. The
retained finite inputs also appear in
[[research/models_computation/relational_induction/original_price_clauses/progression_returns/exponent_clauses/cycle_lifts|the cycle-lift construction]]
and
[[research/models_computation/relational_induction/original_price_clauses/progression_returns/exponent_clauses/centered_returns|the centered-return calculation]].
The derivation below fixes the original prices and all clocks explicitly.

## Actual positive original and paid head

For positive odd t define

```text
Delta=243*2^3940*t, N=527+Delta,
n=(512*2^N-1129)/729, p=2^(N-1)-1,
W=(3^Delta-1)/2^3942, v=3^2479*W.
```

N=527 modulo 486, so 512*2^N=1129 modulo 729; the displayed n
is an odd integer. Binary lifting gives v2(3^Delta-1)=3942, so
W is odd integral. All quantities are positive and

```text
n-p=(295*2^(N-1)-400)/729>0.
```

The source prefix OOOOEOOOEE has affine triple
(2187,2363,1024). At n it ends at 3*2^(N-1)-1. The next
O^(N-1) ends at S_N=3^N-1, at full source clock N+9.
The paid head O^(N-1) ends at S_(N-1), at clock N-1.
The short prefix's parity can either be checked modulo 1024 or follows
from its integral endpoint: a first wrong parity in an E/O word creates
a binary denominator no subsequent odd numerator can cancel.

Let F be the first 3877 native letters from S_527 to 8, with 1921
O letters; let G be the first 3939 native letters from S_526 to 8,
with 1961 O letters. These are fully specified finite words, obtained
by ordinary iteration of integers of fewer than 850 bits. The evidence
reconstructs their letters, endpoints and counts. If two integer inputs
differ by a multiple of 2^M they share their first M native letters.
Here the lifted input differences have valuation 3942, so F and G
are native at S_N and S_(N-1). Their endpoints are respectively

```text
8+3^2448*2^65*W, 8+3^2487*2^3*W.
```

Three E letters give 1+3^2448*2^62*W and 1+3^2487*W.
On the source, another 31 repetitions of OE give 1+3^2479*W:
each repetition sends 1+A to 1+3A/4 and is native while 4 divides A.
Both paths from their S values now have 3942 letters. Thus the actual
entrance is (X,Y)=(1+v,1+6561v), with full clocks

```text
source N+3951, paid head N+3941.
```

The ten-letter difference is retained in every later relative clock.
To compute K further native letters, reduce v modulo 2^K using
3^Delta modulo 2^(3942+K). These are the actual letters of the
specified ordinary input; no giant integer needs to be expanded.

## Fixed input t=7429 and its trace

The retained eight decreasing centered junctions have relative clocks
and displacement ratio (Y-1)/(X-1):

| Source/head clocks | Ratio |
| --- | --- |
| 13/11 | 324 |
| 128/128 | 9 |
| 162/160 | 36 |
| 171/165 | 64 |
| 196/195 | 6 |
| 198/195 | 8 |
| 293/289 | 16 |
| 298/294 | 16 |

The actual head word OEOE then gives clocks 298/298 and ratio 9.
Exact common-preimage lookup through clock 2048 gives these 18 further
source-decreasing junctions, with both clocks nondecreasing:

| Source/head clocks | Ratio |
| --- | --- |
| 587/584 | 8/243 |
| 607/612 | 9/32 |
| 609/612 | 3/8 |
| 611/612 | 1/2 |
| 613/612 | 2/3 |
| 618/616 | 4/9 |
| 628/626 | 4 |
| 632/634 | 9/4 |
| 634/634 | 3 |
| 636/634 | 4 |
| 638/634 | 16/3 |
| 644/640 | 16 |
| 662/658 | 16 |
| 664/658 | 64/3 |
| 765/763 | 4 |
| 767/763 | 16/3 |
| 768/769 | 3/2 |
| 770/769 | 2 |

The evidence reconstructs every literal joining word, affine triple
and common root. A decrease of A*v+B relative to the preceding source
is checked by a nonpositive slope difference and a negative difference
already at v=3^2479; the actual v is larger. There is no further
common-root collision with source clocks 771,...,2048 and head clocks
769,...,2048. This is only a finite rectangle, not an all-clock claim.
Every source endpoint in the panel is still above the original n,
since it is at least (3^N-1)/2^(3942+2048)>n.

## A bounded residual policy and a noncentered repair

At each step choose the next native side giving smaller |N_c|. At a
nonzero local minimum, try all pairs of positive block lengths through
16. From clocks 298/299 with (N_c,U,V)=(2,2,27), its repair is

```text
source OOOOOEOEEOEE, head OOOEEEEO,
new clocks 310/307, new (N_c,U,V)=(-1,1,8).
```

At that state the next source letter gives (-19,3,16), the next head
E gives (-1,1,4), and no tested positive block pair of lengths at most
16 gives zero. The later 587/584 match already shows why this is a
failure of the bounded policy, not an all-clock barrier.

Three head E letters give 310/310 and (-1,1,1), hence X=Y+1.
The actual guard is X=1 modulo 8. Source OE therefore gives
(3X+1)/4<X at clock 312, while head EE gives (X-1)/4. This valid
integer source decrease need not preserve a centered-signature return.
It compares with the source at clock 310 only; a stored entry before an
intervening expansion still requires its own price comparison. The endpoint
remains above the original n. Insisting on one further O/E to the
form (9z+2,z) would miss this already available local decrease.

## Original-bank scope

[[theory/models_computation/source_elimination/L12887_original_bank_separation/_index|L12887 supplies a smaller OOE predecessor for this entire t=7429 original]].
Its selected-head trace is therefore not a counterexample to full-bank
payment. The explicitly different t*=7429+2^2048 has the same tested
binary histories and affine identities but a different ternary original
guard. Only that different input supplies the stated clock-zero and
finite inverse-bank obstruction. The two originals are never identified.
