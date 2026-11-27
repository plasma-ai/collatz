---
name: theory/models_computation/relational_induction/L8237_three_uniform_refill_mergers
title: "Three uniform smaller-head clauses after native refills"
desc: "Three uniform smaller-head clauses after native refills."
id: L8237
statement: >-
  Let T be the shortcut 3x+1 map, V=OOOOEOOOEEE, r>=5, K=7r+1, and w a positive odd integer with 2^(11r+3)w=47 mod 9. Put n=(2^(11r+3)w-47)/3 and z=3^K w-17. If the actual trajectory from z has a prefix P of one of the forms EO V^s with s>=20, EO V^19 EO V^s with s>=1, or EO V^12 EO V^s with s>=5, then h=2^(7r+19)w-1 is a positive integer smaller than n and its actual trajectory meets T_P(z). The conclusion uses no further ternary restriction on w.
status: proved
tier: 0
depends_on: [L8238]
created: 2026-10-27T21:58:31Z
updated: 2026-10-27T22:06:56Z
---

# Three uniform smaller-head clauses after native refills

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8237_three_uniform_refill_mergers/_proof|_proof]]: Author proof of L8237, including its exact arithmetic scope.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
verification or formalization is claimed.

**Dependency role.**
[[theory/models_computation/relational_induction/L8238_exact_anchor_decoders/_index|L8238 reconstructs the two short-refill word witnesses]].

**Scope.** Let T be the shortcut 3x+1 map, V=OOOOEOOOEEE, r>=5, K=7r+1, and w a positive odd integer with 2^(11r+3)w=47 mod 9. Put n=(2^(11r+3)w-47)/3 and z=3^K w-17. If the actual trajectory from z has a prefix P of one of the forms EO V^s with s>=20, EO V^19 EO V^s with s>=1, or EO V^12 EO V^s with s>=5, then h=2^(7r+19)w-1 is a positive integer smaller than n and its actual trajectory meets T_P(z). The conclusion uses no further ternary restriction on w.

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
