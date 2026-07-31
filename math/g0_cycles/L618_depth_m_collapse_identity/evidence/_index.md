---
name: g0_cycles/L618_depth_m_collapse_identity/evidence
desc: |
  Exact-integer checks for the L618 depth-m collapse identity package.
  main.py certifies the CF digits of log2 3 (alternation + mediant
  crossing), builds the ladder, and checks all four clauses: the
  determinant at all 91 pairs r < j <= 13 with K recovered
  independently by exact rational elimination, the matching-sum form
  by explicit matching enumeration at m <= 6, the gcd law with the
  (11, 4) = 23 instance and depth-3 coprimality, the closed forms and
  the W2S anchor. Deterministic, stdlib only, exit 0 iff all pass.
tags: []
sources: []
created: 2026-07-30T02:15:00Z
updated: 2026-07-30T17:46:02Z
---

# g0_cycles/L618_depth_m_collapse_identity/evidence

[[g0_cycles/L618_depth_m_collapse_identity/_index|..]]

[[g0_cycles/L618_depth_m_collapse_identity/evidence/main.py|main.py]]: ...

[[g0_cycles/L618_depth_m_collapse_identity/evidence/size_law_135/_index|size_law_135/]]: The independent exact 135-pair re-derivation: factor-two rescaled
bracket by integer cross-multiplication on every pair, zero
sandwich/splitting/valuation exceptions, the (14,11) wall and T-form
j = 11 slack fixtures, CF ladder certified through index 17.

[[g0_cycles/L618_depth_m_collapse_identity/evidence/verify/_index|verify/]]: Pool #3 steward's independent verification instruments for L618:
main.py (the adversarial harness; frozen-pin author re-run + planted
controls; run from the repo root with --repo-root .) (the harness carries its statement-surface attack in main.py). report.md is the pooled four-claim report of
record (pre-adjudication verdicts; adjudicated by the owning front,
repairs recorded on the Roadmap). The pin grades the pool #3 freeze,
not the working tree -- post-repair verification is pool #4's fresh
instrument.

***

Run: `python3 main.py` (from this directory; ~10 s; writes
`output/report.json` and `output/python_version.txt`). Exit 0 and the
printed `ALL 16 CHECKS PASSED` line are the pass condition.
