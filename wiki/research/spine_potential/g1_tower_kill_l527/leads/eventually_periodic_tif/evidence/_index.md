---
name: research/spine_potential/g1_tower_kill_l527/leads/eventually_periodic_tif/evidence
desc: |
  The periodic-point formula verified as a 2-adic identity at
  several depths, DIV* iff 3^k > 2^p measured on six periodic words,
  nu < 0 with nonzero high-band bits, the eventually-periodic formula
  matched against the raw residue in 24 cases, and the bridge lead's
  gcd-23 witness confirmed outside the DIV* class, the one-way
  implication isolated, and the exact 1110 overlap witness checked,
  with a three-mutation scratch-copy audit.
tags: []
sources: []
created: 2026-07-30T13:27:09Z
updated: 2026-12-09T06:13:26Z
---

# research/spine_potential/g1_tower_kill_l527/leads/eventually_periodic_tif/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/eventually_periodic_tif/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/eventually_periodic_tif/evidence/consequence_check.py|consequence_check.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/eventually_periodic_tif/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/eventually_periodic_tif/evidence/mutation_audit.py|mutation_audit.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/eventually_periodic_tif/evidence/periodic_tif.py|periodic_tif.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/eventually_periodic_tif/evidence/verify/_index|verify/]]: Preserved disjoint verifier leg and candidate refutation-failed record for the whole PERTIF package.

***

`main.py` (`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/leads/eventually_periodic_tif/evidence/main.py`, under a minute, stdlib only) runs
both checkers and exits 0 exactly when all 8 named checks pass with
`RESULT PASS`, zero failures, and every required substring present.
`mutation_audit.py` (`python3 mutation_audit.py`) patches scratch copies
only — the committed checkers are never modified — and exits 0 exactly when
all three planted mutations die at their intended named checks. Output directories
default beside the drivers; both accept an explicit output path as their
first argument.
