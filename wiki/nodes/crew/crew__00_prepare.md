---
name: nodes/crew/crew__00_prepare
desc: |
  The detached orientation step of the crew loop — it merges upstream
  parent and ready-child work, verifies each merge actually landed,
  parks conflicts it does not own fail-loud for PLAN, records child
  trajectories for MANAGE, and writes the deltas brief that is its
  entire product across the step boundary.
tags: []
sources: []
created: 2026-07-24T22:46:06Z
updated: 2026-07-24T22:46:06Z
---

# nodes/crew/crew__00_prepare

First step of the crew loop, deployed as `00-PREPARE.md`; it runs with
`detached: true` on `agent: claude`, `model: claude-fable-5` — the pin, the
detachment rationale, and the three disciplines that make the detachment safe
are [[nodes/steps|steps]]'s, with PREPARE as the worked example. The fenced
block below is the deployable step file, byte-exact. The deployable step file is
`nodes/crew/steps/00-PREPARE.md`, a surface of the crew template fractal reads
at the child's fork commit ([[nodes/node_types|node_types]], Deploying step
files); this page is that file's doctrine, and a change to the step lands in
both in one commit.
