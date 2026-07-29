---
name: spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/evidence
desc: |
  Executed witnesses for the door's repaired clause 1: the
  near-critical per-window witness family (cost < 3 at unbounded
  clearance, both endpoints globally pd), the iterated staircase
  (accumulated cost < 3L at demand exponential in L, realized by an
  exact convergent seed), and the stretch ledger (clearance and even
  steps split one budget; the mean-depth corollary) — exact integers,
  mutation-controlled.
tags: []
sources: []
created: 2026-07-29T20:45:00Z
updated: 2026-07-29T20:51:48Z
---

# spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/evidence

[[spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/_index|..]]

[[spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/evidence/bar_currency_witness.py|bar_currency_witness.py]]:
the per-window witness family (`d = 6, 10, 20, 40, 80`): near-critical
landing `d' = ⌈d·log₂3⌉`, gap 1, `E = 1`, `|Δlog₂m| < 2`, both endpoints
globally pd, `Q = 3d' − 2`; orbits run to 1 in exact integers. Run:
`python3 bar_currency_witness.py`; expect `RESULT GREEN` (printed rows
match the door's table).

[[spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/evidence/iterated_staircase_witness.py|iterated_staircase_witness.py]]:
the iterated near-critical staircase (`d_0 = 3`, 8 levels → a 369-bit
seed reaching 1 in 3,003 shortcut steps): all 8 windows `E = 1`,
`|Δlog₂m| < 2`, all endpoints pd, accumulated cost < 19.09 against
`ΣQ = 1058`. Run: `python3 iterated_staircase_witness.py 3 8`; expect
`RESULT GREEN`.

[[spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/evidence/stretch_ledger_check.py|stretch_ledger_check.py]]:
the exact stretch ledger `ΣQ + 2Σg = 3Σd − 3d_1` on positive all-pd
stretches (4,181 stretches, 0 failures, both mutation controls firing)
and the mean-depth corollary frontier. Run:
`python3 stretch_ledger_check.py`; expect `RESULT GREEN`.

***
