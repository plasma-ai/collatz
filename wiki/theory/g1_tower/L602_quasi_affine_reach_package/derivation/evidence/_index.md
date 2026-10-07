---
name: theory/g1_tower/L602_quasi_affine_reach_package/derivation/evidence
desc: |
  Seven drivers, eight runs, four independent implementations: the
  collapse/family battery at two 2-adic precisions; the exact VW
  threshold chart; Lemma A at every anchor and Lemmas B-C and Theorem R
  at late anchors of 407 schedules; R.1's negative direction via the
  exact carry recursion;
  the no-cancellation sweep; the independent census with lex-tie
  closure and doubling probe; and the fourth independent K=4 brute-force
  audit. main.py aggregates and asserts every all-green closing line
  (exit 0 = green).
tags: []
sources: []
created: 2026-07-31T12:05:00Z
updated: 2026-10-07T22:41:02Z
---

# theory/g1_tower/L602_quasi_affine_reach_package/derivation/evidence

[[theory/g1_tower/L602_quasi_affine_reach_package/derivation/_index|..]]

[[theory/g1_tower/L602_quasi_affine_reach_package/derivation/evidence/audit_k4_reach.py|audit_k4_reach.py]]: ...

[[theory/g1_tower/L602_quasi_affine_reach_package/derivation/evidence/div_negative.py|div_negative.py]]: ...

[[theory/g1_tower/L602_quasi_affine_reach_package/derivation/evidence/main.py|main.py]]: ...

[[theory/g1_tower/L602_quasi_affine_reach_package/derivation/evidence/no_cancellation_proof.py|no_cancellation_proof.py]]: ...

[[theory/g1_tower/L602_quasi_affine_reach_package/derivation/evidence/qreach_check.py|qreach_check.py]]: ...

[[theory/g1_tower/L602_quasi_affine_reach_package/derivation/evidence/reach_cell.py|reach_cell.py]]: ...

[[theory/g1_tower/L602_quasi_affine_reach_package/derivation/evidence/resolve_reach_verify.py|resolve_reach_verify.py]]: ...

[[theory/g1_tower/L602_quasi_affine_reach_package/derivation/evidence/threshold_chart.py|threshold_chart.py]]: ...

***

Every decisive check is exact — integer or rational comparisons, with
high-precision 2-adic arithmetic confined to the collapse battery — but
for two containment checks in `resolve_reach_verify.py`: its check of
the printed ρ-window right endpoints accepts a float comparison with a
`5e-10` cushion when the exact rational test fails, and its check of
the printed `θ_ℓ` values compares floats with a `2e-6` cushion, so
either can report `contained=True` for a value just outside the
certified rational enclosure. The
census, reach-cell, and fourth independent K=4 legs are independent
implementations of the same claims, so their agreement is a cross-check
rather than a replay; main.py is the single aggregating entry point.
