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

***

The operator owns the running assignment and its descendants through final
integration. [[commissioning]] provides the launch path. The station provides
the work sequence; this guide explains the observations and interventions that
keep it useful. All population snapshots, messages, resource accounting, and
recovery notes stay private under [[runtime]]. An isolated
[[verification|surveyor]] follows its frozen read set, communication
restrictions, permitted hooks, and commissioned private handoff throughout;
generic intake, message reads, synchronization, and broad gates below do not
enlarge that permission.

## The ordinary operating chain

1. **Prepare and reconcile.** Read the current commission and allowed updates,
   inspect actual repository state, and recover interrupted work. Resolve stop
   directives, changed premises, or incompatible instructions before new work.
   Incorporate inspected authorized upstream commits using [[runtime]]'s private
   procedure; an upstream author may continue working after that revision.
   Frozen [[verification|surveyor]] inputs are an explicit exception to normal
   synchronization.
2. **Work against the question.** Keep the route and next mathematical move
   clear. Give delegated work a complete brief and an on-disk return. Continue a
   productive attack through its granted time; a change of step need not mean
   abandoning the approach.
3. **Read returns and challenge conclusions.** Inspect actual artifacts and
   their limitations. Station advice and challenge notes are internal research
   collaboration, with no tier effect. Integrate eligible child work before
   expanding beyond the capacity to assess it.
4. **Review, check, and commit.** Inspect the final product, reconcile its
   standing and explanatory prose, regenerate affected views, and run relevant
   mathematical evidence after the last changes. Invoke the authorized local
   `fractal commit "short lowercase summary"`; its lint hook runs
   `uv run --no-sync collatz gate --path . --lean-if-changed --strict` in the
   prepared target environment. This commit battery adds the Lean legs unless a
   valid receipt covers the prospective `lean/` inputs, so do not duplicate it
   immediately beforehand. Use the station's `test.sh` when validation is needed
   without a commit. Inspect the hook result and any rewrites; resolve failures
   and rerun checks affected by subsequent changes. `.pre-commit-config.yaml`
   excludes `.fractal/` from the formatting hooks, so a hook never rewrites a
   node's seed files (`NODE.md`, steps, `memory/`); a rewrite there is a
   configuration defect for the operator to repair, not a change for the node to
   accept or decline. A no-op creates no new revision. An authority denial
   requires a permitted partial handoff, never a different commit tool or bypass
   flag. An authorized gate failure calls for repair within scope. For a node
   whose commission does not allow Lean, the Lean leg is outside that scope: the
   node runs no `lake` or `lean` command, and when its commit hook fails that
   leg it reports the failure through the clarification route. Follow
   [[runtime]] before adoption into a public contribution. An isolated surveyor
   can instead complete its commissioned private handoff; the parent handles
   corpus integration and its gates.
5. **Continue or finish deliberately.** Renew only when the remaining question,
   observed progress, and resources justify it. Self-finish follows the checked
   deliverable and necessary child disposition. Ordinary iterations may retain
   active children; the parent/operator observes final runtime cleanup.

A parent composes a child's chain under [[commissioning]] and changes a deployed
chain only under [[templates]], retaining the inputs and outcomes that later
work needs. Prose updates within the existing mission can travel through
ordinary communication. Structural seed changes wait for a stopped boundary.

## Observation and resources

Observe after launch or resumption, at each completed iteration, before a new
delegation wave, on a material return or failure, and before integration or
closeout. For unattended work, a fifteen-minute liveness check is a starting
default: it catches a broken loop without interrupting each mathematical step.
An actively attended leaf can omit that periodic check; a different workload can
use a stated replacement. The operator arranges the actual monitor before
leaving work unattended. This guide does not schedule one. An unattended
campaign also runs the quick evidence set once a day in a fresh checkout of the
current `main`, a pass skipped only while a `lean` or `lake` process runs,
available memory is under the Lean threshold or the memory reading is
unparseable; [[captain]] "Each launch" states the pass, its receipts and what
the captain reports.

Read the target's status and its whole relevant descendant population:

```sh
fractal node status NODE
fractal node list NODE --all --json
fractal node list NODE --all --live --json
```

