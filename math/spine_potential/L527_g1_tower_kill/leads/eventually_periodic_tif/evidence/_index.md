---
name: spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence
desc: |
  The periodic-point formula verified as a 2-adic identity at
  several depths, DIV* iff 3^k > 2^p measured on six periodic words,
  nu < 0 with nonzero high-band bits, the eventually-periodic formula
  matched against the raw residue in 24 cases, and the bridge lead's
  gcd-23 witness confirmed outside the DIV* class, with a
  one-mutation scratch-copy audit.
tags: []
sources: []
created: 2026-07-30T13:27:09Z
updated: 2026-07-30T13:27:09Z
---

# spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence

[[spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/main.py|main.py]]: Exit-determining driver: runs the checker, requires RESULT PASS,
zero failures, the 5-check floor, and every required named check.

[[spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/mutation_audit.py|mutation_audit.py]]: Scratch-copy mutation audit (ruling iv): a wrong-sign conductor
must exit nonzero at the named check.

[[spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/mutation_output/_index|mutation_output/]]: ...

[[spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif/evidence/periodic_tif.py|periodic_tif.py]]: The independent checker: nu(w) = -C_p/D as an exact 2-adic
identity, the DIV* dichotomy, negativity with high-band ones, the
prefixed formula in 24 cases, and the out-of-class witness — 5
exit-determining checks.

***

`main.py` (`python3 main.py`, under a minute, stdlib only) runs
`periodic_tif.py` and exits 0 exactly when all 5 named checks pass with
`RESULT PASS`, zero failures, and every required substring present.
`mutation_audit.py` (`python3 mutation_audit.py`) patches a scratch copy
only — the committed checker is never modified — and exits 0 exactly when
the planted mutation dies at its intended named check. Output directories
default beside the drivers; both accept an explicit output path as their
first argument.
