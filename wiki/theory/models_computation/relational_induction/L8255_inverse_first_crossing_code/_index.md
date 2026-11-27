---
name: theory/models_computation/relational_induction/L8255_inverse_first_crossing_code
desc: "Exact quadratic weight of an inverse first-crossing code."
id: L8255
statement: "For rho>1, let C_rho be the finite words in inverse letters E,O with multipliers 2,2/3 whose product M first falls strictly below 1/rho at the final letter. If k(w) counts O letters, then 4/(9 rho^2) <= sum over C_rho of 3^(-k(w)) <= 1/rho^2. This is a statement about formal words; it asserts no coverage of positive integer trajectories."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:55:00Z
updated: 2026-10-28T04:57:44Z
---

# theory/models_computation/relational_induction/L8255_inverse_first_crossing_code

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8255_inverse_first_crossing_code/_proof|_proof]]: Product weights and a crossing-time tail bound prove the exact quadratic word-code estimate.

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
