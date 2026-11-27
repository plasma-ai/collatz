---
name: theory/g0_cycles/L11652_universal_guarded_convolution
desc: "The universal same-count positive-convolution spacing-guard assertion fails on a five-letter denominator-13 source."
tags: []
sources: []
id: L11652
statement: |
  For every primitive positive exponent word w of length K and total A satisfying 3^K<2^A<=(10/3)^K, there is a positive exponent word f with the same counts, not a cyclic rotation of w, and a literal positive cyclic convolution certificate as defined in L2787 for which at least one of the two integer-spacing carry guards in L2788 is strictly below 2.
status: refuted
tier: 0
depends_on: ['L2788']
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T10:57:18Z
---

# theory/g0_cycles/L11652_universal_guarded_convolution

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11652_universal_guarded_convolution/_refutation|_refutation]]: Exact argument and scope of L11652.

***

**Statement.** For every primitive positive exponent word w of length K and total A satisfying 3^K<2^A<=(10/3)^K, there is a positive exponent word f with the same counts, not a cyclic rotation of w, and a literal positive cyclic convolution certificate as defined in L2787 for which at least one of the two integer-spacing carry guards in L2788 is strictly below 2.

**Standing.** Author-recorded refutation, tier 0.
The [[theory/g0_cycles/L11652_universal_guarded_convolution/_refutation|complete argument]] carries the stated scope.
No independent verification or Lean warrant is claimed.

**Scope.** This refutes a universal statement about words and rational fixed points, not the ordinary-source supplier and not L526.

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/residue_lag_transport/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/residue_lag_transport/evidence/_index|evidence contract]] separates exact certificate
replay from bounded discovery. It reads no scratch file or cached success.

## Roadmap

The statement is refuted at author standing.
The [[research/g0_cycles/nonaffine_words/residue_lag_transport/_index|ordinary-source sketch]] records the remaining target
selection and original-rank obligations; it supplies no uniform coverage.
