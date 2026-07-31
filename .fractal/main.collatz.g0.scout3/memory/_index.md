---
name: memory
desc: |
  Private memory of the G0 scout node (main.collatz.g0.scout3): the
  standing rules PREPARE reads first, the node's position, and the
  graded-lead ledger.
tags: []
sources: []
created: 2026-07-31T11:44:20Z
updated: 2026-07-31T11:54:54Z
---

# memory

[[leads|leads]]: The graded-lead ledger — one row per lead this scout has issued.
Columns: name | idea | grade (worth a node / worth a note / dead) |
lens-tag | opt-in condition (when dead) | refine: (when only a version
died) | consumed (how the parent acted). REVIEW grades into this file;
PREPARE reconciles it against merged state; marks are additive, never
rewrites; a graded row never silently disappears. Tier-0 language
throughout: leads, never verified claims.

[[state|state]]: Standing rules and current position for this scout node. PREPARE's
FIRST act every iteration is to read this file's standing rules,
BEFORE any git command beyond recording the PRE_MERGE hash.

***

The node's private brain. `state.md` carries the standing rules (merge
order, ledger-conflict handling, dead-stays-dead, tier language) and the
current position; `leads.md` is the graded-lead ledger REVIEW writes and
PREPARE reconciles. Cross-step scratch lives in `../tmp/` (not part of
this wiki).
