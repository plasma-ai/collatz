---
name: theory/g0_cycles/L1_cycle_bijection/evidence
desc: |
  Machine evidence for L1: the Phi/Psi bridge verified on every
  cycle found by exhaustive sweeps over positive and negative
  starting ranges, plus structural and mutation checks.
tags: []
sources: []
created: 2026-07-23T16:35:50Z
updated: 2026-12-04T02:12:50Z
---

# theory/g0_cycles/L1_cycle_bijection/evidence

[[theory/g0_cycles/L1_cycle_bijection/_index|..]]

[[theory/g0_cycles/L1_cycle_bijection/evidence/main.py|main.py]]: ...

[[theory/g0_cycles/L1_cycle_bijection/evidence/verify/_index|verify/]]: Independent verification records for L1, one per review cycle:
refutation_review/ holds the review of the statement as of 2026-09-18
(verdict refutation-failed; grade PASS with tier 1 asserted for that
statement, whose closing sentence differs from the card's), and
refutation_review_2/ the fresh blind review of the repaired statement as
frozen at 2026-11-11T00:19:14Z (verdict refutation-failed; D1-D8, none
load-bearing; an earlier VOID grade; the PASS grade that L1's tier 1 cites).

***

From the repository root, run `uv run --no-sync python wiki/theory/g0_cycles/L1_cycle_bijection/evidence/main.py` (or `--quick`); exit 0 = green.
