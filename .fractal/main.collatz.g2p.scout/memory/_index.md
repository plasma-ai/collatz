---
name: memory
desc: |
  The G2' scout's private brain: the graded-lead ledger (leads) and the
  recorded burn/tranche calibration (calibration).
tags: []
sources: []
created: 2026-07-29T14:04:19Z
updated: 2026-07-30T22:37:39Z
---

# memory

[[calibration|calibration]]: Recorded burn calibration for pricing fan-outs, and the current
tranche state: re-armed mid-run to a $1000 cap (third re-arm,
config edit, no radio); the graded-lead ledger carried forward
terminal-clean.

[[leads|leads]]: The scout's graded-lead ledger: every lead this scout has issued, one
row per lead, with its grade, lens-tag, death/refine conditions, and
parent consumption. REVIEW grades into it; PREPARE reconciles it
against merged state. Rows are never silently removed; marks beside a
grade are additive, never rewrites.

[[prepare_quality|prepare_quality]]: Standing record of PREPARE deltas-brief misses (load-bearing merged
deltas the brief failed to name), kept as canon-revision evidence for
the operator. Recurring misses are the signal; a single miss is noted
and worked around at PLAN.

***
