---
name: g1_tower/L428_shared_break_ledger/leads/uniform_flat_run_law/evidence
desc: |
  The exact counterexample replayed by two independent checkers (the
  orbit followed to 1, global suffix maxima recomputed, the parity
  cylinder verified, the gap mutation firing) and the general
  construction note for arbitrarily long flat record runs on
  convergent orbits.
tags: []
sources: []
created: 2026-07-29T15:30:00Z
updated: 2026-07-29T15:46:34Z
---

# g1_tower/L428_shared_break_ledger/leads/uniform_flat_run_law/evidence

[[g1_tower/L428_shared_break_ledger/leads/uniform_flat_run_law/_index|..]]

[[g1_tower/L428_shared_break_ledger/leads/uniform_flat_run_law/evidence/construction_note|construction_note]]: The general flat-run construction: scheduling g_i = -d_i (mod 3)
with d_{i+1} = (5d_i + 2g_i)/3 yields arbitrarily long constant-U
anchor runs; the parity-cylinder affine law plus 2 generating
(Z/3^q Z)^x completes every finite word by a power-of-two tail to
a positive orbit reaching 1, the scheduled anchors global pd by
score comparison.

[[g1_tower/L428_shared_break_ledger/leads/uniform_flat_run_law/evidence/independent_check.py|independent_check.py]]:
An independent replay sharing no code with the constructor (no CRT
machinery): recomputes the orbit, the pd anchors, and the decrements from
the map alone and must reproduce the same four global pd anchors and three
zero decrements.

[[g1_tower/L428_shared_break_ledger/leads/uniform_flat_run_law/evidence/probe.py|probe.py]]:
Constructs the counterexample seed by CRT scheduling, replays its full orbit
to 1, appends the strictly descending cycle tail, recomputes global suffix
maxima, verifies the parity cylinder, and confirms the three zero record
decrements; its gap mutation must fire.

***

Both checkers are fail-loud and exit nonzero on any mismatch; the seed and
its anchor quadruple are stated in the parent entry, so the kill is
re-verifiable from this directory alone.
