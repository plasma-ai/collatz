---
name: spine_potential/L527_g1_tower_kill/routes/backward_toll_window/evidence
desc: |
  Exact-integer leg for the backward-toll lead: the seed-free backward
  congruence verified on 58,008 raw-orbit windows (zero failures,
  56,523 exact-face hits), pinch-margin tables on the rebuilt tower
  prefix gated against the published anchor deficits, coverage scans
  on the rent schedule and the (9/8, 1/10) frontier, and per-block
  kill-condition measurements; stdlib only, exit 0 = green.
tags: []
sources: []
created: 2026-08-01T02:05:00Z
updated: 2026-08-01T02:07:47Z
---

# spine_potential/L527_g1_tower_kill/routes/backward_toll_window/evidence

[[spine_potential/L527_g1_tower_kill/routes/backward_toll_window/_index|..]]

[[spine_potential/L527_g1_tower_kill/routes/backward_toll_window/evidence/backward_toll_probe.py|backward_toll_probe.py]]: The four legs (raw-orbit identity, tower-prefix pinch margins with
gated deficit series, schedule coverage scans, per-block (KC)
checks). Run: `python3 backward_toll_probe.py`; expect
`checks=58008 congruence failures=0` and exit 0.

***
