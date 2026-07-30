---
name: memory
desc: |
  Node memory for the supply-side leaf crew (main.collatz.g1.supply):
  the audit ledger, the standing state of the three-part charge, and
  calibration facts for pricing the next plan.
tags: []
sources: []
created: 2026-07-30T03:08:29Z
updated: 2026-07-30T06:46:25Z
---

# memory

[[audits|audits]]: The REVIEW seat's audit ledger: one entry per iteration — model stamp,
timestamp, iteration label, the central claim audited, exactly one verdict
(REFUTED / SURVIVED / UNRESOLVED / NO-OP) with a concrete reason, and the
audited-state fingerprint addendum COMMIT re-checks.

[[state|state]]: Standing state of the three-part charge after 38.1: part 1 filed as
L610 (corrected statement — the posed 7.5e13 form died), part 3's
probe verdict NO-GO filed on the route, part 2 untouched (iteration
2's pose), plus calibration and environment facts for the next plan.

***
