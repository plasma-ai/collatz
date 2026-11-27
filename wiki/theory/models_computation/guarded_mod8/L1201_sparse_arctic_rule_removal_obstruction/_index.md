---
name: theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction
desc: "Sparse nonnegative arctic B/D stages cannot finish on labelled T7."
tags: []
sources: []
id: L1201
statement: |
  Use the prefix-mod-16 T7 system of L1200. Each stage uses a finite-dimensional
  affine arctic interpretation over {-infinity,0,1,...}, with homogeneous last
  row (-infinity,...,-infinity,0) and, for each symbol, finite M00 or finite
  first affine constant. All remaining rules compare weakly entrywise on the
  nonhomogeneous rows. A strict rule has, in every column of row 0, x>y or
  x=y=-infinity, with other rows weak. A stage removes only B rules in the
  forward top form or only D rules in the reversed top form, while retaining A.
  No finite sequence of such stages removes all B or all D. In every stage,
  all three B rules and the seven D copies fR at prefix labels 9,11;
  fftR at labels 4,7,15; and fttR at labels 13,15 remain. Dimensions and
  nonnegative coefficients may vary without bound between stages.
  [arithmetic: max-plus; input: all finite canonical positive numerals]
status: proved
tier: 0
depends_on: ["L1200"]
created: 2026-10-24T11:22:40Z
updated: 2026-10-24T11:27:40Z
---

# theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_proof|_proof]]: Sparse support rates and positive expanding matched segments forbid B/D rule removal.

***

This rules out the stated arctic certificate scheme, including sparse,
dense and nonsynchronizing interpretations. It proves no Collatz convergence
statement. The particular restriction that A remains weak is essential to
the stated scope.

## Dependency roles

[[theory/models_computation/guarded_mod8/L1200_guarded_mod8_rewriting_equivalence/_index|L1200 supplies the exact guarded system and canonical simulation]].
The [proof](_proof.md) derives the finite automaton reduction, sparse rate
comparison and positive-integer family directly. No external barrier
theorem or bounded UNSAT result is a premise.

## Standing

Author-recorded, tier 0. The written argument is the warrant for the quantified statement. Finite exact checks test the stated constructions; they are neither an independent proof review nor a Lean proof. The minimum-rate argument, arithmetic window smoothing and
configuration matching are included in Sections C--F. They have not received
an independent whole-statement verification.

## How to verify

Read the full proof, including the affine coordinate in dimension 16(d+1),
unit decrease at a top rewrite, and the order of the probability parameters.
From the repository root run `uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/evidence/main.py`.  Those checks cover the block arithmetic, labels, calibration witnesses
and controls; they do not replace the asymptotic proof.

## Roadmap

No gap remains in the stated obstruction at author-recorded standing.
Signed arctic weights, deletion of A by another processor, general local
termination restrictions and lexicographic orders lie outside the statement.
[[research/models_computation/guarded_mod8_termination/_index|The research sketch]] keeps these limits explicit.
