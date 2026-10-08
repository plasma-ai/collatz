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

***

The tracked `campaign/` directory contains reusable stations and guides.
Harness-managed `.fractal/` directories contain both committable setup, seed,
and configuration artifacts and excluded mutable runtime state. Local node
history and private scratch describe a particular run. Public contributions
contain knowledge a fresh contributor can use without clearing old assignments
or recovering private state. [Corpus anatomy](../../docs/anatomy.md) owns that
boundary for the whole repository.

## Private state and durable work

Keep actual commissions, filled values, permissions, budgets, allocations,
inboxes, queues, plans, process cursors, checkpoints, and run logs in ignored
`tmp/`, private harness storage, or outside the repository. The operator chooses
their layout and retention policy. Inert examples may explain a contract; they
must not purport to be live instructions.

During authorized Fractal work, commit the inspected setup, seed, configuration,
and generated project-wiki scaffold (under `docs/`, Fractal's wiki folder) in
the campaign checkout under the organization's Fractal exception. Follow the
normal baseline and child-configuration commit procedure without seeking a
separate approval for those artifacts. This does not authorize ordinary project
commits, initialization for an unrelated task, or publication of private node
history.

The installed harness initially self-ignores the user node's seed directory. Use
`fractal track` in the authorized campaign checkout before its baseline commit,
and inspect what becomes trackable. Child seeds are trackable without that
opt-in. Preserve the harness-managed `info/exclude` block: it excludes
worktrees, databases, status and process markers, agent state, logs, and `tmp/`
without hiding `NODE.md`, `config.json`, `_template.toml`, steps, or scripts. Do
not blanket-ignore `.fractal/`, force-add runtime files, or treat an ignored
values file as protection for its rendered copies. Node-private material belongs
in an ignored path or outside the worktree. Inspect the actual installed
exclusions and committed paths; private seed values and continuity records stay
on local node branches and out of ordinary public corpus ancestry.

Route useful knowledge to its durable home when it is understood:

| Material                                                              | Home                                                  |
| --------------------------------------------------------------------- | ----------------------------------------------------- |
| Precise claim, proof, refutation, or independent verification warrant | The owning claim in `wiki/theory/`.                   |
| Proof route, useful experiment, gap, or failed approach               | Its topic in `wiki/research/`.                        |
| Literature exposition or an individually addressable source result    | `library/`.                                           |
| Harness-independent conventions and reusable tools                    | `docs/`, `tools/`, or `scripts/`, according to scope. |
| Reusable Fractal behavior or operating guidance                       | `campaign/stations/` or its owning guide.             |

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
[Verification](../../docs/verification.md) owns the record contract.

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

## Private upstream and child integration

Private node branches may retain ordinary Git ancestry. This procedure differs
from public squash adoption below; locality and actual integration authority
must cover the destination and incoming scope. Resolve the upstream relationship
from node configuration and provenance, including any configured `base`; do not
derive it solely by stripping a dotted branch name. Read permitted updates
before selecting a committed upstream revision. The upstream author need not
stop while the node incorporates that fixed revision.

Child intake additionally requires a settled child and its relevant descendants,
an inspected offered commit, and an owner preventing concurrent re-arm. Inspect
its actual worktree, including tracked, untracked, and relevant ignored files.
Account separately for useful residual work that the offered commit omits;
neither a stopped status nor a successful merge proves that it was retained.
Preserve such work for authorized reconciliation instead of copying an active
child's files into the destination. Frozen surveyors consume neither moving
upstream inputs nor child writeback while their review is open.

Work from the destination worktree with its writers coordinated. A destination
without its own `.venv` is prepared by the operator under [[commissioning]] with
`uv sync --group test --group lint --group type` from that root before merge
validation; a node's destination is its own worktree, which `setup.sh` prepared.
Do not copy another worktree's `.venv`. Prepare the matching compiled Lean cache
separately. Recover any interrupted Git operation first. Preserve owned dirty
work by an authorized checked commit or a recoverable private copy; verify its
contents and restore it deliberately. Never discard another author's changes.
Resolve the source ref to an immutable commit and inspect it before beginning.
Check relevant ignored files too: ordinary status output omits them, and
incoming tracked paths can overwrite them.

```sh
git rev-parse --verify 'INCOMING_REF^{commit}'
git rev-parse HEAD
git status --short --untracked-files=all
git log --oneline HEAD..INCOMING_SHA
git diff HEAD...INCOMING_SHA
```

Use the resolved SHA, not a ref that can advance during inspection. For an
authorized upstream intake, start an ordinary merge without committing it:

```sh
git merge --no-ff --no-commit INCOMING_SHA
```

For a settled child, use the same command with `-m "merge CHILD"` to label its
prepared merge message. Inspect the actual result. Already-up-to-date is a
normal no-op, and does not create a merge commit. For a pending merge:

1. Resolve each conflict from the mathematical statements, evidence, and edit
   ownership. Regenerate ledgers and wiki index rows from resolved sources;
   never choose one author's side indiscriminately. If resolution exceeds
   current authority or understanding, preserve needed work and run
   `git merge --abort`. Record the exact unresolved inputs and affected work
   privately; only independent work can proceed on the restored tree.
2. Inspect the whole proposed change against the authorized integration scope;
   ordinary Git will not enforce the node's scope for you. Stage reviewed
   resolutions with `git add -- RESOLVED_PATHS`. Regenerate the affected views,
   run relevant mathematical evidence, and run the station's `validate.sh`
   (`uv run --no-sync collatz gate --path . --lean --strict`, the full battery)
   before the merge commit, following [AGENTS](../../AGENTS.md). This special
   merge-completion operation pays its required checks at PREPARE or INTEGRATE,
   before later steps resume.
3. Complete it with `git commit --no-edit`, preserving the prepared merge
   message. Inspect hook output and rewrites, rerun affected checks, and verify
   `git status`, `git log -1`, and the actual merged content and parents. Leave
   no `MERGE_HEAD`, unmerged paths, or unresolved conflict markers across a step
   boundary. Reapply preserved work with the same care and check affected
   inputs.

This ordinary Git completion also handles an ancestry-only merge: the current
`fractal commit` can report no staged change while such a merge remains pending.
It is not a substitute for the terminal station's authorized normal
`fractal commit "short lowercase summary"`, whose lint hook runs the commit
battery once for that commit, with the Lean leg added unless a valid receipt
covers the prospective `lean/` tree. Do not bypass a scope or authority denial
with ordinary Git, `--ignore-scope`, or `--force`. Inspect what actually arrived
against the recorded pre-merge revision and compose its mathematical interfaces;
Git ancestry does not establish a proof.

## Integrate a durable contribution

Use the [integration screen](../../docs/integration_gate.md) against the actual
target and candidate before merging. Its [CLI contract](../../docs/tools.md)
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

3. Integrate with the verified harness squash procedure and an explicit
   destination validation script, replacing `STATION` with the child's station:

   ```sh
   fractal node merge NODE \
     --validate=campaign/stations/STATION/scripts/validate.sh
   ```

   Prepare the actual destination's own uv environment and compiled Lean cache
   under [[commissioning]] before this operation. The script runs
   `uv run --no-sync collatz gate --path . --lean --strict` with exactly the
   target root on `PYTHONPATH` and cleared project selectors under
   [[commissioning]], consuming its prepared `.venv` without syncing or fetching
   a missing cache in place. The seven stations' `validate.sh` files are
   identical, so any copy validates any child, and the node commit hook
   `lint.sh` is not the merge validator. The harness invokes the script after
   restoring runtime paths and refreshing its wiki views, before committing the
   actual assembled destination. Verify this installed interface before use; a
   plain squash runs no station script. The validator must pass without changing
   the staged tree or leaving tracked unstaged changes. Run relevant claim
   evidence separately.

4. Inspect the actual result, including runtime restoration, scope, deletions,
   and required evidence. If a conflict or failed validation requires repair,
   follow the command's diagnosis. A fresh failed squash restores the target;
   redo `git merge --squash CHILD_SHA` there, resolve the actual sources,
   reconcile claims and standing, regenerate affected views, and stage the
   inspected changes. Then finish with the same validation:

   ```sh
   fractal node merge NODE --continue \
     --validate=campaign/stations/STATION/scripts/validate.sh
   ```

   Keep the child at that inspected SHA. A failed continuation preserves the
   operator's resolution for further repair. Do not hand-roll runtime removal or
   bypass a failed check. Inspect commit-hook results and rerun checks affected
   by later rewrites. Describe only checks actually run on the resulting state.

5. Before any authorized publication, inspect the public branch's effective
   diff, history, and commit messages for private run material. Describe the
   durable change in the public commit message. The harness uses a generic
   `merge NODE` summary. An authorized operator supplies a descriptive summary
   when creating the corpus intake commit, or amends an owned, unpublished tip
   after confirming its tree is unchanged. Preserve the original and final
   revision pins privately; do not rewrite published history.

The normal Fractal merge squashes a contribution and restores target `.fractal/`
content; it leaves private node history off the target's ancestry. Verify the
installed behavior before relying on it, including any special metadata scope.
The filter preserves a contaminated target's existing records; it does not clean
the baseline. An ordinary Git merge can import private history even if a later
tree deletes those files. Destination squash cannot undo material already
published on a source branch or pull request.

The harness squash runs Git commit hooks; its explicit validation option above
supplies the additional repository battery before the commit. It may also
advance the child's merge base; a dirty child can cause that advance to be
skipped even though the target squash succeeded. Inspect notices and residual
files before declaring intake complete or retiring the child. The harness lock
serializes its squashes, not arbitrary Git writers. A final return arriving
after the last agent step still needs the parent/operator's post-run intake
under [[operations]].

### Transfer from an independent campaign repository

After the public squash passes the procedure above, prefer a fast-forward of its
inspected public-only history into the corpus. If corpus `main` has advanced so
that a fast-forward is impossible, an authorized operator may instead apply only
the reviewed public squash commit(s) with `git cherry-pick --no-commit` onto the
current destination. This transfers the accepted contribution without importing
raw node history. Coordinate writers and preserve unrelated work under the
private-intake precautions above; do not reset `main` or force-push to recover
the earlier base. This is not a bypass for scope or validation failures.

Screen the newly resolved target and candidate before integration. Inspect the
whole staged change against the destination's prior revision. Compare every
offered path's blob and file mode with the accepted contribution, confirm
intended deletions, and separately review intentional conflict resolutions and
regenerated views. Matching offered files is not whole-tree identity or
validation of the assembled destination. Before committing the transfer, run the
station's `validate.sh` on that destination and rerun mathematical evidence
affected by the composition. Inspect final content, history, and hook results.
Keep the launch-side squash hash, final destination hash, any accepted
differences, and the actual validation results in the private intake receipt.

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
