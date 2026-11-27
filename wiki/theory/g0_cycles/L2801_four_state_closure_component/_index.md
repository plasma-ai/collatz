---
name: theory/g0_cycles/L2801_four_state_closure_component
desc: "A four-state rewrite lowers original primitive-period/maximum rank on an explicit cyclic return language."
tags: []
sources: []
id: L2801
statement: |
  Let a primitive traversal of a nontrivial positive ordinary odd
  Collatz cycle be a cyclic concatenation of U_r=(1^r,2,3,7), r>=3.
  Replace each U_r by V_r=(3,1^(r-1),3,4,3). Four specified affine
  states construct a positive nontrivial ordinary literal cycle with
  the same presented length K and exponent total A. Its actual
  primitive period K' is at most K and its odd maximum M' satisfies
  M'<=M-2. The target is an admitted centered-residue quotient-image
  component with q=9, some odd p and finite integer radius, and the
  decorated inverse of L2798. Consequently a globally least
  nontrivial ordinary source in the original lexicographic rank (K,M)
  cannot have this language. No uniform source coverage is asserted.
status: proved
tier: 0
depends_on: [L2798]
created: 2026-10-27T19:33:11Z
updated: 2026-10-27T19:33:11Z
---

# theory/g0_cycles/L2801_four_state_closure_component

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2801_four_state_closure_component/_proof|_proof]]: Four affine states, complete ordinary closure and contextual peak comparisons supply a strict literal target.

***

For accelerated unit rows F_e(x)=(3x+1)/2^e, the construction applies to
one whole positive ordinary source. No parity or coprimality condition on
its counts is added. A repeated presentation earns no descent.

The [proof](_proof.md) supplies every mixed-block seam, integrality,
literal valuations, positivity, nontriviality and the original rank comparison.
Its quotient interpretation uses
[[theory/g0_cycles/L2798_changed_count_quotient_images/_index|L2798's decorated inverse and whole denominator transport]].
The [[research/g0_cycles/nonaffine_words/quotient_images/evidence/_index|exact evidence]]
checks the five affine identities, 138 guarded primitive samples, retained
quotient rows and native control defects. These tests do not prove coverage.

**Standing.** Author-recorded proof, tier 0. No independent or Lean warrant.

## Roadmap

The conditional construction is proved. The target can leave the source
language, so this is not an iterable exclusion of all cycles in the language.
The [[research/g0_cycles/nonaffine_words/quotient_images/closure_components|ordinary coverage link]]
remains open; this result excludes the language only for a globally least
hypothetical countercycle.
