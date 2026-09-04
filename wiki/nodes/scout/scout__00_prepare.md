---
name: nodes/scout/scout__00_prepare
desc: |
  The orientation step of the scout loop — merge the parent branch,
  absorb the fresh upstream state into an on-disk deltas file, reconcile
  the graded-lead ledger (memory and the corpus approach folders), and
  check tranche solvency before any new survey is planned.
tags: []
sources: []
created: 2026-07-24T21:07:58Z
updated: 2026-07-24T21:07:58Z
---

# nodes/scout/scout__00_prepare

First step of the scout loop, deployed as `00-PREPARE.md`; it runs with
`detached: true` on `agent: claude`, `model: claude-fable-5` — orientation is a
long careful read-and-reconcile, run detached to keep the attached session's
context for the leads, and the pin is fixed per [[nodes/steps|steps]]. It opens
each iteration and feeds 02-PLAN, which prices the survey fan-out from what this
step writes to disk. Beyond the stock merge choreography, it hands PLAN every
NODE.md-carried directive via `$NODE_DIR/tmp/prepare_deltas.md` (radio retunes
are SYNC's, on the thread), reconciles the scout's graded-lead ledger, and ends
with a whole-tranche solvency check — the scout's cap is a whole number of fully
priced iterations, and no survey may start that cannot be carried through
grading. The fenced block below is the deployable step file, byte-exact;
everything outside it is documentation. The deployable step file is
`nodes/scout/steps/00-PREPARE.md`, a surface of the scout template fractal reads
at the child's fork commit ([[nodes/node_types|node_types]], Deploying step
files); this page is that file's doctrine, and a change to the step lands in
both in one commit.
