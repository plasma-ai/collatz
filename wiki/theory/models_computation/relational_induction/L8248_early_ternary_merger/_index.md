---
name: theory/models_computation/relational_induction/L8248_early_ternary_merger
title: "A deeper ternary clause supplies an early smaller head"
desc: "An exact length-16 versus length-46 native merger closes a whole original-source CRT class at ternary depth nineteen."
id: L8248
statement: >-
  Every positive integer n with n=43675 mod65536 and n=950376159 mod3^19 has a positive integer h=(2^30 n+36529461)/3^19<n. The native source word P=OOEOOOOEOOOEEEOO and head word Q=OOOOEOEOOEOOOOOOOEOOOOOEOEOOEOEOOEEOOOEOEOEEEE reach the same value under shortcut 3x+1. The source class has v3(n)=7 and least positive member 11293482789531. This is a complete clause on the displayed progression, without a universal coverage conclusion.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:11:29Z
updated: 2026-10-28T01:11:29Z
---

# A deeper ternary clause supplies an early smaller head

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8248_early_ternary_merger/_proof|_proof]]: A full-carry native merger gives a smaller original head at ternary depth nineteen inside a finite zero direction.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
verification, formalization, or solution of the Collatz conjecture is claimed.

**Scope.** Every positive integer n with n=43675 mod65536 and n=950376159 mod3^19 has a positive integer h=(2^30 n+36529461)/3^19<n. The native source word P=OOEOOOOEOOOEEEOO and head word Q=OOOOEOEOOEOOOOOOOEOOOOOEOEOOEOEOOEEOOOEOEOEEEE reach the same value under shortcut 3x+1. The source class has v3(n)=7 and least positive member 11293482789531. This is a complete clause on the displayed progression, without a universal coverage conclusion.

**Conventions.** Words act from left to right, with E allowed only at even
integers and O only at odd integers. Both full native guards are part
of the assertion, including the ternary division defining h.

The shared exact input is
`wiki/research/models_computation/relational_induction/paired_refill/evidence/assets/words.json`.

**Consumer.** [[research/models_computation/relational_induction/paired_refill/_index|The paired-refill calculus]]
uses this result at its displayed scope and retains the open complete
guard-coverage and decreasing-trace obligations.

## Evidence

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/relational_induction/paired_refill/evidence/main.py
```

[[research/models_computation/relational_induction/paired_refill/evidence/_index|The exact evidence specification]]
distinguishes finite word certificates and calibrations from the mathematical
arguments that establish the unbounded quantifiers.

## Roadmap

The displayed proposition is complete at author standing. The linked
research explains the remaining coverage and trace problem; this card
asserts no solution of that problem.
