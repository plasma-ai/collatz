---
name: memory
desc: |
  The G1 front's node memory: the audit ledger, the working frontier
  state, and orientation-event records.
tags: []
sources: []
created: 2026-07-29T10:55:15Z
updated: 2026-07-29T14:34:33Z
---

# memory

[[audits|audits]]: The REVIEW audit ledger: one entry per iteration — model stamp,
timestamp, iteration label, central claim, verdict
(REFUTED/SURVIVED/UNRESOLVED/NO-OP) with the concrete reason, and
the audited-state fingerprint appended after the wrap-up.

[[frontier|frontier]]: The G1 front's working state: where the kill's difficulty is
located, what stands filed, the verify and literature debts, and
the pricing calibration — pruned in place each iteration.

[[orientation_events|orientation_events]]: Orientation anomalies and their resolutions — races, brief misses,
and merge events settled outside PREPARE's normal pass. Pruned in
place; an entry drops when its lesson is absorbed or moot.

***

***

The node knowledge store: audits (the verdict ledger), frontier (the
working state the next PLAN opens on), orientation_events (anomaly log,
pruned in place).
