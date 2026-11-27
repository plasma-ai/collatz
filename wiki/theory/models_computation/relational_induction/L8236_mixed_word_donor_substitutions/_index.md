---
name: theory/models_computation/relational_induction/L8236_mixed_word_donor_substitutions
title: "Two guarded unequal-clock substitutions with strictly smaller donors"
desc: "Explicit affine families give native smaller co-orbit donors at clocks 1/10 and 14/25; the latter crosses the ternary reserve of a negative-cycle shadow."
tags: []
sources: []
id: L8236
statement: >-
  For the shortcut 3x+1 map the following two guarded families have 0<h<n and the stated native mergers. (i) For every integer a>=0, n=1458a+273 and h=1024a+191 satisfy T(n)=T^10(h), with h-word OOOOOOEOEE. (ii) For every positive integer M=0 mod 2048 and M=1915 mod 6561, n=(8M-47)/3 and h=(16384M-99073)/6561 are integers; n-word OOE OOOOEOOOEEE and h-word OOOOOEOOOEEOOEEOOOEOOOEEE meet at 3^8(M/2048)-17, at clocks 14 and 25. Neither family is asserted to give complete arithmetic coverage.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:33:05Z
updated: 2026-10-27T17:33:05Z
---

# Two guarded unequal-clock substitutions with strictly smaller donors

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8236_mixed_word_donor_substitutions/_proof|_proof]]: Proof of L8236, with exact native guards and its stated scope.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
verification or formalization is claimed.

**Scope.** Both guards retain the full affine constant and ordinary positive integrality. These are sound strict-size induction clauses, not a complete selector.

**Consumer.** [[research/models_computation/relational_induction/_index|The relational induction sketch]]
uses this result at its stated scope and leaves complete positive coverage open.

## Evidence

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/relational_induction/evidence/main.py
```

[[research/models_computation/relational_induction/evidence/_index|The shared exact evidence]]
states its finite domains and distinguishes calibration from the universal
arguments. L8235 additionally uses its exhaustive finite source check as part
of the proof.

## Roadmap

The stated result is complete at author standing. Its broader consumer still
needs a source-priced trace condition across arbitrary later meetings.
