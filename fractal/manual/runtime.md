---
name: runtime
desc: |
  The boundary between reusable public work and private campaign
  records: local branches, scratch, evidence, integration, publication,
  and continuing research from a clean clone.
tags: []
sources: []
created: 2026-09-05T00:38:08Z
updated: 2026-09-05T00:38:08Z
---

# runtime

The tracked `fractal/` directory contains reusable templates and operating
guidance. The harness-managed `.fractal/` directories, node worktrees, and the
operator's scratch carry a particular run. Their similar names do not make their
publication rules the same.

**Main contains durable work that a fresh contributor can use immediately.** No
one should need to cancel a previous campaign's orders, clear its queue, reset
its budget, or recover an unfiled result before starting research with or
without Fractal.

## What stays private

Keep actual run inputs and records in ignored repository `tmp/`, harness-managed
private runtime, or outside the repository. The operator chooses a suitable
layout and retention policy; the manual prescribes no private directory tree.

- Launch instructions, filled mission values, task assignments, budgets, cap
  adjustments, contingent grants, and decision ledgers.
- Node memory, process cursors, plans, inboxes, radio receipts, heartbeat
  output, session transcripts, and run logs.
- Grading queues, intake receipts, drain tracking, spend reports, and process
  evaluation records.
- Disposable scripts, environments, intermediate calculations, and ordinary
  execution output.

The public tree contains reusable rules and inert example inputs, never a
commission already in force. Useful knowledge extracted from a run is edited
into its proper durable home under [[runbook|the durability procedure]].

## What must survive

A result is not a run log merely because a campaign found it. Retain precise
claims, useful failed attempts, counterexamples, mathematical dependencies,
re-runnable evidence, and independent verification warrants. The general
contract is `wiki/anatomy.md`, and it applies equally to work produced without
Fractal.

A retained verification record identifies the exact statement examined, the
scope and reasoning of the check, independence, verdict, limitations, and
supporting artifacts. The commissioned price, supervisor's queue position, radio
receipt, or transcript is not part of that mathematical warrant. Remove
administration without erasing the warrant or making an old audit appear to
cover a later repair.

Likewise, finite mathematical data needed by a proof or verifier is an input
worth preserving, even when originally generated during a run. A cached "passed"
result is no substitute for the checker and its inputs. Promote needed data
deliberately into the owning claim or research topic; no final claim may depend
on untracked scratch or a private node branch.

Timeless does not mean finished. An open conjecture, a precise repair awaiting
independent review, or a failed approach with a useful reopening condition can
be valuable durable content. Distinguish that mathematical incompleteness from
unintegrated corrections, stale worker assignments, and missing evidence.

## Local runtime commits

Private Fractal branches may commit node records for continuity. They can live
in the same local clone as main; a separate campaign clone is optional. An
independent clone gives a stronger publication boundary than a linked worktree,
which shares Git administration and references with its repository.

Set the campaign root to local mode and verify the effective setting before
spawning. Fractal normally attempts to push a node commit when the node is not
local; local behavior is inherited by children. Merely intending to push only
main is not enough. Inspect the installed harness's configuration and help
rather than assuming a remembered initialization flag applies to every node
kind. A pre-push backstop is additional protection, not the locality setting.

Do not publish node branches, bulk-push all branches, or include private refs in
a public mirror. Publishing reviewed main is an operator action under the
applicable instruction. Contributors may similarly prepare a clean contribution
branch for a pull request while retaining campaign branches locally.

An ignored values file is not by itself private from the node's history. The
harness records filled template values in node provenance and rendered mission
files, including values that a particular rendering may not visibly use. The
resulting node commits remain private under the same rule as node memory. Do not
use mission values as a place to put secrets a worker does not need.

## Integrating into main

The normal Fractal integration squashes a node's contribution and restores
`.fractal/` paths on the target to their prior contents. Private node history
stays on the node branch rather than becoming main's ancestry. This is a
path-based mechanism, not a classification of the prose a node wrote.

Check the installed harness's merge behavior before relying on it, including
special metadata scopes. The normal filter preserves whatever runtime records
the target already tracked; it does not clean a contaminated baseline. An
ordinary Git merge can also import private node history even if its final tree
later deletes those files.

For the Fractal path, use `wiki/integration_gate.md` with the explicit screen
option `--exclude-prefix .fractal/`, paired with the harness integration that
actually restores that path. Never assume an excluded path has been removed from
a candidate. Inspect the resulting tree and the effective content diff.

The review covers both paths and meaning:

- Runtime directories, logs, filled values, or private state must not enter
  main. Generated output should obey the owning evidence contract and ignore
  policy.
- Ordinary Markdown can still contain a run diary, active budget, or assignment.
  Check corpus and manual prose for those leaks as well as scanning filenames.
- The contribution preserves statements, proof and refutation content,
  verification standing, and every necessary evidence input. Do not solve a
  runtime leak by discarding mathematical work.
- The public commit message describes the durable change. Rewrite a default
  message that exposes node/run identifiers or operational chatter before
  publishing, under the repository's commit workflow.

When a leak is found in main, remove the operational material and repair the
template, filing instruction, or integration rule that admitted it. Re-run the
appropriate checks and inspect subsequent integrations for recurrence.

## Pull requests and publication

An external contributor may run Fractal locally in their fork's clone. Their
public contribution must satisfy the same boundary: a clean branch containing
the durable change, required warrants and inputs, and no private run records.
Squash merging at the destination cannot undo material already exposed in a
public source branch or pull request.

Review the branch's effective diff and its public history before publishing it.
Reject operational paths mechanically where possible, and review ordinary
content for runtime material. These checks complement the shared gates rather
than making Fractal a dependency of normal contribution.

Before replacing or discarding Git history, find verification inputs addressed
by old commits. Preserve the exact material and its warranted scope in a form
available to an ordinary fresh clone, then prove that the checks still run.
Never rewrite a historical audit to suggest it examined a different statement.
History cleanup is a publication action, not part of starting a research run.

## Continuity and recovery

A fresh public clone supports continuation of the mathematics from the durable
record. Exact resumption of an interrupted process may additionally require
private runtime state. These are different requirements: losing a process cursor
may cost recomputation, but must not lose the only proof, counterexample, or
usable verification artifact.

Retain private records for as long as recovery requires. At closeout, first
prove that all durable work has landed and verification runs without scratch.
Then follow the operator's retention policy and actual deletion authority.
Nothing here authorizes removing another session's worktrees, branches, or
scratch. A clone ready for new work does not need a prior run's private records
to be physically deleted; it needs the public record to stand independently.
