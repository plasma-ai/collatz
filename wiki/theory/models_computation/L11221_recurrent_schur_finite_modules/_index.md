---
name: theory/models_computation/L11221_recurrent_schur_finite_modules
title: "Exact recurrent and Schur module controls"
desc: "Complete finite coefficient modules, useful flags, primitive pairs and two explicit block-closure counterexamples."
tags: []
sources: []
id: L11221
statement: |
  The seven source-specific coefficient modules, three first useful flags and three coupled Schur free modules in the proof and retained recurrent_*.json inputs have their stated ranks, integral saturation, exact useful witnesses and full primitive source-pair prices. The dense aligned 3 by 3 coefficient matrix in the proof has determinant -16/729. At the actual (n,d,J)=(4,6,9) Schur system, the specified reduced cross-ratio has coprime numerator and denominator of degrees 14 and 12 with 13 nonzero coefficients each; thus row and column rescaling cannot restore a monomial kernel. All norm comparisons concern selected witnesses, not shortest-vector or uniform bounds.
status: proved
tier: 0
depends_on: [L11220]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T03:25:17Z
---

# Exact recurrent and Schur module controls

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11221_recurrent_schur_finite_modules/_proof|_proof]]: Complete finite coefficient modules, useful flags, primitive pairs and two explicit block-closure counterexamples.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) states the complete scope and remaining limitations. No independent review is claimed.

**How to verify.** From the repository root run

```sh
uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part recurrent_modules
```

The finite replay checks retained exact inputs; universal conclusions rest on the mathematical proof. Also run the `schur_lifts`, `schur_block` and `recurrent_sources` parts for the lifted modules and explicit counterexamples.

## Roadmap

The stated result is complete. Uniform actual-source useful height and native transfer remain open in the [[research/models_computation/source_arithmetic_tools/mahler/schur_lifting|coupled source sketch]].
