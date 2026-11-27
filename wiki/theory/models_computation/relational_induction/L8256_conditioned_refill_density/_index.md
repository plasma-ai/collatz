---
name: theory/models_computation/relational_induction/L8256_conditioned_refill_density
desc: "Constant conditional merger density at unbounded altitude."
id: L8256
statement: "For each r>=37 and t>=1, in the original source family of L8242 with modulus-9 price guard and native B^(7t) suffix, the displayed L8242 merger subfamily has relative natural density 1/(3*2^86). Its common point x satisfies x/n>(3^54/2^89)*(2187/2048)^r*(3^36/2^57)^(7t). Thus no positive power of altitude uniformly bounds this conditional covered fraction over these source families."
status: proved
tier: 0
depends_on: [L8242]
created: 2026-10-28T04:55:00Z
updated: 2026-10-28T04:57:44Z
---

# theory/models_computation/relational_induction/L8256_conditioned_refill_density

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8256_conditioned_refill_density/_proof|_proof]]: Full native congruences give conditional density; exact integer valuations exhibit arbitrarily long guard avoidance.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
review, Lean warrant, or solution of the Collatz conjecture is claimed.

**Dependency roles.** [[theory/models_computation/relational_induction/L8242_paired_refill_run_merger/_index|L8242 supplies the original-priced companion and its full native carry certificate]].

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
