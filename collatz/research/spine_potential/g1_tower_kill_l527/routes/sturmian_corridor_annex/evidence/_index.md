---
name: research/spine_potential/g1_tower_kill_l527/routes/sturmian_corridor_annex/evidence
desc: |
  Machine face of the B3 candidate witness: two independent
  deterministic exact-integer checks of the corridor's H1-and-DIV*
  cell (alpha = sqrt(3), c = 1, b = 3, e = 1) -- the 401-block pd
  inventory with the eventual identities and DIV* sign certificates,
  and the word-free 1,000-anchor recomputation of L577(E)'s clearance
  closed form Q = 3d_{i+1} - 2g_i with mutation control. Exit 0 =
  green on each.
tags: []
sources: []
created: 2026-08-01T01:29:08Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g1_tower_kill_l527/routes/sturmian_corridor_annex/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/sturmian_corridor_annex/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/sturmian_corridor_annex/evidence/audit_output.json|audit_output.json]]: ...

[[research/spine_potential/g1_tower_kill_l527/routes/sturmian_corridor_annex/evidence/b3_clearance_audit.py|b3_clearance_audit.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/routes/sturmian_corridor_annex/evidence/b3_witness_probe.py|b3_witness_probe.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/routes/sturmian_corridor_annex/evidence/output.json|output.json]]: ...

***

Two independent implementations, stdlib-only, exact integer
arithmetic throughout (every log2(3) decision is an integer power
comparison); committed outputs carry no weight — re-run to verify.

- [b3_witness_probe.py](b3_witness_probe.py) — builds 401 blocks in
  five (alpha, c) cells (four corrected-live including the witness
  cell, plus the (3/2, 1) scope control certified outside DIV\*),
  computes every depth and suffix maximum, and checks the eventual
  identities: run-start score decrease, the pd characterization
  5 ell <= Delta_i, the depth floor ceil((3d_{i+1} - 2g_i)/5), and the
  DIV\* sign certificates. Also verifies the drifted-class closed-form
  word (ascent law, bounds tau - 3 <= delta <= tau, summable majorant)
  at 8,192 placements with exact rational partial sums, recording each
  checkpoint's partial sums as exact intervals together with the digest
  of the computed fraction (pure_fraction_sha256, drift_fraction_sha256).
  Writes output.json beside itself. Exit 0 = green.
- [b3_clearance_audit.py](b3_clearance_audit.py) — independent second
  implementation avoiding materialized words: recomputes L577(E)'s
  future-anchor clearance from the suffix maximum over 1,000 anchors
  in 36 rational cells and three irrational controls, and checks the
  closed form Q_{s_i} = 3 d_{i+1} - 2 g_i at every index 50–499, with
  a coefficient mutation control that must fire. Writes
  audit_output.json beside itself. Exit 0 = green.
