---
name: theory/g2_divergence/div/L343_dwell_cap_theorem/evidence
desc: |
  Machine evidence for L343: exhaustive block dwell censuses for
  both 3n+1 and 3n-1 with in-block cycle detection (the cap on
  every finite dwell, the counting law with infinite-dwell points
  included, the linearization, the cycle inventory), exact
  partial-sum-plus-tail certificates for K1 < 15 and K2 < 9 with
  the closed-form rationals bracketed, Terras completeness, the
  carry negation-conjugacy with transition-level isomorphism and
  equal path counts, and reference-orbit run caps. Exit 0 = green.
tags: []
sources: []
created: 2026-07-24T11:39:02Z
updated: 2026-12-09T06:13:26Z
---

# theory/g2_divergence/div/L343_dwell_cap_theorem/evidence

[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|..]]

[[theory/g2_divergence/div/L343_dwell_cap_theorem/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/div/L343_dwell_cap_theorem/evidence/verify/_index|verify/]]: Independent second-route attack on the whole L343 dwell-cap row.

***

From the repository root, run `uv run --no-sync python wiki/theory/g2_divergence/div/L343_dwell_cap_theorem/evidence/main.py --quick` (censuses to j = 12, ~0.2 s) or `uv run --no-sync python wiki/theory/g2_divergence/div/L343_dwell_cap_theorem/evidence/main.py` (full, censuses to j = 18, ~0.6 s); every other check runs identically in both modes.
