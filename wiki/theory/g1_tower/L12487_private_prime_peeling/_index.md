---
name: theory/g1_tower/L12487_private_prime_peeling
desc: "Bounded complete residual mass is equivalent to bounded private-prime peeling count and bounded remaining core mass."
tags: []
sources: []
id: L12487
statement: |
  For complete cuts of one positive integer shortcut 3x+1 source,
  delete a head block whenever it owns a prime p>=5 private among the
  remaining blocks. Let P_J be the number deleted and C_J the remaining
  residual. The final core is independent of deletion order. On any
  cofinal family of cuts, bounded M(R_(h_J)) is equivalent to bounded
  P_J and bounded M(C_J). Quantitatively, for C>0, M(R_(h_J))<=C
  implies P_J<=C/c(C) and M(C_J)<=C, where
  c(C)=1/[2 exp(4C)(exp(4C)+4)], while
  M(R_(h_J))<=M(C_J)+P_J log(5). If U_J blocks own a cut-private prime,
  then M(R_(h_J))>=log(1+U_J/2)/48.
  Here M(P)=integral log(1+|P|^2) over the actual time and prime
  circles with normalized Haar measure, and M(0)=0.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T13:30:00Z
updated: 2026-10-29T13:45:37Z
---

# theory/g1_tower/L12487_private_prime_peeling

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12487_private_prime_peeling/_proof|_proof]]: Author-recorded proof of the stated claim, with its exact scope.

***

**Standing.** Author-recorded, tier 0. The proof and exact finite checks
have no independent verification or Lean acceptance. The infinite
conclusion rests on the written argument, not on a finite sample.

The equivalence records the complete cost of deleting private-prime
blocks. It does not infer a bound on the deletion count from H1.

**How to verify.** Read the [proof](_proof.md), then run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/evidence/main.py
```

[[research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/evidence/_index|The evidence page states the exact coverage and limitations]].

## Roadmap

The stated claim is closed at author standing. [[research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/_index|The whole H1 sketch still lacks its cofinal source-dependent mass bound]].
