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
updated: 2026-07-30T02:24:28Z
---

# g0_cycles/L618_depth_m_collapse_identity/evidence

[[g0_cycles/L618_depth_m_collapse_identity/_index|..]]

[[g0_cycles/L618_depth_m_collapse_identity/evidence/main.py|main.py]]: ...

***

Run: `python3 main.py` (from this directory; ~10 s; writes
`output/report.json` and `output/python_version.txt`). Exit 0 and the
printed `ALL 16 CHECKS PASSED` line are the pass condition.
