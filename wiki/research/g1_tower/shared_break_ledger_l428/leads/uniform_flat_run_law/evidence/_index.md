---
name: research/g1_tower/shared_break_ledger_l428/leads/uniform_flat_run_law/evidence
desc: |
  The exact counterexample replayed by two independent checkers (the
  orbit followed to 1, global suffix maxima recomputed, the parity
  cylinder verified, the gap mutation firing) and the general
  construction note for arbitrarily long flat record runs on
  convergent orbits.
tags: []
sources: []
created: 2026-07-29T15:30:00Z
updated: 2026-12-09T06:58:27Z
---

# research/g1_tower/shared_break_ledger_l428/leads/uniform_flat_run_law/evidence

[[research/g1_tower/shared_break_ledger_l428/leads/uniform_flat_run_law/_index|..]]

[[research/g1_tower/shared_break_ledger_l428/leads/uniform_flat_run_law/evidence/construction_note|construction_note]]: The general flat-run construction: scheduling g_i = -d_i (mod 3)
with d_{i+1} = (5d_i + 2g_i)/3 yields arbitrarily long constant-U
anchor runs; the parity-cylinder affine law plus 2 generating
(Z/3^q Z)^x completes every finite word by a power-of-two tail to
a positive orbit reaching 1, the scheduled anchors global pd by
score comparison.

[[research/g1_tower/shared_break_ledger_l428/leads/uniform_flat_run_law/evidence/independent_check.py|independent_check.py]]: ...

[[research/g1_tower/shared_break_ledger_l428/leads/uniform_flat_run_law/evidence/probe.py|probe.py]]: ...

***

Both checkers are fail-loud and exit nonzero on any mismatch; the seed and
its anchor quadruple are stated in the parent entry, so the kill is
re-verifiable from this directory alone.

The Python scripts in this folder are archived research probes with no
`main.py` or `# evidence: entry` declaration and are not run by
`collatz evidence`.
