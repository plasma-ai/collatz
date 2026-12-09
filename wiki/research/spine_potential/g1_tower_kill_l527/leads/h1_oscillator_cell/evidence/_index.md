---
name: research/spine_potential/g1_tower_kill_l527/leads/h1_oscillator_cell/evidence
desc: |
  One exact leg: main.py reconstructs the H1 oscillator witness (runs
  a_i = 4*2^i, return-tuned gaps) and checks by exact Fraction
  arithmetic the block structure, the total length 25,971, the return
  of the rational orbit to [1,2) at every block end (the block-end
  value P_N(1+S_N), the not-DIV* witness), gap minimality, the bare
  multiplier below 2 at every return (a consequence, since it is at
  most that value), and a gap-widening mutation control. Exit 0 =
  green; ratios are report lines only.
tags: []
sources: []
created: 2026-08-05T20:30:00Z
updated: 2026-12-09T06:13:26Z
---

# research/spine_potential/g1_tower_kill_l527/leads/h1_oscillator_cell/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/h1_oscillator_cell/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/h1_oscillator_cell/evidence/main.py|main.py]]: ...

***

`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/leads/h1_oscillator_cell/evidence/main.py` reconstructs the witness word exactly and exits 0
only on all-green printed output; every check is decided by exact
integer/`Fraction` comparison, with the gap/run ratios confined to
report lines.
