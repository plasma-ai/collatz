---
name: spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/evidence
desc: |
  Executed witnesses for the door's repaired clause 1 (the
  per-window family, the iterated staircase, the stretch ledger),
  the exit census driver with its independent re-implementation
  (the sharpened question measured; CGN's globality kill), and the
  saturated flat family driver with its orbit-replaying control
  (the wall against clearance-priced exit bars) — exact integers,
  mutation-controlled.
tags: []
sources: []
created: 2026-07-29T20:45:00Z
updated: 2026-07-29T23:41:42Z
---

# spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/evidence

[[spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/_index|..]]

[[spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/evidence/bar_currency_witness.py|bar_currency_witness.py]]:
the per-window witness family (`d = 6, 10, 20, 40, 80`): near-critical
landing `d' = ⌈d·log₂3⌉`, gap 1, `E = 1`, `|Δlog₂m| < 2`, both endpoints
globally pd, `Q = 3d' − 2`; orbits run to 1 in exact integers. Run:
`python3 bar_currency_witness.py`; expect `RESULT GREEN` (printed rows
match the door's table).

[[spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/evidence/exit_price_probe.py|exit_price_probe.py]]:
the exit census driver (the door's exit-census block, the CGN candidate
and its globality kill, the height-column window census) — 100,554
deduplicated seeds, exact integers, eight planted mutations. Run:
`python3 exit_price_probe.py --seed-max 100000 --step-cap 500000
--output <path>.json`; expect `RESULT GREEN` (~2 min).

[[spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/evidence/independent_census_control.py|independent_census_control.py]]:
independent re-implementation of the census (anchors by walking maximal
odd runs; cross-checks run length against `v_2(x+1)` at every anchor;
recomputes every headline number plus the conservation, equal-bank, and
clearance-ceiling controls). Run:
`python3 independent_census_control.py --seed-max 100000 --json
<path>.json`; expect `CONTROL RESULT GREEN`, `failure_count: 0`.

[[spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/evidence/independent_flat_family_control.py|independent_flat_family_control.py]]:
independent control that REPLAYS the actual shortcut-T orbit for every
`d <= 400` (exactly `d` odd steps then `g` halvings landing on
`2^{d'}·m' − 1`), verifies score preservation, and recomputes the
payment as 1 against a saturated prior-carry lcm. Run:
`python3 independent_flat_family_control.py --d-max 400`; expect
`CONTROL RESULT GREEN`, `failure_count: 0`.

[[spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/evidence/iterated_staircase_witness.py|iterated_staircase_witness.py]]:
the iterated near-critical staircase (`d_0 = 3`, 8 levels → a 369-bit
seed reaching 1 in 3,003 shortcut steps): all 8 windows `E = 1`,
`|Δlog₂m| < 2`, all endpoints pd, accumulated cost < 19.09 against
`ΣQ = 1058`. Run: `python3 iterated_staircase_witness.py 3 8`; expect
`RESULT GREEN`.

[[spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/evidence/saturated_flat_family.py|saturated_flat_family.py]]:
the saturated flat family driver (`d = 1..300`: identities, bounded gap,
unbounded strictly-growing reset entry; two mutations). Run:
`python3 saturated_flat_family.py --d-max 300 --output <path>.json`;
expect `RESULT GREEN`.

[[spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/evidence/stretch_ledger_check.py|stretch_ledger_check.py]]:
the exact stretch ledger `ΣQ + 2Σg = 3Σd − 3d_1` on positive all-pd
stretches (4,181 stretches, 0 failures, both mutation controls firing)
and the mean-depth corollary frontier. Run:
`python3 stretch_ledger_check.py`; expect `RESULT GREEN`.

***
