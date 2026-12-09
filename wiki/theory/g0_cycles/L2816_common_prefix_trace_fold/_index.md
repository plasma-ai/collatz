---
name: theory/g0_cycles/L2816_common_prefix_trace_fold
desc: "An exact common-prefix half-mean fold, its full integer admission and primitive-period guard, and the ordinary obstruction of its source language."
tags: []
sources: []
id: L2816
statement: |
  Put U=(2,1,2,1,1,3), V=(2,2,2,1,2,1) and F=(3,1,1,1,1,3).
  For any finite positive-exponent word P, including the empty word, put
  t=length(P)+6 and R=sum(P)+10. Suppose (PU)(PV) is one primitive
  traversal of a positive odd integer cycle of the accelerated 3x+d map,
  where d is positive and odd. Then PF is a positive nonconstant odd
  integer cycle word at the same forcing, with actual primitive period
  at most t, strictly below the source period 2t. If x,y are the two
  source half-boundary values, its anchor is z=(x+y)/2. Writing C for
  the multiplier-three word carry and E=2^R+3^t, the decorated inverse
  is x=z-d(C(PU)-C(PV))/(2E), followed by the retained source word.
  In fact no positive ordinary source (d=1) has the word (PU)(PV),
  primitive or otherwise: its distinct half-boundary values would
  differ in absolute value by less than 2. No recognition or coverage
  assertion for arbitrary ordinary sources is included.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2816_common_prefix_trace_fold

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2816_common_prefix_trace_fold/_proof|_proof]]: Carry identity, complete integer closure, original-period decrease, decorated inverse and the source-language scope bound.

***

**Standing.** Author-recorded proof, tier 0; no independent review or Lean
warrant. The [proof](_proof.md) establishes full prime-power admission,
literal odd integer edges, nonconstancy and the original primitive-period
decrease. The inverse retains the admitted source word and phase; it is not
an unguarded inverse on arbitrary decorations.

The [[research/g0_cycles/nonaffine_words/trace_folds/evidence/_index|exact controls]]
check complete native source and target orbits for seven prefixes. The
ordinary source language is already excluded by the boundary-difference
bound, so this conditional construction supplies no previously unknown
ordinary cycle or unrestricted source selector.

The [[research/g0_cycles/nonaffine_words/trace_folds/_index|trace-fold sketch]]
separates this proved family from the open carry-word membership and
ordinary coverage questions. Its sibling
[[theory/g0_cycles/L2804_half_mean_conductor/_index|half-mean conductor identity]]
provides related mean-return arithmetic; the present proof is self-contained.

## Roadmap

The stated common-prefix trace-fold construction and source-language obstruction are closed at author standing (tier 0; no independent review or Lean formalization). Resolving carry-word membership and unrestricted ordinary source coverage in [[research/g0_cycles/nonaffine_words/trace_folds/_index|the trace-fold sketch]] remains open.
