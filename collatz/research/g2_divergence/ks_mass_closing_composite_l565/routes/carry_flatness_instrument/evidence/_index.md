---
name: research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/evidence
desc: |
  The route's probe record and audits. Exact enumerations refute the
  uniform (F-2adic) depth-flatness input (DP-exact through g=200);
  the prefix-code/Hamming-tail obstruction memo survives an
  independent four-leg adversarial audit. The LTE-only
  reconstruction and the literal (-1)^v twist are refuted exactly.
  The fixed-weight lemma and weight-divergence factorization isolate
  the exact repair fork. main.py reproduces all five recorded
  verdicts in a temp copy.
tags: []
sources: []
created: 2026-07-31T21:05:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/evidence

[[research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/_index|..]]

[[research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/evidence/all_cells.tsv|all_cells.tsv]]: ...

[[research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/evidence/audit_fixed_weight_lemma.py|audit_fixed_weight_lemma.py]]: ...

[[research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/evidence/audit_obstruction.py|audit_obstruction.py]]: ...

[[research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/evidence/audit_q1.py|audit_q1.py]]: ...

[[research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/evidence/fixed_weight_lemma.txt|fixed_weight_lemma.txt]]: ...

[[research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/evidence/global_verdict.json|global_verdict.json]]: ...

[[research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/evidence/lemma_verdict.json|lemma_verdict.json]]: ...

[[research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/evidence/lte_match_table.txt|lte_match_table.txt]]: ...

[[research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/evidence/lte_probe.py|lte_probe.py]]: ...

[[research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/evidence/lte_verdict.json|lte_verdict.json]]: ...

[[research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/evidence/main.py|main.py]]: ...

[[research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/evidence/peak_table.txt|peak_table.txt]]: ...

[[research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/evidence/prefix_collision_obstruction.txt|prefix_collision_obstruction.txt]]: ...

[[research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/evidence/prefix_dp.py|prefix_dp.py]]: ...

[[research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/evidence/prefix_dp_scale_table.txt|prefix_dp_scale_table.txt]]: ...

[[research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/evidence/prefix_dp_verdict.json|prefix_dp_verdict.json]]: ...

[[research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/evidence/q1_verdict.json|q1_verdict.json]]: ...

[[research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/evidence/twist_gap_table.txt|twist_gap_table.txt]]: ...

[[research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/evidence/twist_probe.py|twist_probe.py]]: ...

[[research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/evidence/twist_verdict.json|twist_verdict.json]]: ...

[[research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/evidence/weight_divergence_factorisation.txt|weight_divergence_factorisation.txt]]: ...

[[research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/evidence/weight_factorization.py|weight_factorization.py]]: ...

[[research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/evidence/weight_factorization_verdict.json|weight_factorization_verdict.json]]: ...

***

Exact integer/rational arithmetic in every verdict-bearing check; floats
appear only in reported logarithms and fits. Probe scripts are
CLI-parameterized and hard-guarded to their registered domains; a
falsified-as-probed probe exits 1 by design, so the driver asserts the
JSON verdict fields, never exit codes. Wider-run provenance: the g=18..23
full-address enumerations (up to 250,945,398 words at (23,37)) ran on the
compiled enumerator recorded in the probe pass; the DP reproduces their
every P_d exactly, so the DP carries the record.

`prefix_dp.py` validates its DP against `depth_exact.tsv` and
`depth_g23.tsv`, the compiled enumerator's row files, which are not
retained, so it does not run from this tree; its recorded
`prefix_dp_verdict.json` is reproduced by the independent DP leg of
`audit_q1.py`, which recomputes every archived scale (main.py leg 3).

Re-run: `python3 main.py` (runs all five legs in a temp copy, ~30 s).
