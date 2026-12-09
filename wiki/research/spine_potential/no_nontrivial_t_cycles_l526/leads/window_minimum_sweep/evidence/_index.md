---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/window_minimum_sweep/evidence
desc: |
  The sweep measurement: 200000 uniform random odd integers in the
  certified live corner window, each iterated to first descent below
  itself (fixed seed 20260729, deterministic); the death-step
  histogram, the measured mean 3.4956 odd steps, the deepest deaths,
  and the whole-window price arithmetic against the exact live
  population.
tags: []
sources: []
created: 2026-07-29T13:37:02Z
updated: 2026-12-09T06:13:26Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/window_minimum_sweep/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/window_minimum_sweep/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/window_minimum_sweep/evidence/main.py|main.py]]: ...

***

Deterministic sweep over 200,000 uniform random odd integers in the certified live corner window (fixed seed 20260729), iterating each to first descent below itself and recording the death-step histogram, mean odd steps, deepest deaths, and whole-window price arithmetic. From the repository root, run `uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/window_minimum_sweep/evidence/main.py`; exit 0 = green, byte-identical rerun.
