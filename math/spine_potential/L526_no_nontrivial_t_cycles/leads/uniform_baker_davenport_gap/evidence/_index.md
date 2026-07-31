---
name: spine_potential/L526_no_nontrivial_t_cycles/leads/uniform_baker_davenport_gap/evidence
desc: |
  The Baker–Davenport circularity probe. probe.py builds the complete
  rational phase family at cells (3,7), (4,9), (4,11) and the
  inhabited twin (7,11), then tests the common positivity
  epsilon(mu,q) = ||q mu|| - M||q gamma|| over 60 convergents of
  log2 3 at 120 decimal digits. Exit 0 from this location; run.log
  ends PROBE_OK.
tags: []
sources: []
created: 2026-07-31T16:20:00Z
updated: 2026-07-31T16:11:26Z
---

# spine_potential/L526_no_nontrivial_t_cycles/leads/uniform_baker_davenport_gap/evidence

[[spine_potential/L526_no_nontrivial_t_cycles/leads/uniform_baker_davenport_gap/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/leads/uniform_baker_davenport_gap/evidence/formulation|formulation]]: The probed formulation, verbatim: the complete rational phase family
per cell and the classical Baker-Davenport positivity quantity tested
simultaneously over all phases per convergent — the decisive
epsilon/uniformity step only.

[[spine_potential/L526_no_nontrivial_t_cycles/leads/uniform_baker_davenport_gap/evidence/probe.py|probe.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/uniform_baker_davenport_gap/evidence/run.log|run.log]]: ...

***

Run from this directory:

```sh
python3 probe.py --max-A 11 --max-convergents 60
```

Rational phase distances are exact; only gamma = log2 3 uses 120-digit
decimal arithmetic, with sign margins far above the truncation except
where the exact zero-phase control already decides the sign. The
captured output is `run.log`.
