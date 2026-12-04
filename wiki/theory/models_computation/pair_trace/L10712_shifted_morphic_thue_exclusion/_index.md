---
name: theory/models_computation/pair_trace/L10712_shifted_morphic_thue_exclusion
desc: "Positive carry histories exclude every fixed shifted Thue–Morse tape when Q squared exceeds P."
tags: []
sources: []
id: L10712
statement: |
  Let P,Q be coprime integers with P>Q>=2 and Q^2>P, and let c_0,c_1
  be distinct positive integers. Write tau_i=popcount(i) mod 2.
  For every fixed q>=0 and epsilon in {0,1}, there is no infinite
  positive integer history Q x_(n+1)=P x_n+c_(tau_(q+n) xor epsilon).
  Consequently no divergent positive integer shortcut Collatz orbit has
  a parity tail equal to a suffix of the concatenation
  w_(tau_0 xor epsilon) w_(tau_1 xor epsilon) ... for two fixed
  nonempty binary words w_0,w_1. Their lengths and odd counts may differ.
  This does not exclude arbitrary switching or arbitrary automatic tapes.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T04:08:12Z
updated: 2026-10-29T04:17:02Z
---

# theory/models_computation/pair_trace/L10712_shifted_morphic_thue_exclusion

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10712_shifted_morphic_thue_exclusion/_proof|_proof]]: Integral dyadic inverse columns, signed nonvanishing and a paid shift prove the restricted exclusion.

[[theory/models_computation/pair_trace/L10712_shifted_morphic_thue_exclusion/evidence/_index|evidence/]]: Dyadic integer Thue rows, paid shifts, native encodings and complete original-source checks.

***

The [proof](_proof.md) constructs integer Hankel kernel rows with
subexponential coefficient height and proves that their endpoint evaluations
are eventually nonzero. The shift is paid through an integral algebraic
backward extension of the same actual source. Its earlier virtual values
need not be positive or satisfy shortcut parity guards.

For shortcut Collatz, pairing adjacent Thue symbols gives equal-ratio words
`uv` and `vu`, even when the two original words have different lengths and
odd counts. This supplies the native corollary without assuming regularity
of any arbitrary divergent tape.

## Standing and verification

Author-recorded, tier 0. No independent review or Lean warrant is asserted.
[Exact finite evidence](evidence/_index.md) checks the inverse recursion,
carry relations, shifted source forms, native parity guards and controls.
The infinite statements follow from the written proof, not the finite tests.

The repetition method in
[[theory/models_computation/pair_trace/L10710_source_priced_growing_repetitions/_index|L10710]]
gives a different sufficient inequality, Q cubed greater than P squared.
The present result needs only Q squared greater than P. Neither result
supplies a useful row for arbitrary switching or proves L529.

## Roadmap

The stated restricted exclusion is closed at author standing. Arbitrary
switching and arbitrary automatic tapes remain open, and L529 is not settled.
