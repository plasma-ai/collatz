---
name: wall/wallb/value_law/L243_mu_equality_locus/evidence
desc: |
  Machine evidence for L243: the LS partition identity with the
  per-cell bijection count, the LS-REC recursion against fresh
  INTO-u censuses with the R = 1 witness, every pinned equality
  count and beater census at the E <= 30 fence, the r = 1 loci,
  the periodicity honest negative, the underbid-without-winning
  exhibit, the drift guard, the (5, +1) cycle face, and the
  general-q dichotomy. Quick ~0.1 s, full ~0.2 s.
tags: []
sources: []
created: 2026-07-23T23:15:58Z
updated: 2026-07-24T07:22:13Z
---

# wall/wallb/value_law/L243_mu_equality_locus/evidence

[[wall/wallb/value_law/L243_mu_equality_locus/_index|..]]

[[wall/wallb/value_law/L243_mu_equality_locus/evidence/main.py|main.py]]:
Exact-integer verifier (exit 0 = green): Theorem LS as a partition identity
from disjoint chain tallies on every census cell, LS-REC against freshly
enumerated anchor tables, the pinned EQ counts and beater censuses at the full
fence (r <= 6, E <= 30), the exact r = 1 equality loci, the periodicity probe,
the underbid and drift-guard witnesses, the (5, +1) period-2 face, and the
general-q loop-admitting counts.

[[wall/wallb/value_law/L243_mu_equality_locus/evidence/verify/_index|verify/]]:
Second-route checks for L243 from the wall steward's adversarial adjudication
(the owed legs B/C delivered with the verdict): leg A re-runs the filed evidence
in both modes; leg B adjudicates the three menu concerns (beater-letter
monotonicity proof, D_{r+1} attribution, r = 1 killers pinned); leg C (original
design) re-derives every pinned DATA clause from a fresh census engine (backward
BFS keyed by source values) at the full fence, both signs. Exit 0 = confirmed.

***

Run `python3 main.py` (add `--quick` for the reduced E <= 18
fence; the pinned E <= 30 data checks are full-mode only). Exit
0 = green; exact integer arithmetic only. Quick ~0.1 s, full
~0.2 s.

`verify/` preserves, verbatim and runnable, the adversarial legs of the wall
steward adjudication of this claim (see the claim's standing and the verify
card).
