---
name: nodes/crew/crew__08_commit
desc: |
  The final commit-and-finish step of the crew loop — it kills
  background compute, runs the completion check behind the campaign's
  three finish gates — stale-review, pinned-model, refuted-requirement —
  commits the iteration through fractal commit, and signals node finish
  only over the committed final text.
tags: []
sources: []
created: 2026-07-24T22:46:06Z
updated: 2026-07-24T22:46:06Z
---

# nodes/crew/crew__08_commit

Ninth and final step of the crew loop, deployed as `08-COMMIT.md`; it runs
attached after MANAGE (or directly after REVIEW on a leaf, whose seed carries no
MANAGE) and closes the iteration, pinned `agent: claude`,
`model: claude-fable-5` — the commit gate is a judgment seat on the cached
thread. It kills the node's background compute, runs the completion check behind
the campaign's three finish gates — the REVIEW covered the final text, on its
pinned model, and no requirement rests on a refuted claim — commits the
iteration with `fractal commit`, posts the one-line outbox liveness signal, and,
only when the gates clear and the commit has landed, signals
`fractal node finish`. The commit lands every iteration; finishing is the
conditional act layered on top. The deployable step file is
`fractal/nodes/crew/steps/08-COMMIT.md`, a surface of the crew template fractal
reads at the child's fork commit ([[nodes/node_types|node_types]], Deploying
step files); this page explains that file's purpose. Keep the source and the
relevant guide consistent when behavior changes.
