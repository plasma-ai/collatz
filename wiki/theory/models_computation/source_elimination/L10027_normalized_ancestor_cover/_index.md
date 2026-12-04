---
name: theory/models_computation/source_elimination/L10027_normalized_ancestor_cover
desc: "Compulsory complete O normalization misses genuine affordable native ancestors."
tags: []
sources: []
id: "L10027"
statement: "For every canonical original n=R-1 and every odd native iterate y=T^t(n), let q_y=(y+1)*(2/3)^v3(y+1)-1 be the canonical head of y. If some positive canonical head Q-1 with Q<R reaches y, then some positive canonical head Qprime-1 with Qprime<R reaches q_y. Thus searching inverse ancestors only after completing the O normalization of y would detect every affordable native meeting."
status: "refuted"
tier: 0
depends_on: []
created: "2026-10-29T05:20:00Z"
updated: 2026-10-29T05:40:41Z
---

# theory/models_computation/source_elimination/L10027_normalized_ancestor_cover

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10027_normalized_ancestor_cover/_refutation|_refutation]]: Compulsory complete O normalization misses genuine affordable native ancestors.

***

For every canonical original n=R-1 and every odd native iterate y=T^t(n), let q_y=(y+1)*(2/3)^v3(y+1)-1 be the canonical head of y. If some positive canonical head Q-1 with Q<R reaches y, then some positive canonical head Qprime-1 with Qprime<R reaches q_y. Thus searching inverse ancestors only after completing the O normalization of y would detect every affordable native meeting.

The [refutation](_refutation.md) is author-recorded,
tier 0. There is no independent adversarial verification. The counterexample refutes only this search shortcut, not original-priced continuation.



## How to verify

Read the argument and run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/full_carry/evidence/main.py
```

The [[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/full_carry/evidence/_index|shared exact evidence]] states the finite domains,
required inputs and the distinction between computation and uniform proof.

## Roadmap

The stated claim is refuted at author-recorded standing.
[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/full_carry/_index|Pointwise original-priced selection]] remains open.
