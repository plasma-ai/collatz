---
name: theory/models_computation/L19_immortal_tag_configurations/_proof
title: Proof of L19 (immortal tag configurations)
desc: |
  Proof of L19 (immortal tag configurations): both periodic traces
  as exact finite computations (the period-40 trace in the
  appendix), the census method with its tripwires and grounding,
  the two-pattern R-avoidance argument, and the corollary that no
  global termination certificate exists.
tags: []
sources: []
created: 2026-07-23T16:52:38Z
updated: 2026-07-23T16:52:38Z
---

# Proof of L19 (immortal tag configurations)

***

Conventions as in
[[theory/models_computation/L17_tag_system_equivalence/_index|L17]]: one
step of D reads the head symbol, deletes the first two symbols, and
appends the head's production (P(a) = bc, P(b) = a, P(c) = aaa);
words of length < 2 are halted. R is the language
a\*(bc)\* U (bc)\*a\* U c(bc)\*a\* of
[[theory/models_computation/L18_regular_over_approximation/_index|L18]].

## (i) The period-4 cycle

Each arrow is one step, an exact finite computation checkable by
hand:

    aabcabcaaa -> bcabcaaabc -> abcaaabca -> caaabcabc -> aabcabcaaa

step^4(u) = u for u = aabcabcaaa, and none of the three intermediate
words equals u, so the period is minimally 4.

## (ii) The period-40 cycle

v = a^9 bc a^3 (as a word: aaaaaaaaabcaaa) satisfies step^40(v) = v;
the full trace is the appendix below. Minimality: v does not occur
strictly inside the trace, and in fact all 40 iterates are pairwise
distinct.

## (iii) The census

The scan classifies every nonempty word over {a, b, c} of length
<= 11 -- there are (3^12 - 3)/2 = 265,719 -- by running D with a
global memo and three tripwires: a repeat inside the current path
that is NOT one of the two known cycles raises (a third cycle would
be a finding against the claim), a step or length guard hit raises
(a guard hit would be an unresolved word; the claim asserts zero),
and any first pure-a hit a^k outside 2 <= k <= 29 raises. Outcomes:
every word halts, first reaches a pure-a word a^k with
2 <= k <= 29, or enters one of the two cycles of (i)/(ii). For each
k in 2..29 the run of D from a^k halts, by direct simulation to the
halt word "a" -- this grounds outcome (b) with no dependency beyond
the finite computation itself; equivalently, L17 (iii) plus the
T-orbit of each k <= 29 reaching 1 predicts the same thing, and the
two agree. The first-hit bound is sharp: 29 is attained, and
first-hit is the right reading -- later pure-a words on the same run
can exceed 29 (the run from a^21 later passes a^32).

Immortal counts by start length: none below 9, then 486 / 3,888 /
10,692 at lengths 9 / 10 / 11 -- 15,066 immortal start words in
total, every one entering the period-4 or the period-40 cycle.

The on-cycle words themselves have lengths 9..10 (period 4) and
9..17 (period 40); the minimal on-cycle length is 9 for both cycles
(abcaaabca on the 4-loop, aaabcbcaa on the 40-loop). Start words of
length <= 11 therefore meet both cycles directly inside the census
range, while the longer on-cycle words (up to length 17) are
certified by the traces of (i)/(ii), not by the census.

## (iv) Both cycles avoid R

In every word of R, the letter a is confined to ONE end: the shape
a^i (bc)^j has its a-block as a prefix, and (bc)^j a^i and
c (bc)^j a^i have it as a suffix; no shape admits a maximal a-block
with b/c on both sides, and no shape admits nonempty a-blocks at
both ends of a word containing b or c. So EITHER pattern -- (crit-1)
some maximal a-block has b/c on both sides, or (crit-2) the word
starts and ends in a while containing a b or c -- implies
non-membership in R.

Every one of the 44 on-cycle words (4 + 40) exhibits at least one of
the two patterns: 35 contain an internal a-block, and the remaining
9 -- all on the period-40 cycle, v = a^9 bc a^3 among them -- are
crit-2 words, with a-blocks at both ends and the bc between. The
evidence additionally confirms non-membership word-by-word with two
independent R-testers. (An earlier justification claimed every loop
word has an a-block STRICTLY between b/c letters; the 9 crit-2 words
are counterexamples to that phrasing, while the conclusion stands.)

Consequently: no configuration on either cycle is reachable from any
encoding (reachable configurations stay in R by L18), no on-cycle
word is pure-a (immediate from either pattern), and the corollary
below does not touch R-relative certificate search.

## Corollary: no global termination certificate

u is an immortal configuration: its run is infinite. A certificate
sound for termination from ALL configurations -- a monotone
well-founded interpretation on the full word set, a global path
order, a global match-bound certificate, or any other method whose
soundness statement quantifies over every start word -- would prove
that run finite, a contradiction. So no such certificate exists for
D. What remains possible is certification relative to a step-closed
superset of the encodings that excludes the cycles; R is such a set,
and by L18 (delta) termination on R is exactly the conjecture. QED.

## Appendix: the period-40 trace

    aaaaaaaaabcaaa -> aaaaaaabcaaabc -> aaaaabcaaabcbc ->
    aaabcaaabcbcbc -> abcaaabcbcbcbc -> caaabcbcbcbcbc ->
    aabcbcbcbcbcaaa -> bcbcbcbcbcaaabc -> bcbcbcbcaaabca ->
    bcbcbcaaabcaa -> bcbcaaabcaaa -> bcaaabcaaaa -> aaabcaaaaa ->
    abcaaaaabc -> caaaaabcbc -> aaaabcbcaaa -> aabcbcaaabc ->
    bcbcaaabcbc -> bcaaabcbca -> aaabcbcaa -> abcbcaabc ->
    cbcaabcbc -> caabcbcaaa -> abcbcaaaaaa -> cbcaaaaaabc ->
    caaaaaabcaaa -> aaaaabcaaaaaa -> aaabcaaaaaabc -> abcaaaaaabcbc ->
    caaaaaabcbcbc -> aaaaabcbcbcaaa -> aaabcbcbcaaabc ->
    abcbcbcaaabcbc -> cbcbcaaabcbcbc -> cbcaaabcbcbcaaa ->
    caaabcbcbcaaaaaa -> aabcbcbcaaaaaaaaa -> bcbcbcaaaaaaaaabc ->
    bcbcaaaaaaaaabca -> bcaaaaaaaaabcaa -> aaaaaaaaabcaaa
