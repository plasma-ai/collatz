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
updated: 2026-09-18T22:10:39Z
---

# theory/models_computation/L22_sigma_chi_agreement/evidence

[[theory/models_computation/L22_sigma_chi_agreement/_index|..]]

[[theory/models_computation/L22_sigma_chi_agreement/evidence/main.py|main.py]]: ...

[[theory/models_computation/L22_sigma_chi_agreement/evidence/verify/_index|verify/]]: Verification lane for L22: refutation_review_4b32b39b7/, the record of
the graded fresh-context refutation-charge review at 4b32b39b7 (verdict
refutation-failed; grade PASS, tier 1 in force, conditioned on L20 and L21
standing at tier 1 at filing), which the claim's tier 1 cites.

***

Run `python3 main.py` (full) or `python3 main.py --quick`;
exit 0 means every check passed.
