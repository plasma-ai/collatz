---
name: g1_tower/L597_saturated_flat_family/evidence
desc: |
  Aggregating entry point over the family's two drivers on the
  break_ledger_rate door — the attack driver (d to 300, two
  mutations fire) and the independent control (d to 400, actual
  orbits replayed, score preservation, payment 1 against a
  saturated prior-carry lcm) — exit 0 iff both runs end GREEN.
tags: []
sources: []
created: 2026-07-30T02:32:00Z
updated: 2026-07-30T02:32:00Z
---

# g1_tower/L597_saturated_flat_family/evidence

[[g1_tower/L597_saturated_flat_family/_index|..]]

[[g1_tower/L597_saturated_flat_family/evidence/main.py|main.py]]:
Aggregating entry point: runs `saturated_flat_family.py --d-max 300`
(expect `RESULT GREEN`; two planted mutations must fire) and
`independent_flat_family_control.py --d-max 400` (expect
`CONTROL RESULT GREEN`, `failure_count: 0`) from the break_ledger_rate
door's evidence home, writing their JSON payloads under `output/` here —
exit 0 iff both runs exit 0 and end GREEN.

***

The two drivers live with the door's evidence
(math/spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/evidence/)
— the executed-witness home of the wall block this claim was minted from —
and stay decoupled: the attack driver checks every displayed property in
exact integers with mutation controls, and the independent control,
written from the construction as stated rather than from the driver,
replays the actual shortcut-T orbit per `d`, verifies score preservation,
and recomputes the payment as 1 against a saturated prior-carry lcm.
`main.py` only composes them.
