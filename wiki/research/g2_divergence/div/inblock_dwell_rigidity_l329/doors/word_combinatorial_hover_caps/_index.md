---
name: research/g2_divergence/div/inblock_dwell_rigidity_l329/doors/word_combinatorial_hover_caps
desc: |
  Walled door: cap an individual hover run's dwell by in-block word
  combinatorics alone. Walled by L329(f), a theorem: for every j,
  arbitrarily long forced words have nonempty real-interval realizer
  sets (greedy corridor coding of rotation by log2(3)-1, up to o(1)
  corrections), so no absolute dwell cap exists at word level. The
  live edge is exactly OUTSIDE the wall: integer realizability of the
  word classes, which L329(c) prices -- the route the dwell-cap
  theorem L343 took.
tags: []
sources: []
status: walled
created: 2026-07-23T23:30:00Z
updated: 2026-10-07T20:46:09Z
---

# research/g2_divergence/div/inblock_dwell_rigidity_l329/doors/word_combinatorial_hover_caps

[[research/g2_divergence/div/inblock_dwell_rigidity_l329/doors/_index|..]]

***

**Status: walled.**

**The approach.** L329(e) caps hover COUNT but not hover DWELL; a
per-run dwell cap 2^{beta j} with beta < 18/25 would close the hover
channel outright through
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]](e).
The naive hope: the no-11/no-222 language is thin, so perhaps
sufficiently long in-block words are outright impossible -- a dwell
cap from combinatorics alone.

**The wall (a theorem, L329(f)).** For every j and every length M
there is an admissible in-block word of length M with a NONEMPTY
real-interval realizer set: the greedy region-forced induction of
[_proof.md](../../../../../../theory/g2_divergence/div/L329_inblock_dwell_rigidity/_proof.md) (f) never terminates, because the letter
dynamics is, up to o(1) corrections, the width-1 log2-corridor
coding of the irrational rotation by log2(3) - 1. So no finite
word-combinatorial obstruction exists, at any j. The exhaustive
small-scale census is a fence datum pointing the same way: real
integers track the sub-modulus corridor budget from just below
(per-block max dwell 8, 8, 9, 10, 11 against L*(j) = 10, 11, 11,
12, 13 at j = 12..16) -- the language is not thin enough, ever.

**The boundary of the wall (what remains alive).** The wall stops
word-only arguments; it says nothing against pricing INTEGER
realizability -- whether the unique residue representative of a long
word class actually lands in its realizer arc. That is exactly
L329(c)'s currency, and the dwell-cap theorem
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]]
(dwell_j <= 2 L*(j) - 1 unless eventually periodic) was in fact
proved through that residue/suffix side, closing the hover channel
on distinct-values orbits and vindicating this wall's direction
sign. Nothing here consumes it.
