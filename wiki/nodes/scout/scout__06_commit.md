---
name: nodes/scout/scout__06_commit
desc: |
  The closing step of the scout loop — kill leftover compute, prove the
  graded ledger whole, commit it, post the one-line outbox liveness
  update, and radio the parent the graded top leads with whole-tranche
  budget arithmetic.
tags: []
sources: []
created: 2026-07-24T21:07:58Z
updated: 2026-07-24T21:07:58Z
---

# nodes/scout/scout__06_commit

Seventh and final step of the scout loop, deployed as `06-COMMIT.md`; it follows
05-REVIEW's lead-grading and closes the iteration before the loop's `--sleep`
re-fires 00-PREPARE. Runs attached on the claude agent pinned to claude-fable-5
— the closing gate, its pin fixed per [[nodes/steps|steps]]. The closing radio
note is where the tranche law surfaces to the parent, and the step posts the
one-line outbox liveness signal every iteration. The fenced block below is the
deployable step file, byte-exact; everything outside it is documentation. The
deployable step file is `nodes/scout/steps/06-COMMIT.md`, a surface of the scout
template fractal reads at the child's fork commit
([[nodes/node_types|node_types]], Deploying step files); this page is that
file's doctrine, and a change to the step lands in both in one commit.
