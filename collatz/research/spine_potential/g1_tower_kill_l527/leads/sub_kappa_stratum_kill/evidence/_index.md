---
name: research/spine_potential/g1_tower_kill_l527/leads/sub_kappa_stratum_kill/evidence
desc: |
  Exact-integer probe of the stratum kill's finite infrastructure:
  main.py runs util/join_probe.py fresh at the reference bounds (the
  word/residue bijection through length 15, 45,756 escape cutoffs with
  83,459 collision-free factor instances, 209,133 growth inequalities,
  the sharp cutoff witness seed 55/N=8/tau=18), requires
  reproduction-equality against the staged reference payload, then
  runs the carry and cutoff content mutations, each required to fail.
  Exit 0 = green.
tags: []
sources: []
status: open
created: 2026-07-30T19:29:52Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g1_tower_kill_l527/leads/sub_kappa_stratum_kill/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/sub_kappa_stratum_kill/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/sub_kappa_stratum_kill/evidence/main.py|main.py]]: ...

***

`main.py` (no arguments, exits 0 = green): runs `util/join_probe.py`
at the reference bounds (`--max-seed 4096 --max-word-length 15
--max-N 12 --max-steps 5000`), compares the fresh payload JSON-equal
(modulo elapsed time) against `util/result_reference.json`, then runs
the two content mutations — the carry exponent (caught at the one-bit
word) and widening the factor range through position `tau` (caught on
the sharp witness) — each required to exit nonzero. All arithmetic in
the probe is exact Python integers. These computations test the finite
infrastructure of the chain, not its universally quantified
conclusion; the candidate proof on the parent page supplies that.
