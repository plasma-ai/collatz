---
name: memory
desc: |
  The ess_window leaf's node memory: the REVIEW audit ledger and the
  node's standing state (docket status, key findings, calibration,
  promotion candidates).
tags: []
sources: []
created: 2026-07-31T02:53:26Z
updated: 2026-07-31T06:24:35Z
---

# memory

[[audits|audits]]: The REVIEW audit ledger: one entry per iteration -- model stamp,
timestamp, iteration label, central claim, verdict
(REFUTED/SURVIVED/UNRESOLVED/NO-OP) with reason, and the
audited-state fingerprint appended after all writes.

[[state|state]]: The node's standing state: docket status per audit item, the key
structural findings the corpus filings carry, operational
calibration (seat costs, probe cost shapes), and what the next
iteration owes.

***
