---
name: theory/g0_cycles/L2818_chain_free_state_descent
desc: "An explicit two-state word grammar halves primitive periods without any equal-clock half cut and admits arbitrarily large rational minima."
tags: []
sources: []
id: L2818
statement: |
  Use the two triples P and N displayed in this claim's proof, with
  target counts (8,13) and (11,17). For any odd list of these blocks,
  concatenate their first and second source words on alternating tracks
  U,V, exchanging the tracks after every block, and concatenate their
  target words into F. Put t=length(F), R=sum(F), D=2^R-3^t, and
  suppose D>0. Then q(UV)=q(F), with q as in L2817. At every positive
  odd forcing admitting either word, both complete literal integer
  orbits are admitted and their boundary anchors satisfy
  x=(z+5d)/2, y=(z+3d)/4, z=x+2y-4d. No rotation of UV has a
  t-letter window of total R. If UV is primitive, its target is
  nonconstant and has smaller actual primitive period. For every odd
  prime r>=3, the balanced r-block construction in the proof is
  primitive of source period 2t and target period t and, at unit
  rational forcing, has minimum greater than r*22567/128304. Thus this
  accepted language has unbounded normalized minimum. No coverage of
  ordinary source words is asserted.
status: proved
tier: 0
depends_on: [L2817]
created: 2026-10-28T20:12:26Z
updated: 2026-10-28T20:12:26Z
---

# theory/g0_cycles/L2818_chain_free_state_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2818_chain_free_state_descent/_proof|_proof]]: Unequal-clock exchange identities, full phase reconstruction, absence of half cuts and an infinite primitive family.

***

**Standing.** Author-recorded proof, tier 0; no independent or Lean
warrant. The [proof](_proof.md) consumes
[[theory/g0_cycles/L2817_weighted_trace_admission/_index|L2817's full conductor admission]].
The source language is explicit and conditional. No displayed example
has forcing 1 as an integer orbit.

The [[research/g0_cycles/nonaffine_words/state_rewrites/evidence/_index|exact checks]]
test every literal phase through r=503, alongside the written infinite
argument. The
[[research/g0_cycles/nonaffine_words/state_rewrites/_index|coverage sketch]]
keeps ordinary source selection open.

## Roadmap

The stated grammar and infinite-family results are proved. Ordinary
source coverage is a separate unresolved problem.
