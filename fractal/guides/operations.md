---
name: operations
desc: |
  Supervise useful work, receive directives and child returns, diagnose
  failures, pause or continue safely, and finish with an honest handoff.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-09-05T00:00:00Z
---

# operations

The operator owns the running assignment and its descendants through final
integration. [[commissioning]] provides the launch path. The station provides
the work sequence; this guide explains the observations and interventions that
keep it useful. All population snapshots, messages, resource accounting, and
recovery notes stay private under [[runtime]].

## The ordinary operating chain

1. **Prepare and reconcile.** Read the current commission and allowed updates,
   inspect actual repository state, and recover interrupted work. Resolve stop
   directives, changed premises, or incompatible instructions before new work.
   Frozen [[verification|surveyor]] inputs are an explicit exception to normal
   synchronization.
2. **Work against the question.** Keep the route and next mathematical move
   clear. Give detached work a complete brief and an on-disk return. Continue a
   productive attack through its granted time; a change of step need not mean
   abandoning the approach.
3. **Read returns and challenge conclusions.** Inspect actual artifacts and
   their limitations. Crew's default fresh challenge is internal research
   review, with no tier effect. Integrate completed child work before expanding
   beyond the capacity to assess it.
4. **Review, check, and commit.** Inspect the final product, reconcile its
   standing and explanatory prose, regenerate affected views, and run relevant
   mathematical evidence after the last changes. For an authorized Fractal
   commit, the committing lint hook supplies the required repository battery.
   Use the station's `test.sh` when validation is needed without a commit.
   Inspect the hook result and any rewrites; resolve failures and rerun checks
   affected by subsequent changes. Partial work has an honest partial handoff.
   Follow [[runtime]] before adoption into a public contribution. An isolated
   surveyor can instead complete its commissioned private handoff; the parent
   handles corpus integration and its gates.
5. **Continue or finish deliberately.** Renew only when the remaining question,
   observed progress, and resources justify it. A commit preserves bytes;
   finishing ends a run. Verify both when the assignment is complete.

A parent may prune a task's default chain under [[templates]], while retaining
the inputs and outcomes that later work needs. Prose updates within the existing
mission can travel through ordinary communication. Structural seed changes wait
for a stopped boundary.

## Observation and resources

Observe after launch or resumption, at each completed iteration, before a new
delegation wave, on a material return or failure, and before integration or
closeout. For unattended work, a fifteen-minute liveness check is a starting
default: it catches a broken loop without interrupting each mathematical step.
An actively attended leaf can omit that periodic check; a different workload can
use a stated replacement. The operator arranges the actual monitor before
leaving work unattended. This guide does not schedule one.

Read the target's status and its whole relevant descendant population:

```sh
fractal node status NODE
fractal node list NODE --all --json
fractal node list NODE --all --live --json
```

`list` excludes the target row; `--all` includes retired nodes. Compare the
recorded and live views: `--live` can relabel crashed nodes and omit worktrees
that are gone. Include completed work and exit reasons in a census. State any
sampling, filters, truncation, or unread population. A failed read is not an
empty result.

At each observation, check scope, remaining time and money, pending returns,
process health, and directives. Before more work, retain enough resources for
the active commitments and their closeout. Continue from the authorized campaign
remainder, not a fresh-looking per-run balance. Ask the operator to change scope
or allocation only when the existing mandate does not cover it.

A quiet long step within its timeout is not necessarily stalled; spend can land
late. Inspect the loop's recorded process identity, actual artifacts, and error
output. A failed step may be retrying or its loop may be starting another
iteration. Confirm that the loop ended before using `start --continue`.
Configured and served models are different facts: inspect available session
attribution before claiming which model did the work, and disclose uncertainty.

Repeated immediate failures with no work call for stopping new launches into the
affected environment and diagnosing the error. Do not infer a credit failure
from zero spend alone, or keep retrying an unchanged launch defect. Escalate a
shared infrastructure failure to the affected subtree's operator; a single
unhealthy leaf need not stop unrelated work.

## Communication and child intake

Send task changes through the commissioned contact route. Verify consequential
delivery in the recipient's view, then verify the requested behavior at its next
intake boundary. A send result proves neither delivery nor compliance. Refresh
the inbox before depending on current directives; reconcile a resumed plan
against messages received while it was paused. A correction cannot retroactively
change a completed step. Use lifecycle controls when a boundary must hold now.

