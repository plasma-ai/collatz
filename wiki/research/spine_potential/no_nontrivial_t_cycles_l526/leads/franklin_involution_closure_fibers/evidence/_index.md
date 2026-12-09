---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/franklin_involution_closure_fibers/evidence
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
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/franklin_involution_closure_fibers/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/franklin_involution_closure_fibers/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/franklin_involution_closure_fibers/evidence/cross_necklace_probe.py|cross_necklace_probe.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/franklin_involution_closure_fibers/evidence/formulation|formulation]]: The necklace-local instantiation probed, distinguished from the
enriched signed/cross-necklace survey proposal.

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/franklin_involution_closure_fibers/evidence/probe.py|probe.py]]: ...

***

Run from this directory:

```sh
python3 probe.py --max-A 21
python3 cross_necklace_probe.py --max-A 18
```

Both are exact enumerations ending `PROBE_OK`; retained finite census data
is in `assets/closure_fibers.json` (necklace-local) and
`assets/cross_necklace_census.json` (reflection).

The Python scripts in this folder are archived research probes with no
`main.py` or `# evidence: entry` declaration and are not run by
`collatz evidence`.
