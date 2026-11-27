---
name: theory/g0_cycles/L11663_balanced_minimum_maximum
desc: "At coprime positive word counts the balanced necklace uniquely minimizes the rational cycle maximum."
tags: []
sources: []
id: L11663
statement: |
  Let K,A be positive coprime integers with A>=K and D=2^A-3^K>0. Among all positive K-letter exponent words of sum A, the lower mechanical word B_j=floor((j+1)A/K)-floor(jA/K) uniquely minimizes max_j C(rotation_j W)/D, up to cyclic rotation.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T17:34:28Z
---

# theory/g0_cycles/L11663_balanced_minimum_maximum

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11663_balanced_minimum_maximum/_proof|_proof]]: Exact argument and limitations of L11663.

***

**Statement.** Let K,A be positive coprime integers with A>=K and D=2^A-3^K>0. Among all positive K-letter exponent words of sum A, the lower mechanical word B_j=floor((j+1)A/K)-floor(jA/K) uniquely minimizes max_j C(rotation_j W)/D, up to cyclic rotation.

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is claimed.

The [[theory/g0_cycles/L11663_balanced_minimum_maximum/_proof|argument]] gives the exact hypotheses and scope.

**Evidence.** Run `uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/signed_carry_transducer/evidence/main.py`. The [[research/g0_cycles/nonaffine_words/signed_carry_transducer/evidence/_index|replay contract]] distinguishes finite witness checks from the written general argument.

## Roadmap

The stated result is proved at tier 0. The [[research/g0_cycles/nonaffine_words/signed_carry_transducer/_index|ordinary-source sketch]] retains its separate coverage gap.
