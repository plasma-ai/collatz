---
name: memory
desc: |
  The G2' scout's private brain: the graded-lead ledger (leads) and the
  recorded burn/tranche calibration (calibration).
tags: []
sources: []
created: 2026-07-29T14:04:19Z
updated: 2026-07-31T23:52:13Z
---

# memory

[[calibration|calibration]]: Recorded burn calibration for pricing fan-outs, and the current
tranche state: re-arm RATIFIED on the node's OWN ledger (ADA05999 —
envelope ~$2,140 recorded total, ~$421 usable at last read; iter
cap raised to $130; retire-at-frontier terms unchanged); own-ledger
arithmetic governs, never the reset meter.

[[leads|leads]]: The scout's graded-lead ledger: every lead this scout has issued, one
row per lead, with its grade, lens-tag, death/refine conditions, and
parent consumption. REVIEW grades into it; PREPARE reconciles it
against merged state. Rows are never silently removed; marks beside a
grade are additive, never rewrites.

[[prepare_quality|prepare_quality]]: Standing record of PREPARE deltas-brief misses (load-bearing merged
deltas the brief failed to name), kept as canon-revision evidence for
the operator. Recurring misses are the signal; a single miss is noted
and worked around at PLAN.

[[state|state]]: The standing rules PREPARE's act (1) reads first — merge-order law
and the three ledger rules — with pointers to the pages that carry
the node's substance (leads, calibration, prepare_quality).

***

Three pages, one audience (future-this-node): grades and marks land
in leads, burn figures in calibration, brief-quality evidence in
prepare_quality. The shared record lives in the project wiki and the
math corpus, never here.
