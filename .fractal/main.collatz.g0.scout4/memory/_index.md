---
name: memory
desc: |
  The G0 scout's private brain: the graded-lead ledger (leads) and
  the standing rules + telemetry page (state). PREPARE reads state
  first; REVIEW grades into leads; the next PLAN prices from state's
  telemetry.
tags: []
sources: []
created: 2026-07-31T23:45:26Z
updated: 2026-08-01T01:48:52Z
---

# memory

[[leads|leads]]: The graded-lead ledger — one row per lead this scout has issued; REVIEW grades into it, PREPARE reconciles it against merged state every iteration.

[[state|state]]: Standing rules and current working state for this scout node —
PREPARE reads the standing rules as its FIRST act every iteration;
telemetry here is what the next PLAN prices from.

***

Two pages: `state` (standing rules, telemetry, working state — read
first every PREPARE) and `leads` (the graded ledger, one row per lead,
additive with provenance). Route new durable facts by audience: only
future-me → here; any other node → the project wiki or the corpus.
