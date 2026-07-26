---
name: models_computation/L22_sigma_chi_agreement/evidence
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
updated: 2026-07-25T00:56:51Z
---

# models_computation/L22_sigma_chi_agreement/evidence

[[models_computation/L22_sigma_chi_agreement/_index|..]]

[[models_computation/L22_sigma_chi_agreement/evidence/main.py|main.py]]: Exact
integer re-run of the first-dip audit: a survivor-tree DFS
enumerates every class first dipping at j <= 18 (quick) / 30 (full,
all 1,166,059 classes), cross-checks per-level counts against the
survivor DP, certifies every margin strictly positive with the
anchored per-level minima and the unique tight point at n = 1, then
scans sigma(n) = chi(n) for every 1 < n <= 2^14 / 2^20 and runs two
mutation legs. Quick ~0.1 s, full ~6 s.

***

Run `python3 main.py` (full) or `python3 main.py --quick`;
exit 0 means every check passed.
