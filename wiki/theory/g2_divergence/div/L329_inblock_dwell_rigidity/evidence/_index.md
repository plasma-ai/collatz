---
name: theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence
desc: |
  Machine evidence for L329: exhaustive dichotomy and exclusion
  sweeps on full blocks, W-recurrence vs brute enumeration, Lemma T
  bijectivity, the run-count law on the four reference orbits,
  exact-rational delta and hover certificates, and the dwell census
  fence. Exact integer/Fraction arithmetic; exit 0 = green.
tags: []
sources: []
created: 2026-07-23T23:41:07Z
updated: 2026-11-11T03:04:35Z
---

# theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence

[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index|..]]

[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/_index|verify/]]: Independent verification records for L329: refutation_review_2/, the
graded fresh blind refutation-charge review of the statement as frozen
at 2026-11-11T00:27:37Z (verdict refutation-failed; grade PASS, the
tier-1 acceptance the claim's tier 1 cites); refutation_review/, the
graded review of the statement as of 2026-09-18, whose clause (f)
wording differs; and main.py, the harness of an earlier fresh-context
review, a leg without a report (it confers no tier).

***

Run `uv run --no-sync python wiki/theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/main.py --quick`
from the repository root for the fast pass; full mode (without `--quick`)
extends the sweeps and reproduces the j = 12..16 dwell-census fence exactly.
