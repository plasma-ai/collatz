---
name: nodes/scout/scout__01_sync
desc: |
  The attached sync step of the scout loop — the thread's one radio
  contact per iteration, before planning: inbox read and answered,
  feed scanned, every planning-relevant directive held in-thread for
  PLAN. Sync mode is retired fleet-wide; this seat is its
  deterministic replacement.
tags: []
sources: []
created: 2026-07-25T01:15:33Z
updated: 2026-07-25T01:15:33Z
---

# nodes/scout/scout__01_sync

Second step of the scout loop, deployed as `01-SYNC.md`; it runs attached on
`agent: claude`, `model: claude-fable-5` — the thread's one radio contact per
iteration, the same seat the crew runs; the sync-mode retirement rationale is
[[nodes/crew/crew__01_sync|crew__01_sync]]'s. The scout's ad hoc overrides
arrive exactly here: a parent directive re-aiming the next survey is read on
this thread and PLAN consumes it directly. The fenced block below is the
deployable step file, byte-exact. The deployable step file is
`nodes/scout/steps/01-SYNC.md`, a surface of the scout template fractal reads at
the child's fork commit ([[nodes/node_types|node_types]], Deploying step files);
this page is that file's doctrine, and a change to the step lands in both in one
commit.
