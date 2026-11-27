---
name: theory/g1_tower/L3196_slow_h1_no_integer_realizer
desc: Distinct deep integer entries exclude the slow balanced formal H1 word while preserving its positive-real construction.
tags: []
sources: []
id: L3196
statement: |
  Let alpha=log_2(3/2), d_i=4+floor(log_2(i+1)/4),
  D_i=sum_{j<i}d_j, L_i=floor(log_2(i+1)/2),
  G_i=floor(alpha D_i)-L_i and g_i=G_{i+1}-G_i.
  No positive integer shortcut-3x+1 orbit has the infinite parity word
  product_{i>=0} 1^{d_i}0^{g_i}.
  More generally, on any divergent positive integer H1 orbit the full
  prefix multiplier at the i-th pd anchor is not eventually O(i^alpha_0)
  for any fixed alpha_0<1.
status: proved
tier: 0
depends_on: [L3185, L3195]
created: 2026-10-26T20:10:00Z
updated: 2026-10-26T20:28:47Z
---

# theory/g1_tower/L3196_slow_h1_no_integer_realizer

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3196_slow_h1_no_integer_realizer/_proof|_proof]]: Distinct deep integer entries exclude the slow balanced formal H1 word while preserving its positive-real construction.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
is complete at the stated scope; the finite checks are author evidence,
not an independent verification of the infinite argument.

**Dependency roles.** [[theory/g1_tower/L3185_slow_formal_h1/_index|L3185 supplies the explicit word, its pd structure and real upper bounds]].
[[theory/g1_tower/L3195_h1_subpolynomial_carry/_index|L3195 supplies the general restriction on a hypothetical integer H1 multiplier]].

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/integer_ceiling/_index|integer-carry sketch]] states how this result
changes the remaining primitive-height problem and what it does not prove.

## How to verify

Read the proof and the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/integer_ceiling/evidence/_index|exact finite coverage and controls]].
From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/integer_ceiling/evidence/main.py
```

## Roadmap

The stated result is complete; no independent review is recorded.
