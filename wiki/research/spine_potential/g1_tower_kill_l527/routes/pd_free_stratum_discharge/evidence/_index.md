---
name: research/spine_potential/g1_tower_kill_l527/routes/pd_free_stratum_discharge/evidence
desc: |
  Exit-determining runner for the pd-free stratum discharge: two staged
  exact probes (the realizer certificate at 164,864 bounded orbit
  points with a one-bit tightening mutation; the doubling-ray empty-pd
  witnesses over three schedules with a linear-schedule control),
  decisive content fields re-asserted from the parsed payloads. Exit 0 =
  green.
tags: []
sources: []
created: 2026-07-31T05:00:00Z
updated: 2026-12-09T06:13:26Z
---

# research/spine_potential/g1_tower_kill_l527/routes/pd_free_stratum_discharge/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/pd_free_stratum_discharge/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/pd_free_stratum_discharge/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/pd_free_stratum_discharge/evidence/main.py` (stdlib only; ~2 min). The runner executes the two
staged probes under `util/` and re-asserts the content the route relies
on: zero certificate violations at all 164,864 exact orbit points with
the tightening mutation firing; zero missing later-dominance witnesses
on the doubling rays (empty word-level pd set) with the linear-depth
control exhibiting a pd initial anchor. Every check is
exit-determining: falsifying an asserted count or bound flips the exit
to 1 (verified by a tighten-and-restore mutation on the floor-bits
threshold).
