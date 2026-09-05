---
name: runtime
desc: |
  Keep live commissions and node history private while preserving useful
  mathematics, exact evidence, and clean durable contributions.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-09-05T00:00:00Z
---

# runtime

The tracked `fractal/` directory contains reusable stations and guides. The
harness-managed `.fractal/` directories, node histories, and private scratch
contain a particular run. Public contributions contain knowledge a fresh
contributor can use without clearing old assignments or recovering private
state. [Corpus anatomy](../../wiki/anatomy.md) owns that boundary for the whole
repository.

## Private state and durable work

Keep actual commissions, filled values, permissions, budgets, allocations,
inboxes, queues, plans, process cursors, checkpoints, and run logs in ignored
`tmp/`, private harness storage, or outside the repository. The operator chooses
their layout and retention policy. Inert examples may explain a contract; they
must not purport to be live instructions.

Route useful knowledge to its durable home when it is understood:

| Material                                                              | Home                                                  |
| --------------------------------------------------------------------- | ----------------------------------------------------- |
| Precise claim, proof, refutation, or independent verification warrant | The owning claim in `collatz/theory/`.                |
| Proof route, useful experiment, gap, or failed approach               | Its topic in `collatz/research/`.                     |
| Literature exposition or an individually addressable source result    | `collatz/library/`.                                   |
| Harness-independent conventions and reusable tools                    | `wiki/`, `tools/`, or `scripts/`, according to scope. |
| Reusable Fractal behavior or operating guidance                       | `fractal/stations/` or its owning guide.              |

A provisional claim, open route, or precise failed attempt can be valuable. Its
mathematical qualifications survive integration. Retain necessary witnesses,
finite data, exact inputs, independent code, and warranted reports. A private
branch or scratch file cannot remain the only accessible copy of a retained
result's evidence. Cached "passed" output is not a replacement for the checker
and its inputs.

A verification record preserves the exact subject, reasoning, verdict,
limitations, relevant independence facts, and accepted grading. Remove routine
launch and accounting history without erasing that warrant or making an old
report appear to cover a later repair.
[Verification](../../wiki/verification.md) owns the record contract.

## Keep node histories local

Set the campaign root's `local` configuration before children start, verify it,
and check the child's resolved setting. A local parent forces its children
local. Without locality, the normal commit pipeline can push node history.
Private node commits are useful for continuity; do not bulk-push node refs or
include them in a public mirror. Publication of reviewed work remains a separate
action under the applicable instruction.

An independent campaign clone offers stronger separation than a linked worktree.
Linked worktrees share references, hooks, and Git administration, including
`.git/info/exclude`; changes there can affect concurrent work. Inspect
exclusions and hook behavior before operation instead of hand-editing
tool-managed state during a run.

An ignored values file does not make its contents absent from history. Rendered
missions and node `_template.toml` provenance can retain every resolved value,
including unused ones. Supply only data the worker needs and keep the resulting
node branch private. A path filter cannot detect sensitive run details hidden
inside an ordinary Markdown paragraph.

## Integrate a durable contribution

Use the [integration screen](../../wiki/integration_gate.md) against the actual
target and candidate before merging. Its [CLI contract](../../wiki/tools.md)
supplies ownership and ID inputs. For normal Fractal squash integration, add
`--exclude-prefix .fractal/` explicitly, paired with the merge operation that
actually restores that path on the target. An exclusion only changes the screen;
it does not remove files.

1. Inspect the candidate's effective content change and its ownership. Read the
   final mathematics and evidence, not only the worker's summary. Review
   ordinary prose for active instructions, budgets, and chronological logs.
2. Run the screen on resolved target and candidate revisions. Resolve source
   conflicts with the responsible authors; regenerate shared ledgers and index
   rows from the merged sources. If either input advances, screen again.
3. Integrate with the verified harness squash procedure, ordinarily
   `fractal node merge NODE`. Inspect the actual result, including runtime
   restoration, scope, deletions, and required evidence. A conflicted merge uses
   the installed `node merge --continue` procedure after reviewed resolution.
4. Reconcile claims, dependencies, route gaps, and verification standing in one
   consistent change. Regenerate generated views and run applicable repository
   gates. Describe only checks actually run on the resulting state.
5. Before any authorized publication, inspect the public branch's effective
   diff, history, and commit messages for private run material. Describe the
   durable change in the public commit message.

The normal Fractal merge squashes a contribution and restores target `.fractal/`
content; it leaves private node history off the target's ancestry. Verify the
installed behavior before relying on it, including any special metadata scope.
The filter preserves a contaminated target's existing records; it does not clean
the baseline. An ordinary Git merge can import private history even if a later
tree deletes those files. Destination squash cannot undo material already
published on a source branch or pull request.

## Preserve content before retirement

Reconstruction and rescue compare mathematical content, not surviving filenames.
Inventory embedded statements as well as claim folders. Every useful source
statement, proof, refutation, and required input needs a destination or an
explicit reason for omission. The presence of a source file does not imply its
content is unintegrated, and a renamed file does not prove that every clause
survived. Read the retained source and destination together.

Before history removal, preserve exact subjects and inputs whose old commit
objects may become unavailable. Before worktree removal, inspect its current
tracked and untracked contents. Verify retained evidence from the intended
public state without private paths, node refs, or cached verdicts. Do not erase
useful partial mathematics to make cleanup easier.

Exact process recovery may need private runtime state; continuation of the
mathematics must not. Retain or dispose of private records only under the
operator's retention policy and actual authority. A clean public corpus does not
require deleting another session's scratch or worktrees.
