---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/certificate_admission_price/evidence
desc: |
  main.py: exact, deterministic engine for the admission-price lead --
  rebuilds the (7, 5)/(8, 5) censuses with the 2x2 window table at P,
  the (9, 6) and (9, 5) Delta > 0 legs (the latter tracked mod P and
  mod the full conductor at once), audits the gap-sweep identity by
  brute force, and runs the twin control; four planted controls flip
  its verdicts (--control), --quick for the short pass.
tags: []
sources: []
created: 2026-07-31T05:38:35Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/certificate_admission_price/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/certificate_admission_price/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/certificate_admission_price/evidence/main.py|main.py]]: ...

***

One deterministic exact engine carrying the lead's measured witnesses:
the census legs, the gap-sweep identity audited by brute force, and the
twin control. Its four planted controls must flip its verdicts;
--quick gives the short pass.