Keep routine updates brief: what changed mathematically, the artifact to read,
what remains uncertain, and what decision or action is needed. Verify assertions
such as "committed" or "filed" against Git and the owning page. Definitions and
convention disputes are settled by the cited source, not a vote between reports.
The sealed [[verification|surveyor]] has its own communication restrictions.

A parent's child ownership includes launch preflight, a complete census,
supervision, reading the result, and integration or an explicit disposition.
Check that a delegated probe actually ran. Fund synthesis as part of a survey;
raw fan-out output is not a reviewed recommendation. Integrate coherent,
committed returns at the next safe boundary, keeping unresolved conflicts with
their responsible owner. Coordinate shared ledgers and index regeneration.

## Pause, stop, resume, and continue

The current Fractal interface distinguishes these operations:

| Command                                             | Effect                                                                         |
| --------------------------------------------------- | ------------------------------------------------------------------------------ |
| `fractal node pause NODE`                           | Abort in-flight agent invocations and park the subtree's runs for resumption.  |
| `fractal node resume NODE`                          | Resume the paused subtree, leaf first, within its existing runs and budgets.   |
| `fractal node stop NODE`                            | Signal the node and active descendants to stop after their current step.       |
| `fractal node finish NODE`                          | Signal the node and active descendants to stop after their current iteration.  |
| `fractal node kill NODE`                            | Immediately end the node and unsettled descendants.                            |
| `fractal node start NODE --continue --max-cost=CAP` | Start a further run on a stopped or exited node, with an explicitly sized cap. |

Check the installed help and target scope before signaling. A manager target can
affect its descendants. Record the actual work boundaries privately before
interruption when possible, and observe the returned state afterward. Prefer
pause when preserving the current run is the intent; a pause is not an OS-level
freeze of an agent process.

Resume retains the run budget and iteration count; it credits the paused span to
run and iteration deadlines. Continuation arms a new run and its cap. A
budget-ended run requires an explicit continuation cap. Reconcile accrued
campaign spend, useful partial files, pending directives, and input changes
before either operation. `--clean` on continuation discards uncommitted project
files; it is not a routine recovery flag.

Repair a broken environment before widening a restart. Verify real advancing
work on a small authorized assignment and watch the first complete iteration. Do
not bypass a paused ancestor's launch latch to stage a canary. For template
repairs, use the stopped-state procedure in [[templates]]; a paused run is not
that boundary. Investigate an immediate "finished" after resumption against the
commission and artifacts rather than counting it as completion.

## Drain and closeout

A drain stops new work while existing commitments reach a useful filing
boundary. Cancel unlaunched plans, collect running children, and verify that the
spawn freeze holds. For a stopped or exited node, the supported explicit drain
continuation is:

```sh
fractal node start NODE --continue --drain --max-cost=CAP
```

The drain run forbids spawns and re-arms. Do not mistake that command for a flag
that changes an already running process. For live work, send the closeout
directive and use the appropriate lifecycle boundary, checking its subtree
effects. Bound any already owned compute by remaining time. Before stopping a
process, confirm its recorded identity and exact worktree ownership; a shared
name prefix can match a sibling's job. A verifier must not inspect other process
command lines even for diagnosis.

At closeout, account for every useful return, preserve exact mathematical
inputs, and distinguish attempted, unexecuted, and still open work. Reconcile
titles, introductions, claim standing, and route gaps with the actual delivered
content. A new discovery can remain provisional; closeout does not trigger an
audit or grant a tier. An already commissioned but incomplete audit remains
explicitly incomplete.

Verify the final artifacts, required check results, and any hook rewrites, stop
owned background compute, and observe the ended run and any commissioned
closeout commit. A surveyor's private delivery may finish before the parent
adopts it into the corpus. A force commit or timeout can save partial bytes
while interrupting finish; inspect the finish record and ensure the loop is no
longer iterating. Do not delete a worktree until its current contents have been
inspected and all needed work retained.

For cold recovery, start with the current corpus and its evidence. To resume an
old process, also recover its private commission, boundaries, and allowances. If
those records are unavailable, the public corpus still supports new research
under the current instruction; it cannot invent the missing process state.
