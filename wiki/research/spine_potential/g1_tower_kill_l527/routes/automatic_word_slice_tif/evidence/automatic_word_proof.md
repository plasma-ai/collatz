---
name: research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/evidence/automatic_word_proof
title: Exact infinite argument for the dyadic block witness
desc: |
  Exact word-side DIV* and H1 proofs for the ceil-defined dyadic block
  witness, with exact prefix counts, all late pd positions identified,
  and a five-state automaton recognizing its binary threshold.
tags: []
sources: []
created: 2026-07-31T15:26:17Z
updated: 2026-10-22T02:27:14Z
---

# Exact infinite argument for the dyadic block witness

***

**Standing.** This literal word-side membership argument and its
composition with the [seed irrationality proof](../seed_irrationality.md)
have an independent whole-conclusion review and a separate passing
grade. The [retained verification package](verify/seed_irrationality/_index.md)
records the exact scope and independence qualifications. The definitions
are word-side definitions; no integer realization is assumed.

## The word and its machine

Set `w_0 = 0`. For `m >= 0`, on `[2^m, 2^(m+1))` put

    w = 1^{d_m} 0^{2^m-d_m},    d_m = ceil(2^(m+1)/3).

In a positive integer's canonical binary expansion, remove the initial
`1`. The remaining `m` bits encode an integer `q`; membership in the
one-run is exactly `q/2^m < 2/3`. Comparing those bits to the infinite
binary expansion `.101010...` implements this strict inequality. A
finite prefix equal to the corresponding threshold prefix is still
strictly less than the infinite threshold. Consequently the two equality
states output `1`.

The five states are `S` (start), `E1` (equal so far, next threshold bit
`1`), `E0` (equal so far, next threshold bit `0`), `L` (less), and `G`
(greater or the canonical input `0`). Their transitions and outputs are:

| State | Read 0 | Read 1 | Output |
| --- | --- | --- | ---: |
| S | G | E1 | 0 |
| E1 | L | E0 | 1 |
| E0 | E1 | G | 1 |
| L | L | L | 1 |
| G | G | G | 0 |

This proves the machine description for every canonical binary input;
the finite check compares it with the literal formula below `2^17`.
Arbitrarily long finite one-runs and infinitely many zeros also show
that the word is not eventually periodic.

## The pd predicate and H1

Let `a_n` be the length of the one-run beginning at `n`, with `a_n = 0`
when `w_n = 0`, and define `B_n = 3a_n-2n`. A position is pd when
`B_n >= B_k` for every `k >= n`. H1 means

    for every V there is N such that
    n >= N and n pd imply a_n > V.

These are the positional score and TENDING convention in
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601's word vocabulary]],
consistent with
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577's anchor-score dictionary]].
Their use here requires only these definitions, not an assertion about
which words have integer realizers.

The blocks with `m = 0,1` join the beginning of block `m = 2` into the
initial one-run at positions `1..6`. For `m >= 2`, every block has a
nonempty zero-run; for `m >= 3`, its dyadic start `r = 2^m` is an
anchor of depth `d_m`. Its score is

    B_r = 3d_m-2^(m+1) = 2 if m is odd, 1 if m is even.

At offset `l` inside that one-run the score is `B_r-5l`, and at a
zero the score is `-2n`. Thus every position `n >= 8` has `B_n <= 2`,
and infinitely many future odd-indexed anchors attain `2`. The late
pd positions are exactly `n = 2^m` with odd `m >= 3`, and their
depths `d_m` tend to infinity. This proves H1 in its eventually-always
form, including all late pd positions. The finite initial pd positions
are `1,2,3`; they do not affect the eventual statement.

## Exact counts and DIV*

Write `O_N = sum_{k<N} w_k`. Pairing consecutive block depths gives,
for every `j >= 0`,

    d_(2j) + d_(2j+1) = 2*4^j+1,
    O_(4^j) = (2*4^j-2)/3+j,
    O_(2*4^j) = (4*4^j-1)/3+j.                       (1)

All counts in (1) include the block at position `1`. They are sums
of the ceil-defined lengths; a sum of floors does not count this word.
In particular `O_N = (2/3)N+O(log N)` at dyadic boundaries. For
`P_N = 3^{O_N}/2^N`, this yields

    log_2 P_N = ((2/3)log_2 3-1)N+O(log N) -> infinity

on those boundaries; the coefficient is positive since `9 > 8`.
Within each block `P_N` increases by a factor `3/2` through each one
and decreases by a factor `1/2` through each zero. Its minimum on a
block is therefore at one of its two endpoints. Both endpoint sequences
tend to infinity, so `P_N -> infinity` along all positions.

With the finite nonnegative rational sum

    S_N = sum_{k<N} w_k 2^k 3^{-O_(k+1)},

we have `P_N(1+S_N) >= P_N -> infinity`, which is DIV* as defined in
L601. This proves membership, separately from seed irrationality.

## Finite checks

The entry point [main.py](main.py) verifies the literal word and machine
through `2^17` letters, and the suffix-record pd calculation below
`2^14` using a complete later odd anchor within the computed interval.
The infinite future bound `B_n <= 2` is supplied by the argument above,
not by the finite suffix maximum. The entry point also compares exact
boundary counts and detects the floor mutation at index `3`. These
checks neither establish infinite membership on their own nor assert
integer realizability.
