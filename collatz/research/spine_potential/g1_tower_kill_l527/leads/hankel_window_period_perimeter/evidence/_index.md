---
name: research/spine_potential/g1_tower_kill_l527/leads/hankel_window_period_perimeter/evidence
desc: |
  Seven drivers: the exact (m,s) perimeter with rational certificates;
  the period-p bridge verified against the L601 carry recursion at
  p = 1..6 with mutation controls; the period-graded reach law; the
  two-encoding robustness check; the DIV*-free widening; the H1
  boundary against the kernel definitions (20418 checks); and a third
  independent implementation of R1(a). main.py aggregates with
  content-sense gates on each driver's printed verdict (exit 0 =
  green).
tags: []
sources: []
created: 2026-07-31T15:10:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g1_tower_kill_l527/leads/hankel_window_period_perimeter/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/hankel_window_period_perimeter/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/hankel_window_period_perimeter/evidence/encoding_robustness.py|encoding_robustness.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/hankel_window_period_perimeter/evidence/general_period_bridge.py|general_period_bridge.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/hankel_window_period_perimeter/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/hankel_window_period_perimeter/evidence/period_graded_reach.py|period_graded_reach.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/hankel_window_period_perimeter/evidence/r1_word_h1_boundary.py|r1_word_h1_boundary.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/hankel_window_period_perimeter/evidence/r1a_third_check.py|r1a_third_check.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/hankel_window_period_perimeter/evidence/rochev_perimeter.py|rochev_perimeter.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/hankel_window_period_perimeter/evidence/tape_form_widening.py|tape_form_widening.py]]: ...

***

One driver per perimeter claim, each closing with a printed verdict
line; `main.py` runs all seven and gates on the printed content —
closing lines, check counts, absence of FAIL lines, every armed
mutation fired — with the booleans computed, never hardcoded. Every
verdict-determining comparison is exact rational or integer
arithmetic.
