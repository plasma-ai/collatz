---
name: research/spine_potential/g1_tower_kill_l527/routes/complexity_amplification_floor
desc: |
  The complexity floor for the tower seed is equivalent to
  irrationality by the one-sided eventual-periodicity theorem.
  Exact finite reconstruction gives full seed complexity through
  length 12 and cumulative kernel ranks through 255, but parity
  complexity already exceeds n+1 at length 13. The floor supplies
  no independent arithmetic input for excluding an integer seed.
tags: []
sources: []
status: open
created: 2026-07-31T17:35:00Z
updated: 2026-10-20T01:14:12Z
---

# research/spine_potential/g1_tower_kill_l527/routes/complexity_amplification_floor

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

***

**Status: open route, author-recorded at tier 0.** The subspace proposal
is shared with
[[research/spine_potential/g1_tower_kill_l527/routes/sunit_alignment_bridge/_index|sunit_alignment_bridge]].
The finite tower measurements do not prove a statement about all H1 words.

## The reformulation (implication direction: STRONGER)

THE FLOOR: for every H1 word `w`, the subword complexity of the binary
digit stream of its 2-adic seed satisfies `p_bits(nu(w))(n)>=n+1` for
all `n>=1`. For a single seed this is **equivalent to irrationality**,
and hence stronger than nonintegrality.

The one-sided input is
[[../library/lothaire_2002_algebraic_combinatorics_words/_index|Lothaire, chapter 1, Theorem 1.3.13]],
on chapter-file page 19: for an infinite word involving `k` letters,
eventual periodicity is equivalent to `p(n)<n+k-1` for some `n`.
For a binary word involving both letters this reads `p(n)<=n`.
A one-letter word is constant and fails the floor directly. The printed
proof uses a finite factor graph with one outgoing edge at each vertex
when successive complexities agree. The two-sided theorem in
[[../library/morse_hedlund_1938_symbolic_dynamics/theorem_7_4|Morse--Hedlund 7.4]]
is contextual, not the one-sided input.

The digit/rational bridge is elementary. An eventually periodic binary
expansion sums to a rational number by a geometric series. Conversely
write a rational element of `Z_2` as `m/n` with `n` odd. Its digit
recursion is `r_0=m`, `r_(j+1)=(r_j-n b_j)/2`, where `b_j` is the
unique bit making the numerator even. The integral remainders stay in
the finite interval `|r_j|<=max(|m|,|n|)` and the recursion is
deterministic, so they and the bits are eventually periodic. Thus the
floor is exactly the irrationality question for this seed. This
argument is author-recorded; it adds no arithmetic theorem forcing
the floor on the tower.

## The machine datum (maximal complexity amplification)

The exact eleven-block reconstruction is retained in the
[[research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/tower_mahler_obstruction/_index|tower repackaging account and its evidence]].
On 162988 parity letters, input complexity is `n+1` through length 12
but `p(13)=15`; the factor `0 1^11 0` appears at the beginning.
Consequently this datum does not establish a quasi-Sturmian input.
The first 162988 seed digits contain all `2^n` binary factors for
`1<=n<=12`, with a retained position witness for every length-12 word.

Define cumulative 2-kernel rank at depth `e` using all streams
`(bit_(2^a k+r))_(0<=k<512)` with `0<=a<=e` and `0<=r<2^a`.
For depths `0,...,7` the ranks are `1,3,7,15,31,63,127,255`;
the Thue--Morse control gives `1,2,2,2,2,2,2,2`. The earlier unretained
measurement did not specify its convention; these figures state theirs.
The carry mutation `C -> C+2^17` preserves bits below 17 and flips
bit 17, but also changes higher bits, starting at 18. At this precision
it changes 81856 bits. The residue difference is exactly
`-2^17 (3^O)^(-1)` modulo `2^N`, so no single-bit-only law follows.
These are finite observations, not an infinite complexity theorem.

## Polarity inversion (why the floor, not identification)

A nonnegative integer seed has an eventually zero digit stream.
Neither the finite ranks nor the measured beta values exclude that
possibility after the inspected prefix. In particular no theorem
`beta(N)/N -> 1` is available for the tower. The published
[[../library/adamczewski_bugeaud_2007_digit_complexity/theorem_1b|Adamczewski--Bugeaud Theorem 1B]]
assumes an irrational algebraic p-adic number and concludes superlinear
digit complexity; it neither proves the irrationality hypothesis nor
requires maximal `2^n` complexity. Its statement is read; its proof is
not consumed here. No automatic-word value theorem is applied to the
tower seed.

## Lens

The stream is the binary expansion of the negated carry deposit sum.
Deleting the odd-branch constant rebuilds zero carry and zero seed.
The ghost of L34 supplies no actual carry stream. Negation transports
the arithmetic to the `3n-1` map with the appropriate seed sign; no
sign-independent conclusion about positive integer realizers follows.

## What would sharpen it

The separate [[theory/g1_tower/L822_cascade_tower_seed_irrationality/_index|L822
value argument]] proves irrationality for this literal seed. The floor
equivalence itself supplies no independent arithmetic method. The named finite
extensions have been executed and supply no control on the unread
tail. The
[[research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/tower_mahler_obstruction/quality|tower's exact quality screen]]
also leaves raw and one-tail approximants uniformly below the needed
asymptotic margin. A renewed attack needs a new digit-transfer or
growing-dimension theorem; increasing these finite tables does not
supply it. The general floor remains open, and this single-word
reformulation is a screen rather than an independent arithmetic engine.