`list` excludes the target row; `--all` includes retired nodes. Run numbers are
tree-wide, and a node's row shows the spend of its latest run, not of the node's
lifetime; take each run's recorded end total into the campaign ledger when the
run ends. Compare the recorded and live views: `--live` can relabel crashed
nodes and omit worktrees that are gone. Include completed work and exit reasons
in a census. State any sampling, filters, truncation, or unread population. A
failed read is not an empty result.

At each observation, check scope, remaining time and money, pending returns,
process health, and directives. Before more work, retain enough resources for
the active commitments and their closeout. Continue from the authorized campaign
remainder, not a fresh-looking per-run balance. Fractal enforces per-run caps
only, so the parent keeps a private campaign ledger of every armed cap (initial
and each continuation), every availability and startup probe, and every recorded
actual: armed caps plus probe costs never exceed the campaign cap; before each
launch, compute the remainder and size the new cap inside it; when a run ends,
replace its armed cap with the recorded actual; and arm no new run once recorded
spend passes the launch-stop threshold set below the campaign cap. Ask the
operator to change scope or allocation only when the existing mandate does not
cover it.

A quiet long step within its timeout is not necessarily stalled; spend can land
late. Fractal prices a Codex step when it ends and checks the cap between steps
and at iteration boundaries, so the cost readings are stale while a Codex step
runs, a run that crosses its cap ends only after the step that crossed it, and
the overshoot is bounded by that step's cost. A Codex step that hits a transient
stream error inside its active turn, the `Reconnecting...` retry Codex writes on
the JSON stream, and then completes the turn and exits 0 is recovered and priced
normally, not booked as a failure; a `turn.failed` frame, an error outside the
active turn, a turn that never completes, or a non-zero exit still fails the
step unpriced. Inspect the loop's recorded process identity, actual artifacts,
and error output. Classify a process by its executable and its recorded process
group, never by a bare `pgrep -f` count: the pattern matches the checking
shell's own command line and any other session whose arguments contain the word.
Compare a Codex node's deployed configuration with its accepted pre-start
configuration under the
[stations README's project-trust rule](../stations/README.md), and investigate
any other drift under the commissioned operating boundary. A Codex node may
append the project-trust stanza keyed to the clone root (the Git main worktree
that owns the node's linked worktree) rather than to the worktree itself; the
comparison accounts for a clone-root key only when it is present. A node whose
reads are not fenced can open the installed Fractal source, for example to learn
how its steps are priced or what its commit stages; a commission that wants
reads kept inside the worktree says so. A failed step may be retrying or its
loop may be starting another iteration. Confirm that the loop ended before using
`start --continue`. Configured and served models are different facts: inspect
available session attribution before claiming which model did the work, and
disclose uncertainty.

## Step failure and recovery

A step fails when it reaches its ceiling, when its launch attempts are
exhausted, or when the served model does not match its pin. The recorded failure
reason names the fault: a step whose agent names an error on its own stream and
then exits non-zero reads `agent error (exit N)` with the stream detail and the
stderr tail behind it; a fractal-side stream-consumer failure reads
`stream error`; the two are attributed separately so the operator reads the real
fault, not a generic label. The substantive steps carry the template's
`work_timeout` ceiling and the other steps the node `--step-timeout`; the run
and iteration deadlines cap every step. Only a failed launch retries, per
`--step-retries` (default 1); a timeout is never retried. After a failure the
iteration's remaining steps do not run and are booked as not run, and the loop
force-saves the worktree with the failure reason and the missed steps in the
commit body. The next iteration starts from the checkpoint,
`$MEMORY_DIR/frontier.md`, and the notes left on disk. An exhausted pinned
Claude step has no same-iteration Astra fallback; the next iteration runs the
same chain again unless the parent changes it.

A force-save bypasses normal scope, lint, and hooks and preserves unvalidated
partial work. It is not a successful normal commit, it never counts as a
validated Lean run for `lint.sh`, and merely omitting a COMMIT instruction does
not disable this backstop. Pause and resume re-enter the interrupted step.
Repeated failures of one module call for a decision at a fully stopped boundary:
repair the route (binary, authentication, served model) or drop the module by
removing its step file under [[templates]], preserving partial artifacts before
continuation. CHALLENGE and RESOLVE remain selected together or both are
removed; removing the pair does not discharge an unresolved finding. The note
headers and the checkpoint tell a later reader whether a producer was excluded,
completed, or stopped partway; an old note is not this iteration's review, and
an unresolved finding survives the removal of the step that raised it.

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
change a completed step. Use lifecycle controls when a boundary must hold now. A
node's own clarification request travels the same route to the parent's inbox,
sent with
`fractal radio send --parent --subject <subject> --priority <0-10> <message>`,
and the node continues or stops with a stated limitation: a question put to an
interactive tool is answered by nothing in a headless run, and a stop leaves the
unfinished candidate to the loop's iteration-end automatic commit. The answer
reaches the node's inbox and is read at its next PREPARE; a directive that must
act sooner uses a lifecycle control.

For an ordinary node, these commands list all inbox metadata and read selected
messages; use the commissioned channels rather than assuming other feeds are
permitted:

```sh
fractal radio messages --all --json
fractal radio read MESSAGE_UUID
```

`read` marks a message read, not resolved. Revisit read requests still awaiting
action, and inspect their threads with `fractal radio thread MESSAGE_UUID`.
Reconcile each consequential request with the current commission: act, answer,
decline with reasons, or retain an explicit pending owner. When replies are
authorized, use `fractal radio reply MESSAGE_UUID "disposition and artifact"`.
Do not clear an obligation merely because it disappeared from the unread view.

Keep routine updates brief: what changed mathematically, the artifact to read,
what remains uncertain, and what decision or action is needed. Verify assertions
such as "committed" or "filed" against Git and the owning page. Definitions and
convention disputes are settled by the cited source, not a vote between reports.
The sealed [[verification|surveyor]] has its own communication restrictions.

A review-trigger notice arrives through the commissioned channel when a worker
finds that pivotal uncertainty newly threatens substantial wasted effort: a new
doubt about a premise its route depends on, an invalidated premise, a suspected
hole in an author-recorded proof, or a large jump in the work resting on an
unverified premise. The parent's owner step or the operator reads the notice
with the artifacts it names and decides one of three things: commission an
independent review under [[verification]] with a frozen subject, narrow or
redirect the child's route through the same channel, or decline with reasons and
let the work continue on the qualified provisional premise. Record the decision
privately and reply so the child can close the item; the child keeps working
meanwhile unless a lifecycle control stops it. A notice is not an audit, a stop,
or a tier change, and it is owed only when the case newly arises: no
per-iteration inventory and no routine justification for declining review. When
a premise actually changed, its owner updates the sketch or claim under the
corpus rules.

A parent's child ownership includes launch preflight, a complete census,
supervision, reading the result, and integration or an explicit disposition. A
parent may stop a running child within its authority, but this is discouraged:
the child's cap and step timeout already bound it, and a mid-flight stop returns
nothing; a stop is recorded with its reason and the discarded spend. Check that
a delegated probe actually ran. Fund synthesis as part of a survey; raw fan-out
output is not a reviewed recommendation. Integrate coherent, committed returns
at the next safe boundary using [[runtime]]'s private intake procedure, and
validate the assembled destination with a station's `validate.sh` (the full
battery) before completing a manual upstream intake or a child merge. Check the
exact offered revision, settled ownership, descendants, and tracked, untracked,
and relevant ignored residual work; prevent concurrent re-arm during intake. A
stopped child can have useful uncommitted files, and an active child's commits
are not a settled return. The loop's iteration-end automatic commit sweeps the
working tree onto the node branch without hooks, so a node that declines its own
`fractal commit` still leaves a frozen candidate on the branch; intake treats
such a candidate as unhooked and runs the battery before taking it. Keep
unresolved conflicts and residual work with an explicit owner. Coordinate shared
ledgers and index regeneration. A Git merge alone does not compose mathematical
interfaces.

A retained INTEGRATE provides an in-iteration intake window at `work_timeout`.
At its start, select only returns already settled and committed; never wait for
children or re-arm them to obtain a return. If none is eligible, write one
private checkpoint line and end. A probe can outrun the parent's main step, so
same-iteration intake needs the child's whole run, including its commit hook, to
settle before the INTEGRATE boundary; a return that settles later is taken in at
the next INTEGRATE boundary or a continuation's PREPARE, and the operator holds
it explicitly until then. Compose the selected mathematical and product
interfaces, reconcile assumptions and scope, and rerun affected checks or
invalidated production execution. A difficult unfinished composition remains
work to deliver, not an accepted merge. PREPARE may take in already-settled
committed returns under the same procedure; the main step consumes their
consequences. An ordinary Git merge of a child's branch imports its
`.fractal/<child>/` seed into the parent branch unless the merge removes it from
the index; on a private node branch this is expected and the intake receipt
records it, and the public squash under [[runtime]] strips it. Returns that
arrive after the final owner seat need a named parent or operator for subsequent
intake and validation.

For public adoption from an independent campaign repository, use [[runtime]]'s
procedure for the current corpus destination, including a descriptive public
commit summary and checks on any transferred squash.

## Pause, stop, resume, and continue

Fractal distinguishes these operations:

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
run and iteration deadlines. Continuation arms a new run and its cap. A run that
crosses its cap during the main step ends at the between-steps check after the
main step, so the iteration's later steps do not run. A bare `--continue` after
a budget-ended run is refused with the budget message; the continuation names
its new cap with `--max-cost`. `--continue --max-cost` also retunes the reserve:
a reserve at the default tenth of the old cap becomes a tenth of the new cap,
any other reserve carries over unchanged, and the launch commits the
configuration change on the node branch either way; check the effective reserve
after a continuation. Reconcile accrued campaign spend, useful partial files,
pending directives, and input changes before either operation. `--clean` on
continuation discards uncommitted project files; it is not a routine recovery
flag.

[[captain]] applies these controls to an unattended campaign: the budget-landing
forms, the explicit cap on every continuation, and the stop and kill rules.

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

The loop waits for children before the final step only when a finish signal is
already present at that boundary. A finish arriving during or after the final
step can cause a later cleanup wait without another integration seat. Do not
self-signal finish early to obtain this drain: finish also signals descendants.
For self-closeout, stop new commitments, arrange child settlement and intake,
check the deliverable, and complete its authorized commit or private handoff
before `fractal node finish --reason="delivered commissioned result"`.

At closeout, account for every useful return, preserve exact mathematical
inputs, and distinguish attempted, unexecuted, and still open work. Reconcile
titles, introductions, claim standing, and route gaps with the actual delivered
content. A new discovery can remain provisional; closeout does not trigger an
audit or grant a tier. An already commissioned but incomplete audit remains
explicitly incomplete.

COMMIT rechecks late returns and settles owned writers before final checks and
filing. It owns necessary filing and hook/merge repairs, while substantial
unfinished composition remains explicit and prevents a false finish. Late intake
invalidates its affected checks. Returns arriving afterward belong to the named
parent or operator, who inspects the ended run's status, exit reason, failed or
unrun steps, actual commits and files, and remaining descendants. Complete any
required intake and affected checks before accepting delivery. An iteration
limit can produce `completed` without a drain; a finish can be recorded as
`completed` with a failed final iteration. Neither certifies checked
integration.

Build tools can be reparented and outlive their step and node loop. A completed
status or exited supervisor alone does not prove that these writers have
finished; a terminal receipt must contain actual closure evidence to establish
that. Before freezing delivery, check known owned jobs and their task-private
node and temporary paths for live writers. Revalidate each recorded PID and
start time, using retained lineage and current parent, process group,
executable, and working directory as supporting ownership evidence. Reparenting
changes the parent, so an unchanged parent is not required. Stop only jobs
positively attributed to the run under existing lifecycle authority. Leave
uncertain ownership untouched; never clean up by process name or pattern.

`lean/scripts/gate.sh --clean` normally removes its temporary archive on shell
exit, but interruption can leave it behind. Processes can retain open handles
after a directory is removed; its presence or absence alone proves neither live
writers nor closure. An interrupted build remains incomplete regardless of its
log tail. Keep these observations private.

A surveyor's private delivery may finish before corpus adoption. A force-save is
not a successful normal commit; inspect what it preserved. Report-only work
stays inside its allowed private output boundary; a prohibition on all Git
writes needs verified runtime support. Do not delete a worktree until its
current contents have been inspected and all needed work retained.

For cold recovery, start with the current corpus and its evidence. To resume an
old process, also recover its private commission, boundaries, and allowances. If
those records are unavailable, the public corpus still supports new research
under the current instruction; it cannot invent the missing process state.
