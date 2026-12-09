---
name: theory/models_computation/L10897_linear_squarefree_rigidity
title: "No linear threshold forces squarefree binary recurrences"
desc: "Numerical-semigroup coefficients give binary prefixes of unbounded length-to-degree ratio with a repeated unit root."
tags: []
sources: []
id: L10897
statement: |
  Proposed assertion: there exists a real C>0 such that, for every
  nonzero binary word of length B whose minimum rational forward recurrence
  has degree h>=1, B>=C h forces its primitive recurrence to be a monomial
  times a squarefree product of cyclotomic polynomials. In particular the
  proposal C=4 would have this consequence.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T22:54:28Z
updated: 2026-12-09T08:08:24Z
---

# No linear threshold forces squarefree binary recurrences

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10897_linear_squarefree_rigidity/_refutation|_refutation]]: Numerical-semigroup coefficients give binary prefixes of unbounded length-to-degree ratio with a repeated unit root.

***

**Statement.** Proposed assertion: there exists a real C>0 such that, for every nonzero binary word of length B whose minimum rational forward recurrence has degree h>=1, B>=C h forces its primitive recurrence to be a monomial times a squarefree product of cyclotomic polynomials. In particular the proposal C=4 would have this consequence.

The [refutation](_refutation.md) gives h=17, B=72 and an unbounded family. [[theory/models_computation/L10900_fourfold_binary_filter_separation/_index|Direct useful separation]] remains open in the general case.

**Verification.** Author-recorded, tier 0; no independent review or
Lean proof is claimed. The finite checks are described in
[[research/models_computation/source_sensitive_nonvanishing/evidence/_index|the deterministic evidence index]]. From the
repository root run `uv run --no-sync python wiki/research/models_computation/source_sensitive_nonvanishing/evidence/main.py`. Finite checks do
not replace a proof or construct an infinite ordinary source.

## Roadmap

The stated refutation of linear-threshold squarefree cyclotomic rigidity is closed at author standing (tier 0; no independent review or Lean formalization). Resolving direct geometric filter separation in [[theory/models_computation/L10900_fourfold_binary_filter_separation/_index|the open proposal L10900]] remains open.
