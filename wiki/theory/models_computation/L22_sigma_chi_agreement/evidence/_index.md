---
name: theory/models_computation/L22_sigma_chi_agreement/evidence
desc: |
  Machine evidence for L22: the first-dip audit re-run from
  scratch (survivor-tree enumeration with exact state, per-level
  DP cross-check, all 1,166,059 margins positive with matching
  per-level minima, the unique tight point at n = 1), a
  whole-number sigma-vs-chi scan to 2^20 on the shared tools
  orbit functions, and mutation probes. Exact integers; quick
  ~0.1 s, full ~6 s.
tags: []
sources: []
created: 2026-07-23T16:49:26Z
updated: 2026-12-09T06:13:26Z
---

# theory/models_computation/L22_sigma_chi_agreement/evidence

[[theory/models_computation/L22_sigma_chi_agreement/_index|..]]

[[theory/models_computation/L22_sigma_chi_agreement/evidence/main.py|main.py]]: ...

[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/_index|verify/]]: Verification lane for L22: refutation_review_2/, the record of the graded
fresh-context refutation-charge review of the statement as frozen on
2026-10-07 (verdict refutation-failed; second grade PASS, tier 1), which the
claim's tier 1 cites; and refutation_review/, the record of 2026-09-18 that
warranted tier 1 for the statement as it stood before 2026-10-07.

***

From the repository root, run `uv run --no-sync python wiki/theory/models_computation/L22_sigma_chi_agreement/evidence/main.py` (full) or add `--quick`; exit 0 means every check passed.
