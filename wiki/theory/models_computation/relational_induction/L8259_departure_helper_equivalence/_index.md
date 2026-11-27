---
name: theory/models_computation/relational_induction/L8259_departure_helper_equivalence
desc: "The universal departure helper is equivalent to convergence."
id: L8259
statement: "Under shortcut 3x+1, convergence of every positive integer is equivalent to co-orbiting of 3Y-17 and 4Y-17 for every integer Y>=6."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:55:00Z
updated: 2026-10-28T04:57:44Z
---

# theory/models_computation/relational_induction/L8259_departure_helper_equivalence

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8259_departure_helper_equivalence/_proof|_proof]]: Strong induction gives both directions and identifies the exact scope of local helper descent.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
review, Lean warrant, or solution of the Collatz conjecture is claimed.

**Use and limitation.** [[research/models_computation/relational_induction/guard_completion/_index|The guarded completion sketch]]
uses this proposition at its stated scope and keeps universal arithmetic
coverage and a global decreasing trace open.

## Evidence

```sh
uv run --no-sync python wiki/research/models_computation/relational_induction/guard_completion/evidence/main.py
```

[[research/models_computation/relational_induction/guard_completion/evidence/_index|The evidence specification]] separates exact
finite checks from the mathematical arguments carrying infinite quantifiers.

## Roadmap

This proposition is complete at author standing. The linked research retains
the remaining coverage and original-price trace obligations.
