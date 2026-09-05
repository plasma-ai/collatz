---
name: runbook
desc: |
  Operating at the fleet boundary: reading the population, pausing and
  resuming, draining, monitoring, integrating durable work, and closing
  a run without leaving operational state in the public corpus.
tags: []
sources: []
created: 2026-08-05T07:05:40Z
updated: 2026-09-05T00:38:08Z
---

# runbook

The captain owns decisions at the fleet boundary: planning, pricing, escalation,
pauses, recovery, and the final integration. [[doctrine|Doctrine]] explains the
method; [[commissioning|commissioning]] prepares a run; [[runtime|runtime]]
defines what stays private. The rules for driving a node at any depth belong to
[[nodes/node_authoring|node authoring]].

This is a reusable procedure, not a record of a running fleet. Actual mandates,
boundary snapshots, census output, decisions, and receipts live in private run
records. No particular scratch layout is required.

## Trusting the instruments

Read a tool's behavior from its installed implementation and help. Repository
tools have a checked contract in `wiki/tools.md`; external harness behavior can
change independently of this manual. Confirm the actual operation before using
it, especially for stopping, merging, restarting, or changing caps.

**Identity of a running tool is its path and its package's location, never its
version string.** Two installations can report the same version and run
different code. Assert provenance before trusting an instrument, after any
environment change, and again at closeout. For editable installs, record the
source checkout revision and dirty state privately as well as binary and import
paths. A shim resolving to another environment is a different instrument.

Validate every monitoring leg against a known-bad and a known-good case before
using its silence as evidence. A leg that has never fired correctly is untested,
whatever its output says. Tool defects with reusable workarounds belong in the
manual's appropriate guide; reusable unresolved workarounds belong in
[[canon_friction|canon friction]]. The occurrence, repair queue, and affected
nodes remain private run state.

## Reading a fleet

**A sweep reports only what it enumerated, and says what that was.** Include
finished nodes: they carry failures and spend that a live-only census misses.
Report coverage limits such as truncation, sampling, top-N selection, or omitted
retries. Quiet in an unexamined part of the population is not a finding.

A status is a claim about one node; the fleet's state combines all of them.
Cross-check the census against the worktrees, committed mathematical artifacts,
and live processes. A registry row alone never settles a fleet-scale question.

## The pause

Prefer suspension to termination when the work should resume. Before signaling,
record every affected lane's node, iteration, and seat in private run records.
That boundary controls the recovery order and pricing; write it while the fleet
can still be inspected.

A stop, finish, or kill aimed at a manager can reach its subtree, children
first. Confirm the installed harness's scope. A drain targets the individual
loop when leaves should finish independently, or deliberately accepts the
cascade with every affected boundary recorded. Never remove a dead leaf by
stopping its otherwise healthy manager.

When a significant operational defect cannot be readily repaired, bring the
fleet to port in an orderly way and repair while quiescent. Continuing to spawn
into a known broken environment magnifies the loss. Use the applicable mandate
to determine whether recovery is a resume or needs a new launch instruction.

## The resume

Read the applicable authorization and retained runtime context before deciding
what resumes. Existing authority remains applicable to its task; a pause does
not itself grant a new mission, cap, or launch wave.

1. **One lane proves the environment.** Bring up one lane and confirm real
   process activity and advancing work before committing the whole fleet to it.
   An infrastructure failure can masquerade as simultaneous research failure.
2. **Make cold repairs while quiescent.** Stand the proving lane down. Inspect
   dirty trees and interrupted merges; repair templates at their tracked source
   and propagate through the harness; re-arm breakers. Do not patch each
   deployed copy into a different private template.
3. **Restart in dependency order.** Leaves and verifiers first, then managers,
   then root. Put the applicable standing directives into each inbox before its
   restart, not afterward.
4. **Watch the first full iteration of every lane by hand.** Check work, scope,
   caps, and the eventual integration, not merely that a process appeared.

A resumed seat brings a plan written against an older world. Reconcile that plan
with intervening orders before it commissions anything. Re-pinning the inbox is
the captain's responsibility even when the harness also presents it.

