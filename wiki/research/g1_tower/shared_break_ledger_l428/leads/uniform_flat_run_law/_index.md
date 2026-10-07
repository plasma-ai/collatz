---
name: research/g1_tower/shared_break_ledger_l428/leads/uniform_flat_run_law
desc: |
  Closed (refuted): killed constructively; no uniform bound on consecutive
  flat record decrements holds -- an exact seed realizes three zero
  decrements at its first pd anchors, and a schedule construction completed
  by a power-of-two tail realizes arbitrarily long flat anchor runs on
  convergent orbits. The surviving quarry is a state-dependent decrement law
  reading (d, m), never the schedule alone.
tags: []
sources: []
research_state: closed
review_status: unreviewed
created: 2026-07-29T15:30:00Z
updated: 2026-10-07T20:48:06Z
---

# research/g1_tower/shared_break_ledger_l428/leads/uniform_flat_run_law

[[research/g1_tower/shared_break_ledger_l428/leads/_index|..]]

[[research/g1_tower/shared_break_ledger_l428/leads/uniform_flat_run_law/evidence/_index|evidence/]]: The exact counterexample replayed by two independent checkers (the
orbit followed to 1, global suffix maxima recomputed, the parity
cylinder verified, the gap mutation firing) and the general
construction note for arbitrarily long flat record runs on
convergent orbits.

***

**Status: dead.**

**The killed statement.** With record decrements `δ_i = U_i − U_{i+1}` on
consecutive pd anchors (`U_ρ = 3 v2(T^ρ(n)+1) − 2ρ`, suffix maxima global):
"no positive orbit has three consecutive flat record decrements" — and with
it every law asserting a UNIFORM finite bound on flat-run length.

**The killing evidence.** The seed 908577341 reaches 1 in 258 shortcut steps
and has its first four global pd anchors at
`(ρ, d, U) = (0, 1, 3), (3, 3, 3), (9, 7, 3), (18, 13, 3)` — its first three
record decrements are exactly `0, 0, 0` (evidence/probe.py; an independent
replay with no shared code, evidence/independent_check.py, reproduces the
same four anchors and three zero decrements). The kill is not isolated:
choosing `g_i ≡ −d_i (mod 3)` and `d_{i+1} = (5d_i + 2g_i)/3` schedules
arbitrarily long finite anchor runs with constant `U = 3`; the
parity-cylinder affine law and the fact that 2 generates `(Z/3^q Z)^×` let
every such finite word be completed by a power-of-two tail to a positive
orbit reaching 1, and the score comparison makes the scheduled anchors
global pd anchors (evidence/construction_note.md). No universal finite
flat-run bound can hold.

**What survives (the obstruction stated precisely).** The kill is
schedule-level: the construction chooses the schedule freely and buys
integrality with the tail. It does not touch a decrement law that reads the
`(d, m)` state — a bound depending on the state at the anchor is not ruled
out, and the value-side floor `Σδ ≥ (5 − 3L3)·clock − 3·log2 y_0` stands
unconditionally. The surviving target lives on
[[research/spine_potential/g1_tower_kill_l527/routes/record_financing_map/_index|record_financing_map]]
entry 7, under all of that entry's recorded constraints.

**Reopen condition.** None for the uniform form — the kill is constructive:
an exact replayable witness for three flat decrements, and an elementary
construction (tier 0, author-recorded) for every finite run length. Any
successor must be state-dependent.
