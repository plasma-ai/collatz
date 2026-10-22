---
name: theory/g0_cycles/L906_compact_positive_phase_lattice_bound/evidence
desc: |
  Exact finite comparisons of the compact phase, positive predecessor
  formula and scalar lattice envelope, with mutation controls and
  rational logarithm certificates. These do not prove a strict gain.
tags: []
sources: []
created: 2026-10-21T09:40:05Z
updated: 2026-10-21T09:40:05Z
---

# theory/g0_cycles/L906_compact_positive_phase_lattice_bound/evidence

[[theory/g0_cycles/L906_compact_positive_phase_lattice_bound/_index|..]]

[[theory/g0_cycles/L906_compact_positive_phase_lattice_bound/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g0_cycles/L906_compact_positive_phase_lattice_bound/evidence/main.py`.
Default and `--quick` are identical, take seconds, and write no files.
All arithmetic is integer or `Fraction`. Optimized Python runs the same
checks; no successful outcome depends on `assert`.

The entry point loads the repository-relative helper
`wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/evidence/util/compact_phase_checks.py`.
That helper and `tools.Checker` are its only code dependencies beyond
the standard library. The cut formula is compared with direct lattice
distance on every positive conductor cell through length eight, every
suffix weight, radii `1,1/2,1/8` and the adaptive radius. This broad
identity domain includes cells outside the narrower upper-bound domain;
the upper bound for all stated cells rests on the written proof.

The tests also detect omission of the prefix shift or real cut, check
the suffix predecessor by literal iteration, and include a nonclosure
with positive compact weight. Exact rational logarithm enclosures certify
the parameters used by the separate scalar-relaxation counterfamily.
