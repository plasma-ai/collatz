---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/mechanical_pad_z_exposure/evidence/ra_next_rung
desc: 'The (R-a) next-rung battery for the mechanical-pad Z-exposure lead, structurally disjoint from both attack legs: indep_cf.py identifies the rung by running the continued fraction of an exact power-comparison interval, indep_z.py rebuilds the Theorem-Z machinery by rotation coding and Beatty brackets, ceiling_law_derived.py derives the per-rung ceiling law as a lemma, and plateau_zero_row.py proves the defect staircase''s zero row for every rung; their outputs sit beside them.'
tags: []
sources: []
created: 2026-07-30T04:42:27Z
updated: 2026-12-09T06:58:27Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/mechanical_pad_z_exposure/evidence/ra_next_rung

[[research/g2_divergence/coset_minimum_reduction_l568/leads/mechanical_pad_z_exposure/evidence/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/mechanical_pad_z_exposure/evidence/ra_next_rung/ceiling_law_derived.json|ceiling_law_derived.json]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/mechanical_pad_z_exposure/evidence/ra_next_rung/ceiling_law_derived.py|ceiling_law_derived.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/mechanical_pad_z_exposure/evidence/ra_next_rung/indep_cf.json|indep_cf.json]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/mechanical_pad_z_exposure/evidence/ra_next_rung/indep_cf.py|indep_cf.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/mechanical_pad_z_exposure/evidence/ra_next_rung/indep_z.py|indep_z.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/mechanical_pad_z_exposure/evidence/ra_next_rung/plateau_zero_row.py|plateau_zero_row.py]]: ...

***

The next-rung converge battery, every primitive implemented by a route
structurally disjoint from the lead's attack legs and reference
scripts: the rung identification is proved by running the continued
fraction of an open interval pinned by exact integer power
comparisons, the mechanical word is rebuilt by Beatty brackets, the
per-rung ceiling law is derived rather than measured, and the defect
staircase's zero row is proved for every rung. Exact rational/integer
arithmetic throughout; the committed JSON files are the recorded
outputs, and the mechanical word that `indep_z.py --stage new`
rebuilds by Beatty brackets is written under `output/`
(`mech_352502.hex`) on the first run and read back from that cache
thereafter, never from a committed checkpoint.

The Python scripts in this subdirectory are archived research probes with
no standalone `main.py` or `# evidence: entry` declaration and are not
invoked by the parent `evidence/main.py` or `collatz evidence`.
