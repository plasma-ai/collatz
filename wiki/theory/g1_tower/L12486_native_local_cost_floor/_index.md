---
name: theory/g1_tower/L12486_native_local_cost_floor
desc: "The first two complete native blocks have a uniform positive logarithmic insertion cost even when their depths and source height grow."
tags: []
sources: []
id: L12486
statement: |
  For the first two complete blocks of every positive ordinary
  shortcut 3x+1 source, let R_(h_1),R_(h_2) be their full character
  residuals and L_0,L_1 their lengths. Then
  M(R_(h_2))-M(R_(h_1))>=2/29. If L_0 differs from L_1, then
  m(R_(h_2))>=1/4. For every pair of depths D,E>=0 there are
  arbitrarily large ordinary sources with first head depths D,E.
  Consequently no uniform local upper price tending to zero with both
  depths and source height, or proportional to log(1+1/u_0), pays these
  two-block quantities, where u_0=3^D m_0 is the first even-input label.
  Here M(P)=integral log(1+|P|^2) and m(P)=integral log|P| over
  the actual time and prime circles with normalized Haar measure.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T13:30:00Z
updated: 2026-10-29T13:45:37Z
---

# theory/g1_tower/L12486_native_local_cost_floor

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12486_native_local_cost_floor/_proof|_proof]]: Author-recorded proof of the stated claim, with its exact scope.

***

**Standing.** Author-recorded, tier 0. The proof and exact finite checks
have no independent verification or Lean acceptance. The infinite
conclusion rests on the written argument, not on a finite sample.

The counterfamilies keep every state of each finite ordinary source.
They refute a uniform local vanishing fee, while leaving a source-dependent
bound on one hypothetical infinite H1 original open.

**How to verify.** Read the [proof](_proof.md), then run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/evidence/main.py
```

[[research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/evidence/_index|The evidence page states the exact coverage and limitations]].

## Roadmap

The stated claim is closed at author standing. [[research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/_index|The whole H1 sketch still lacks its cofinal source-dependent mass bound]].
