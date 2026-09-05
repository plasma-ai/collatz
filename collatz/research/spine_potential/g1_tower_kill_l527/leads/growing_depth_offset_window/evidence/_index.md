---
name: research/spine_potential/g1_tower_kill_l527/leads/growing_depth_offset_window/evidence
desc: |
  Finite-prefix machine check for the growing-depth conserved-offset
  window on the deterministic schedule d_{j+1} = ceil(3 d_j / 2), d_0 in
  {2, 3}, 20 blocks: realizer admissibility (v_2(z_j) = d_j exactly at
  every block by literal iteration), the G1 coordinate weld to the
  shortcut orbit's parity word, and the conserved-offset window law at
  every block boundary — exact integer/Fraction arithmetic on every
  claim-bearing decision, exit 0 = green.
tags: []
sources: []
created: 2026-08-05T23:05:17Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g1_tower_kill_l527/leads/growing_depth_offset_window/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/growing_depth_offset_window/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/growing_depth_offset_window/evidence/main.py|main.py]]: ...

***

`main.py` checks the deterministic schedule
`d_{j+1} = ceil(3 d_j / 2)` from initial depths 2 and 3 for 20 blocks.
It verifies realizer admissibility by literal iteration, the parity-word
coordinate relation, and the conserved-offset identity at every block
boundary using integers and exact fractions. These are finite-prefix checks;
they do not establish an unrestricted infinite-schedule claim.
