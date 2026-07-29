---
name: memory
desc: ...
tags: []
sources: []
created: 2026-07-29T14:04:19Z
updated: 2026-07-29T15:16:23Z
---

# memory

[[calibration|calibration]]: Recorded burn calibration for pricing fan-outs, and the terminal
tranche state: tranche exhausted inside its reserve window with the
graded-lead ledger terminal-clean.

[[leads|leads]]: The scout's graded-lead ledger: every lead this scout has issued, one
row per lead, with its grade, lens-tag, death/refine conditions, and
parent consumption. REVIEW grades into it; PREPARE reconciles it
against merged state. Rows are never silently removed; marks beside a
grade are additive, never rewrites.

***
