---
name: nodes/steward/steward__04_commit
desc: |
  The steward's commit-and-finish seat: compute killed, the profile's
  gates run, the audit-coverage and refuted-requirement finish gates
  held, the commit landed every iteration with the outbox liveness
  line, the finish never deferred.
tags: []
sources: []
created: 2026-07-25T01:15:33Z
updated: 2026-07-25T01:15:33Z
---

# nodes/steward/steward__04_commit

Fifth step of the steward loop, deployed as `04-COMMIT.md`. It kills stray
compute, runs the profile's `{{GATES}}` fill before the completion check, holds
the two finish gates — the audit entry covering the text as it stands (token
re-run AS RECORDED) and no refuted requirement — lands the commit every
iteration, posts the one-line outbox liveness signal, and finishes only in the
iteration that meets the requirements. The fenced block below is the deployable
step file, byte-exact — its slot line is replaced per
[[nodes/steward/steward__profiles|steward__profiles]] at seed time, and
everything else deploys verbatim. The deployable step file is
`steps/04-COMMIT.md` of each steward template — `nodes/steward_verify/`,
`nodes/steward_kernel/`, `nodes/steward_compute/`, `nodes/steward_general/` —
its profile fill baked in per template ([[nodes/node_types|node_types]],
Deploying step files); this page is that file's doctrine, and a change to the
step lands in every template and here in one commit.
