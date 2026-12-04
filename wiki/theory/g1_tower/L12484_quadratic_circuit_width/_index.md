---
name: theory/g1_tower/L12484_quadratic_circuit_width
desc: "A complete quadratic head relation of fixed width has an explicit bound on its first even-input label."
tags: []
sources: []
id: L12484
statement: |
  For the positive integer shortcut 3x+1 orbit of one source n,
  let tau_b be its consecutive head times, d_b=v2(x_(tau_b)+1),
  m_b=(x_(tau_b)+1)/2^d_b, Q_b=(x_(tau_b)+1)(2/3)^tau_b,
  and u_b=3^d_b m_b. If a nontrivial equality of two products of two
  Q labels has head-index span at most K>=2, its earliest label u is
  at most H_K=2*4^K*3^((K+3)(3^(K-1)-1)). Here nontrivial excludes
  identical index multisets and retains powers of 2 and 3 in the Qs.
  Consequently every divergent ordinary orbit eventually has no such
  relation of any fixed head width.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T13:30:00Z
updated: 2026-10-29T13:45:37Z
---

# theory/g1_tower/L12484_quadratic_circuit_width

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12484_quadratic_circuit_width/_proof|_proof]]: Author-recorded proof of the stated claim, with its exact scope.

***

**Standing.** Author-recorded, tier 0. The proof and exact finite checks
have no independent verification or Lean acceptance. The infinite
conclusion rests on the written argument, not on a finite sample.

This excludes repeated use of complete quadratic circuits of a fixed
width on an escaping source. Higher-degree circuits, growing widths
and relations only after branch-variable projection remain outside it.

**How to verify.** Read the [proof](_proof.md), then run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/evidence/main.py
```

[[research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/evidence/_index|The evidence page states the exact coverage and limitations]].

## Roadmap

The stated claim is closed at author standing. [[research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/_index|The whole H1 sketch still lacks its cofinal source-dependent mass bound]].
