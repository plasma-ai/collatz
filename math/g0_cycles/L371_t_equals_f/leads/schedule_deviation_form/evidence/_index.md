---
name: g0_cycles/L371_t_equals_f/leads/schedule_deviation_form/evidence
desc: |
  Exact-integer checks for the schedule-deviation lead: the even-step
  count identity f_{i_j} = i_j - (j-1) on all odd starts below 2^12 to
  depth 40, the D = 100 window-pinch tail count
  (119,663,505,913,402,451,337 even steps lag by > 100), and the
  forced-lag integer certificate pair at D = 112 / 113. The identity
  (3/2)^{c-1} = 2 needs no computation (algebra, stated on the lead).
tags: []
sources: []
created: 2026-07-30T05:41:06Z
updated: 2026-07-30T06:06:10Z
---

# g0_cycles/L371_t_equals_f/leads/schedule_deviation_form/evidence

[[g0_cycles/L371_t_equals_f/leads/schedule_deviation_form/_index|..]]

[[g0_cycles/L371_t_equals_f/leads/schedule_deviation_form/evidence/main.py|main.py]]: ...

***

`main.py` — deterministic, stdlib only, exact integer arithmetic; exits
0 iff all 5 checks pass. Run:

```sh
python3 math/g0_cycles/L371_t_equals_f/leads/schedule_deviation_form/evidence/main.py
```
