---
name: spine_potential/L526_no_nontrivial_t_cycles/leads/staircase_descent_theorem/evidence
desc: |
  The toy-cell decomposition census. probe.py expands every exact
  closure on the toy battery (exhaustive through the 203,490 words of
  (13,21)) as a signed 2-3-monomial multiset, enumerates all zero
  subsums, computes optimal maximum block lengths, and records the
  binary-expansion-of-3^k length calibration for k <= 20. Exit 0 from
  this location; run.log ends PROBE_OK.
tags: []
sources: []
created: 2026-07-31T16:20:00Z
updated: 2026-07-31T16:11:26Z
---

# spine_potential/L526_no_nontrivial_t_cycles/leads/staircase_descent_theorem/evidence

[[spine_potential/L526_no_nontrivial_t_cycles/leads/staircase_descent_theorem/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/leads/staircase_descent_theorem/evidence/formulation|formulation]]: The probed formulation, verbatim: signed 2-3-monomial expansion of
every exact toy closure, exhaustive zero-subsum enumeration, optimal
maximum block length, and the binary-expansion-of-3^k length
calibration; the bound-6 proxy is falsifier-sized.

[[spine_potential/L526_no_nontrivial_t_cycles/leads/staircase_descent_theorem/evidence/probe.py|probe.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/staircase_descent_theorem/evidence/run.log|run.log]]: ...

***

Run from this directory:

```sh
python3 probe.py --max-A 21 --binary-witness-max-k 20 --bounded-length 6
```

Exact integer arithmetic throughout; subset-sum searches run only on
the finitely many closing lifts. The captured output is `run.log`.
