---
name: research/spine_potential/g1_tower_kill_l527/leads/rdx_finitization_splitting/evidence
desc: |
  Independent exact-integer probes of the burst–cooldown witness:
  wstar_probe.py rebuilds the three-cycle w* prefix, realizes the
  1782-bit cylinder lift, follows the true orbit to termination
  verifying each anchor's pd and clearance class, and fires two
  mutation controls; steering_probe.py checks the frontier-digit
  identity off the independent residue and builds the 9-cycle steered
  word, firing its own mutation. main.py runs both; exit 0 iff every
  decisive check is green.
tags: []
sources: []
created: 2026-07-30T08:21:36Z
updated: 2026-12-09T06:13:26Z
---

# research/spine_potential/g1_tower_kill_l527/leads/rdx_finitization_splitting/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/rdx_finitization_splitting/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/rdx_finitization_splitting/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/rdx_finitization_splitting/evidence/steering_probe.py|steering_probe.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/rdx_finitization_splitting/evidence/wstar_probe.py|wstar_probe.py]]: ...

***

Run `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/leads/rdx_finitization_splitting/evidence/main.py` (no arguments; ~seconds). Deep mode
(`wstar_probe.py --mode deep --cycles 6`) extends to the 8,909-letter,
51-anchor word and the ν-digit census; its recorded outcomes are quoted
on the lead page. The steering leg (`steering_probe.py`, run by main.py)
verifies the 37,336-letter steered build: 9/9 prescriptions independently
confirmed by the cylinder residue, strict descent over all 91 anchors, 18
dips, episode lengths 4..12, gauge floors 149 → 21,277 bits at the
decisions, the lift realizing the whole prefix, two-gap freedom at gaps
29/30, and the gap-27 descent break.
