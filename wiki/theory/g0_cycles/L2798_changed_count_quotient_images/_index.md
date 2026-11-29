---
name: theory/g0_cycles/L2798_changed_count_quotient_images
desc: "Centered-residue quotient images give literal changed-count cycles with full denominator cancellation and an admitted inverse; existence remains conditional."
tags: []
sources: []
id: L2798
statement: |
  Let a primitive rational odd cycle of an odd map m x+d, m>=3 and d odd,
  have K nonzero phases X_i of one sign and common odd reduced denominator b.
  Choose integer powers of two P_i, odd p>0, integer q>=2, R>=0, and require
  gcd(q,b/gcd(b,p))=1. Form centered-residue lifts of p P_i X_i modulo q,
  divide their differences by q, and remove the power of two. Any directed
  cycle of actual odd-map edges on the resulting candidates, embedded in one
  cyclic subsequence of the K source phases, has its literal target word,
  common reduced denominator exactly b/gcd(b,p), and the decorated inverse
  X_i=(q P'_j Y_j+r_j)/(p P_i). Its distinct vertex count is its primitive
  period. Integer sources therefore give integer targets with unchanged
  forcing. Requiring the source sign, excluding 1 in the positive 3x+1 case,
  and imposing smaller original lexicographic rank (period, absolute maximum)
  gives a nontrivial rank-decreasing literal target. No existence of an
  accepted cycle is asserted.
status: proved
tier: 0
lean: Collatz.L2798.claim
depends_on: []
created: 2026-10-27T18:23:55Z
updated: 2026-11-25T01:24:40Z
---

# theory/g0_cycles/L2798_changed_count_quotient_images

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2798_changed_count_quotient_images/_proof|_proof]]: Exact residue construction, whole-conductor proof, cyclic clock and decorated inverse.

***

## Construction and scope

A rational odd phase has odd numerator and odd denominator. The source
rows are 2^e_i X_(i+1)=m X_i+d with exact e_i>=1. The powers P_i are
positive integer powers of two; a canonical choice is described in the
[proof](_proof.md). The residue radius R is an integer. The target uses
actual successor edges and a single cyclic subsequence of source phases.
It need not have the source's counts or clock.

The inverse is on admitted decorations, retaining the source word and
selected phase labels. It is not an inverse from an arbitrary bare target.
The literal equations preserve the same d, including d=1 on the ordinary
domain. Positivity, nontriviality and rank are explicit acceptance tests.

The [complete proof](_proof.md) establishes the conditional consumer.
The [[research/g0_cycles/nonaffine_words/quotient_images/_index|source-only construction and controls]]
include positive multiplier-five cycles, signed unit cycles, changed
forcing, and full cancellation of the factor 186793 on a rational source.
The [[research/g0_cycles/nonaffine_words/quotient_images/evidence/_index|exact evidence replays all literal edges, inverse rows and conductors]].

**Standing.** Author-recorded proof and exact evidence. The declaration
named in the `lean:` field, `Collatz.L2798.claim`, exists in the Lean corpus
and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays as
recorded (tier 0). No independent review or proof of ordinary coverage is
retained.

## Roadmap

The conditional statement is proved. The missing implication is
[[research/g0_cycles/nonaffine_words/quotient_images/_index|uniform nontrivial lower-rank output from full positive ordinary closure]].
This is a supplier gap, not a missing fixed-point or denominator formula.
