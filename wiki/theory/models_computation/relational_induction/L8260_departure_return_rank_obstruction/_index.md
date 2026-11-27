---
name: theory/models_computation/relational_induction/L8260_departure_return_rank_obstruction
desc: "Two departure returns defeat a fixed two-valuation rank."
id: L8260
statement: "Let M(Y)=217Y-748 and let f0(Y)=2187Y/2048 on positive integers Y=0 mod2048 and f9(Y)=(729Y-748)/512 on positive integers Y=204 mod512. Both maps are native paired returns for (3Y-17,4Y-17). No fixed real a,b makes Y*2^(a*v2(Y)+b*v2(M(Y))) strictly decrease on both complete guards."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:55:00Z
updated: 2026-10-28T04:57:44Z
---

# theory/models_computation/relational_induction/L8260_departure_return_rank_obstruction

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8260_departure_return_rank_obstruction/_proof|_proof]]: Two exact native expanding returns recharge each other and contradict every fixed rank in the stated family.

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
