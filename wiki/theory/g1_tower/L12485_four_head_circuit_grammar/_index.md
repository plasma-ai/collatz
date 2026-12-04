---
name: theory/g1_tower/L12485_four_head_circuit_grammar
desc: "Balanced multiplicative relations of degree at most three on four consecutive native heads occur only for originals 1, 2 and 4."
tags: []
sources: []
id: L12485
statement: |
  Let Q_0,Q_1,Q_2,Q_3 be the first four complete head labels
  Q_b=(x_(tau_b)+1)(2/3)^tau_b of one positive ordinary shortcut
  3x+1 source n. There exists a primitive nonzero integer vector a
  with sum a_i=0, sum i*a_i=0, sum max(a_i,0)<=3 and
  product Q_i^a_i=1 if and only if n is in {1,2,4}.
  The possible primitive balanced vectors up to sign are
  (1,-2,1,0), (0,1,-2,1), (1,-1,-1,1), (2,-3,0,1), (1,0,-3,2).
  Every source admitting one of these relations has a bounded orbit.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T13:30:00Z
updated: 2026-10-29T13:45:37Z
---

# theory/g1_tower/L12485_four_head_circuit_grammar

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12485_four_head_circuit_grammar/_proof|_proof]]: Author-recorded proof of the stated claim, with its exact scope.

***

**Standing.** Author-recorded, tier 0. The proof and exact finite checks
have no independent verification or Lean acceptance. The infinite
conclusion rests on the written argument, not on a finite sample.

This is a classification of one four-head grammar. The [[research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/wider_circuits|five-head classification admits sources 97 and 146 as well]], so the source list is not a theorem for arbitrary widths.

**How to verify.** Read the [proof](_proof.md), then run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/evidence/main.py
```

[[research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/evidence/_index|The evidence page states the exact coverage and limitations]].

## Roadmap

The stated claim is closed at author standing. [[research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/_index|The whole H1 sketch still lacks its cofinal source-dependent mass bound]].
