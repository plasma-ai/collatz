---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/evidence/parameter_bounded_scan
desc: |
  Exact scan reproducing the one-defect census (52,921 configurations,
  zero positive integral hits), verifying the infinite fixed-K family
  (1, h+1, h+1) over its first 100 members, and reconstructing the twin
  fixture (K,A,Delta,S) = (7,11,-139,2363), mirrored minimum 17.
tags: []
sources: []
created: 2026-07-29T23:09:21Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/evidence/parameter_bounded_scan

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/evidence/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/evidence/parameter_bounded_scan/direct_scan.json|direct_scan.json]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/evidence/parameter_bounded_scan/direct_scan.py|direct_scan.py]]: ...

***

`direct_scan.py` with its JSON and stdout receipts (exit 0 iff the census
box holds no positive integral fixed point). The raw fixed-K domain is
infinite (the `(1, h+1, h+1)` family at `K = 3`), so parameter bounds are
required for it; a bounded-K core enumerated under the proved tail cap
`h, h' <= floor(log2 3^K)` is a legitimate finite domain and is what the
sibling probes scan.

`direct_scan.py` has no standalone `main.py` or `# evidence: entry`
declaration here; the parent `evidence/main.py` runs it on the census box
with output directed under `output/`.
