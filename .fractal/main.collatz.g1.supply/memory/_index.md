---
name: memory
desc: |
  Node memory for the supply-side leaf crew (main.collatz.g1.supply):
  the audit ledger, the standing state of the three-part charge, and
  calibration facts for pricing the next plan.
tags: []
sources: []
created: 2026-07-30T03:08:29Z
updated: 2026-07-30T08:53:27Z
---

# memory

[[audits|audits]]: The REVIEW seat's audit ledger: one entry per iteration — model stamp,
timestamp, iteration label, the central claim audited, exactly one verdict
(REFUTED / SURVIVED / UNRESOLVED / NO-OP) with a concrete reason, and the
audited-state fingerprint addendum COMMIT re-checks.

[[state|state]]: Standing state of the three-part charge after 38.2: parts 1 and 2
both filed (L610; L611+L612+L613 with the primary-pass debt closed
and the census-route no-go proved), part 3's probe verdict NO-GO
standing, part 3 the remaining open object (iteration 3's pose, in
a non-multiplicity currency), plus calibration and environment
facts for the next plan.

***
