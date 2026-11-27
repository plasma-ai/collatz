---
name: theory/models_computation/relational_induction/L8239_short_refill_odd_budget_obstruction
title: "An all-even-work obstruction after one short refill"
desc: "An all-even-work obstruction after one short refill."
id: L8239
statement: >-
  Let T be the shortcut 3x+1 map, V=OOOOEOOOEEE, r>=15, K=7r+1, and w be a positive odd integer satisfying 2^(11r+3)w=47 mod 9. Put n=(2^(11r+3)w-47)/3 and z=3^K w-17. Suppose EO V is a native continuation from z, ending at y=(3^(K+8)w-97711)/8192. Every positive integer h whose native T-word reaches y with at most K+8 odd letters satisfies h>n, with no bound on its even letters. This is the odd budget of the coefficient in w, not a prohibition on further ternary crossings or later meeting points.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:58:31Z
updated: 2026-10-27T22:06:56Z
---

# An all-even-work obstruction after one short refill

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8239_short_refill_odd_budget_obstruction/_proof|_proof]]: Author proof of L8239, including its exact arithmetic scope.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
verification or formalization is claimed.



**Scope.** Let T be the shortcut 3x+1 map, V=OOOOEOOOEEE, r>=15, K=7r+1, and w be a positive odd integer satisfying 2^(11r+3)w=47 mod 9. Put n=(2^(11r+3)w-47)/3 and z=3^K w-17. Suppose EO V is a native continuation from z, ending at y=(3^(K+8)w-97711)/8192. Every positive integer h whose native T-word reaches y with at most K+8 odd letters satisfies h>n, with no bound on its even letters. This is the odd budget of the coefficient in w, not a prohibition on further ternary crossings or later meeting points.

**Consumer.** [[research/models_computation/relational_induction/refill_calculus/_index|The refill calculus]] uses this result
at its displayed scope. Complete positive coverage and a decreasing trace
for relational induction remain open.

## Evidence

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/relational_induction/refill_calculus/evidence/main.py
```

[[research/models_computation/relational_induction/refill_calculus/evidence/_index|The exact evidence specification]] distinguishes
finite certificates, algorithm oracles and calibrations of universal prose
proofs. Its default run includes every declared computational obligation.

## Roadmap

The displayed proposition is complete at author standing. The linked
research identifies the additional coverage and trace obligations; none is
asserted here.
