---
name: nodes/crew/crew__01_sync
desc: |
  The attached sync step of the crew loop — the thread's one radio
  contact per iteration, before planning: inbox read and answered,
  feed scanned, every planning-relevant directive held in-thread for
  PLAN. Sync mode is retired fleet-wide; this seat is its
  deterministic replacement.
tags: []
sources: []
created: 2026-07-25T01:15:33Z
updated: 2026-07-25T01:15:33Z
---

# nodes/crew/crew__01_sync

Second step of the crew loop, deployed as `01-SYNC.md`; it runs attached on
`agent: claude`, `model: claude-fable-5` — the thread's one radio contact per
iteration. It replaces sync mode: the mode ran a sync invocation before every
attached step at four times this cost, and it is retired fleet-wide — every node
runs `--no-sync`, and this seat is the deterministic replacement, one
thread-sync per iteration at the orientation boundary. The division of labor is
exact: the detached PREPARE never touches the inbox (a merge-bearing directive
read here acts through PLAN and MANAGE this iteration and reaches PREPARE's
choreography the next); this seat reads and answers; PLAN, next on this same
thread, consumes what was read without any file handoff. The fenced block below
is the deployable step file, byte-exact. The deployable step file is
`nodes/crew/steps/01-SYNC.md`, a surface of the crew template fractal reads at
the child's fork commit ([[nodes/node_types|node_types]], Deploying step files);
this page is that file's doctrine, and a change to the step lands in both in one
commit.
