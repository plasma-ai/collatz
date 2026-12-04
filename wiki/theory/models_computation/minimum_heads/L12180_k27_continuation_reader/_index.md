---
name: theory/models_computation/minimum_heads/L12180_k27_continuation_reader
desc: "A conditional macro reader retains original price through unbounded A runs."
tags: []
sources: []
id: L12180
statement: |
  For shortcut Collatz let A=110, B=101. The macro alphabet is
  {A^a B:a>=1} union{ABB}. Permit ABB->AB, AB->any macro,
  and A^a B (a>=2)->A^b B (b>=2) or ABB. If a positive ordinary
  source x>=1019 follows an infinite permitted macro word whose first
  macro is A^a B with a>=2, its assigned donor (27x+h)/1024 is
  positive integral and divergent, with L(donor)=(27/1024)L(x).
  The offsets h before AB,AAB,A^a B (a>=3),ABB are respectively
  -7369,-6649,-7033,-8009. Every macro has a native head of the
  same length and odd count into the next assigned state. At block
  anchor j of a positive Z9 source n the original price is
  (27/1024)(9/8)^j, strictly below one exactly for 0<=j<=30.
  This excludes a global minimum with such a paid entrance but does
  not classify other Z9 continuations.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T21:14:16Z
updated: 2026-10-29T21:14:16Z
---

# theory/models_computation/minimum_heads/L12180_k27_continuation_reader

[[theory/models_computation/minimum_heads/_index|..]]

[[theory/models_computation/minimum_heads/L12180_k27_continuation_reader/_proof|_proof]]: Complete K27 table, native lookahead and all-run reduction.

***

A conditional macro reader retains original price through unbounded A runs.

[[theory/models_computation/minimum_heads/L12180_k27_continuation_reader/_proof|The complete author argument]] gives the hypotheses,
native guards, original prices and limitations.

## Standing and verification

Author-recorded, tier 0. No independent review or formal verification is
claimed. [[research/minimum_source_descent/conditioned_heads/evidence/_index|The exact evidence]] checks the retained
finite inputs and ordinary histories; the all-order deductions remain in
the proof. From the repository root:

```sh
uv run --no-sync python -O wiki/research/minimum_source_descent/conditioned_heads/evidence/main.py
```

## Roadmap

The stated result is closed at author standing.
[[research/minimum_source_descent/conditioned_heads/_index|The conditioned-head sketch]] retains the coverage and
ordinary-source obligations that this result does not discharge.
