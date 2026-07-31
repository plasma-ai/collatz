---
name: memory
desc: ...
tags: []
sources: []
created: 2026-07-30T21:56:16Z
updated: 2026-07-31T00:06:47Z
---

# memory

[[audits|audits]]: The node's audit ledger: one entry per iteration from the REVIEW
seat -- model stamp, timestamp, iteration label, the central claim
audited, exactly one verdict (REFUTED / SURVIVED / UNRESOLVED /
NO-OP) with its concrete reason, and the audited-state fingerprint
appended as the entry's one addendum.

[[calibration|calibration]]: Priced-vs-actual spend rows per iteration, and the per-target-class
cost bases the next PLAN prices from. Updated every REVIEW.

[[conventions|conventions]]: The landing-surface contract this lane builds against, verified in
code and by experiment -- the rigid triple law, the two seams
(lean:-pin join and the dependency fence), the staged-triple
protocol, and the house patterns to reuse.

[[state|state]]: Per-target status board for the kernel lane's Phase-1 docket --
what is landed, staged, in flight, and untouched, with the live
blockers named. Pruned to current truth every REVIEW, never
appended as history.

***