A lane that reports itself finished immediately after resuming is investigated
before being booked as complete. A pause freezes work; it does not complete it.
Check the docket against the recorded boundary, actual artifacts, cap, and exit
reason. A bookkeeping label is not a completion proof.

## The drain

A drain is a controlled finish under a spawn freeze. Every lane takes work
already in flight to its filing and COMMIT boundary, then stops spawning. A
planned wave is not in flight: plans written before the freeze are re-read
against it, and unspawned children stay unspawned.

Useful unfinished mathematics is filed on its owning research or theory page
with the exact question, obstruction, or repair shape. Proposed worker dockets,
prices, schedules, and assignments stay in private run records. The two can link
in the private direction; the public mathematical page must stand alone.

After a freeze, inspect the census for zero new spawns at every manager. A new
spawn is a breach to stop and correct, not merely a status to record. A radioed
correction may reach a running node only at its next attached seat, so inspect
its next census to verify the effect. Sending a message is not delivery, and
delivery is not compliance.

Grade delivered verification work before shutting its producer down. Adopt
keeper evidence into the claim's verification home and preserve the exact
statement, verdict, independence, and warrant under `wiki/anatomy.md`. An
ungraded result may remain explicitly ungraded; it must not disappear with a
runtime notebook or acquire a tier through closeout pressure.

## The sponsor's desk

Pose judgment calls as numbered, self-contained decisions in plain English: one
italic sentence stating the question, enough context to choose, then lettered
alternatives with the recommendation first and its reason. Ask about goals and
consequential tradeoffs; settle routine implementation choices within the
authority already given.

Record the answer and its scope privately beside the question. This preserves
the decision for the next operator; it does not turn a missed clerical entry
into revocation of the sponsor's actual instructions.

An independent refutation-failed verdict on a claim the campaign turns on, or a
significant operational failure, can warrant an interruption under the run's
communication policy. A tier-0 candidate goes in the ordinary report with its
qualification intact. If the sponsor is already in session, report there. Follow
the agreed contact surface; this manual grants no authority to contact people or
publish anything externally.

## Where a result belongs

Route durable knowledge when it is understood, while its context is available:

| Material                                                                   | Durable home                                    |
| -------------------------------------------------------------------------- | ----------------------------------------------- |
| Precise mathematical statement, proof, refutation, or verification warrant | Its claim in `collatz/theory/`                  |
| Approach, useful failed attempt, obstruction, or exploratory experiment    | Its topic in `collatz/research/`                |
| Source exposition and individually addressable source results              | `collatz/library/`                              |
| Repository conventions independent of Fractal                              | `wiki/`                                         |
| Reusable Fractal procedure or design lesson                                | Its owning page in this manual                  |
| Template behavior                                                          | The authoritative source under `fractal/nodes/` |

Mandates, budgets, active orders, assignments, queues, receipts, and logs remain
private. They are not promoted to a committed helm. A useful lesson extracted
from a run states the procedure and its reason, without replaying the run.

Private scratch must not hold the only copy of mathematical work worth keeping.
Conversely, preserving a useful result does not require preserving its session
transcript. [[runtime|Runtime]] separates reproducible evidence from operational
records and explains the publication boundary.

## The heartbeat

Arm monitoring locally for the life of a run; the operating cadence is every
fifteen minutes. Its baseline records tool provenance and the initial private
population and resource picture. Each beat reports its actual coverage and
checks:

- Spend against every lane's cap, unowned nodes, and the exit reasons of every
  node finished since the previous beat.
- Three instant zero-cost failures at a node: treat this as the credit breaker,
  pause the fleet, and diagnose the account or service before restarting.
- Every integration onto the mainline for deletions, resurrected paths, and
  leaked runtime records; a clean harness diff does not replace content review.
- Both captain-facing mailboxes: the root node's inbox and the operator's own
  mailbox, using the same priority floor. Decisions and closeout signals can
  arrive in either. Children send breakthrough flags and fail-loud stops to the
  root, where the escalation watch can see them. Missing one mailbox makes the
  census incomplete.
- Every manager's completed but ungraded children. More than two is a width
  fault: steer the manager to grading before further spawning.
- Template drift on every active node; zero new spawns after a freeze; audit
  orders that would exceed the two-cycle ceiling; and deadlines for private
  directives and gated grants.
