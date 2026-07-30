---
name: memory
desc: |
  Node memory root for the wms_depth_collapse probe cell: the audit
  ledger and the state-of-record page.
tags: []
sources: []
created: 2026-07-30T02:50:27Z
updated: 2026-07-30T09:19:16Z
---

# memory

[[audits|audits]]: REVIEW audit ledger — one entry per iteration: model stamp, timestamp,
iteration label, central claim, verdict (REFUTED / SURVIVED /
UNRESOLVED / NO-OP) with concrete reason, and the audited-state
fingerprint addendum.

[[state|state]]: Node state of record — verdict path, the filed verdict package with
digests, the open remainder, and pricing calibration. Pruned, never
appended: this page states what is true now.

***

Leaf probe cell on the `area_r_usable_depth_collapse` door, bar item 3.
The audits page carries the per-iteration REVIEW verdicts and
fingerprints; the state page carries the live position, the artifact
digests of record, and the 32.2 frontier.
