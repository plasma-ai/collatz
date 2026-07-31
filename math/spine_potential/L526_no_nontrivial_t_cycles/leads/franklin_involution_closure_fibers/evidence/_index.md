---
name: spine_potential/L526_no_nontrivial_t_cycles/leads/franklin_involution_closure_fibers/evidence
desc: |
  Two exact probes. probe.py (necklace-local): exhausts forward toy
  fibers, the inhabited twins, and the (K,K) family to A <= 21,
  decomposes every fiber into necklaces, and confirms the odd-necklace
  fixed-point obstruction. cross_necklace_probe.py (dihedral
  reflection): exhausts all 171 cells with A <= 18, finds no fiber
  with two necklaces, and shows reflection is not a closure symmetry
  on the inhabited twin. Both exit 0 = green.
tags: []
sources: []
created: 2026-07-31T15:11:55Z
updated: 2026-07-31T16:10:51Z
---

# spine_potential/L526_no_nontrivial_t_cycles/leads/franklin_involution_closure_fibers/evidence

[[spine_potential/L526_no_nontrivial_t_cycles/leads/franklin_involution_closure_fibers/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/leads/franklin_involution_closure_fibers/evidence/cross_necklace_probe.py|cross_necklace_probe.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/franklin_involution_closure_fibers/evidence/cross_necklace_run.log|cross_necklace_run.log]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/franklin_involution_closure_fibers/evidence/formulation|formulation]]: The necklace-local instantiation probed, distinguished from the
enriched signed/cross-necklace survey proposal.

[[spine_potential/L526_no_nontrivial_t_cycles/leads/franklin_involution_closure_fibers/evidence/probe.py|probe.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/franklin_involution_closure_fibers/evidence/rerun.log|rerun.log]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/franklin_involution_closure_fibers/evidence/run.log|run.log]]: ...

***

Run from this directory:

```sh
python3 probe.py --max-A 21
python3 cross_necklace_probe.py --max-A 18
```

Both are exact enumerations ending `PROBE_OK`; the captured outputs
are `run.log`/`rerun.log` (necklace-local) and
`cross_necklace_run.log` (reflection).
