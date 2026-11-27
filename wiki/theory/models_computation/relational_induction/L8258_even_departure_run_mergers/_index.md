---
name: theory/models_computation/relational_induction/L8258_even_departure_run_mergers
desc: "Unbounded even-departure mergers with the original smaller head."
id: L8258
statement: "For the native pair (3Y-17,4Y-17), the two prefix pairs and complete guards specified in the proof reduce to x and y with y+1=(9/2)(x+1) or 3(x+1). Put epsilon=1 or 0 respectively, s=v2(x+1), w=(x+1)/2^s. Whenever w=3^(s+1) mod4, native tails O^s EO and O^(s-epsilon) EE merge. The disjoint terminal families have combined natural density 1/4096 in Y. For every r>=37,t>=1, they compose with the original smaller head of L8242 through B^(7t); the source never first descends below its original n on these paths."
status: proved
tier: 0
depends_on: [L8242]
created: 2026-10-28T04:55:00Z
updated: 2026-10-28T04:57:44Z
---

# theory/models_computation/relational_induction/L8258_even_departure_run_mergers

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8258_even_departure_run_mergers/_proof|_proof]]: Two complete prefix guards and arbitrary odd-run tails close even refill departures while retaining the original smaller head.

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
