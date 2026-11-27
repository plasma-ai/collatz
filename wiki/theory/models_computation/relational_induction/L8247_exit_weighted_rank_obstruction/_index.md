---
name: theory/models_computation/relational_induction/L8247_exit_weighted_rank_obstruction
title: "Two native pair returns exclude fixed binary and ternary height weights"
desc: "No fixed real weights make t*2^(a*v2(t))*3^(b*v3(t)) decrease on both exact pair returns over their full integer guards."
id: L8247
statement: >-
  For J(t), the co-orbiting assertion for 9t-5 and 27t-10 under shortcut 3x+1, native word pairs (OOE,EOO) and (OOOOEEOE,EOEOOEOO) give respectively the parameter transitions 8u -> 9u for every u>=1 and 256u+180 -> 243u+171 for every u>=0. There are no real constants a,b such that mu(t)=t*2^(a*v2(t))*3^(b*v3(t)) strictly decreases on both transitions for every allowed integer u. The statement is restricted to this rank family and these full guards; it does not assert or refute J for all positive t.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:11:29Z
updated: 2026-10-28T01:11:29Z
---

# Two native pair returns exclude fixed binary and ternary height weights

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8247_exit_weighted_rank_obstruction/_proof|_proof]]: Two native affine pair returns exclude every fixed rank t*2^(a*v2(t))*3^(b*v3(t)) on their full positive guards.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
verification, formalization, or solution of the Collatz conjecture is claimed.

**Scope.** For J(t), the co-orbiting assertion for 9t-5 and 27t-10 under shortcut 3x+1, native word pairs (OOE,EOO) and (OOOOEEOE,EOEOOEOO) give respectively the parameter transitions 8u -> 9u for every u>=1 and 256u+180 -> 243u+171 for every u>=0. There are no real constants a,b such that mu(t)=t*2^(a*v2(t))*3^(b*v3(t)) strictly decreases on both transitions for every allowed integer u. The statement is restricted to this rank family and these full guards; it does not assert or refute J for all positive t.

**Conventions.** v2 and v3 are the usual valuations of an ordinary positive
integer. A transition means that the displayed source pair reaches the
pair at the new parameter, so a proof of J at the new parameter would
suffice for the old one. The helper J is not assumed universally.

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