- Every resumed node's current inbox and the process behind every registry row
  still marked active.

At 80% of a lane's cap, decide privately to re-price within authority or wind
down. Avoid a succession of small tails. Managers also make subtree decisions at
the 50% and 75% points under their role's MANAGE procedure.

An active step row without a live process can be a torn seat. A flat spend row
can instead be an ordinary long seat whose cost has not yet landed. Check the
process and its timeout; a detached seat inside its allowance is not stalled
merely because the clock or spend has not moved. Set a stall threshold above the
attack-seat timeout. Remove a confirmed-dead seat at that seat's scope.

At the beat when a node becomes active, the operator checks deployed bytes
against the template, caps on disk, and fill values against the private mandate,
even if the spawner already did so. Before its first COMMIT and while it has
produced no work, a seed defect may be repaired by the operator through
reseeding or configuration, followed by the whole check again. The spawner does
not improvise a deployed patch. Once products exist or the first COMMIT has
landed, treat a defective seed as requiring a replacement node with the prior
products accounted for. Radio the spawner either way; a defect recurring three
times at one spawner requires a systemic repair before another spawn.

Every directive gets a private acceptance artifact and deadline. If the deadline
passes, verify delivery, restate the acceptance test, and escalate with a
revised deadline. The artifact closes the directive; a reply does not.

## Integration

Managers screen and integrate children with committed work at the next PREPARE,
every iteration; defer an active child whose current iteration is still in
flight under the merge law. At the root, the integration cadence is every two
days or on a tier-2 or breakthrough event, whichever comes first. The cadence
limits accumulated merge debt; it grants no new commit or publication authority.
Every integration still passes the same screen.

Follow `wiki/integration_gate.md` for the content screen and the manual's
[[runtime|runtime boundary]] for Fractal's squash behavior. Screen the actual
target and candidate, inspect the effective change, and repeat when either
advances. Fractal-specific screens explicitly supply
`--exclude-prefix .fractal/` only when the integration procedure will restore
that path on the target. An exclusion in a screen does not remove files.

Regenerate generated views from the integrated sources, resolve source conflicts
with their owners, and re-run the gates. Review ordinary documentation for
operational content as well as checking runtime paths. If run material reaches
main, remove it and fix the template or procedure that admitted it.

## The end of a run

A drain deadline is a tracking bar, not automatically a kill line. A lane doing
legitimate finish-and-file work is nudged with its last working iteration and
closeout obligation; let the useful work reach its closeout commit. Stop at the
deadline only when the lane has ceased producing or is breaching the drain.

After the drain, final integration, and budget reconciliation:

1. Run a final complete beat and act on every alert.
2. Check the working tree and gates; account for every useful mathematical
   artifact at its durable home and every reusable policy in its owning guide.
3. Leave each open mathematical thread understandable at its honest tier, with
   the obstruction or condition for continuing where relevant. Keep current
   allocations, worker queues, and progress reports private.
4. Prove the fresh-clone property with the repository's declared dependencies:
   verification does not read private scratch, runtime branches, or
   machine-local files. Preserve any required mathematical input before retiring
   runtime state.
5. Retain or dispose of private run records under the operator's retention
   policy and applicable authorization. Never delete another operator's scratch
   merely because the public tree no longer depends on it.

A run may end with open mathematics. It must not leave another contributor
needing to clean up its assignments, cancel its grants, or recover an unfiled
proof before beginning.

## Waking cold

For mathematical work, start with the root README, `wiki/anatomy.md`,
`collatz/lemmas.md`, and `collatz/research/frontiers.md`; inspect the owning
claims and their warrants before any summary of them. Re-run `tools gate --lean`
before treating a previous green report as current evidence.

For an existing campaign, also recover its private instructions and runtime
context. If those are unavailable, the public tree still supports fresh
research, but it cannot reconstruct the exact process cursor or a missing
mandate. [[commissioning|Commission a new run]] under the authority supplied for
that task rather than inventing the old one's state.

A compaction handoff is structured: role and constraints, applicable rulings and
their private locations, repository state, live boundaries, and remaining work
in order. It is a convenience for the next operator; the underlying artifacts
and original instructions remain authoritative.
