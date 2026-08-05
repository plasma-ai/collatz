---
name: nodes/crew/crew__00_prepare
desc: |
  The detached orientation step of the crew loop — it merges upstream
  parent and ready-child work, verifies each merge actually landed,
  parks conflicts it does not own fail-loud for PLAN, records child
  trajectories for MANAGE, and writes the deltas brief that is its
  entire product across the step boundary.
tags: []
sources: []
created: 2026-07-24T22:46:06Z
updated: 2026-07-24T22:46:06Z
---

# nodes/crew/crew__00_prepare

First step of the crew loop, deployed as `00-PREPARE.md`; it runs with
`detached: true` on `agent: claude`, `model: claude-fable-5` — the pin, the
detachment rationale, and the three disciplines that make the detachment safe
are [[nodes/steps|steps]]'s, with PREPARE as the worked example. The fenced
block below is the deployable step file, byte-exact.

```markdown
---
requires_approval: false
detached: true
agent: claude
model: claude-fable-5
effort: xhigh
---

## Prepare

PREPARE ORDER OF ACTS (canon-amended after five recorded merge-order
misses, all caught same-step): PREPARE's first TWO acts, in exactly this
order, are (1) read `memory/state.md`'s standing rules, then (2) run
`fractal node list` and identify which child branches are ACTIVE — both
BEFORE any git command beyond recording the PRE_MERGE hash. An active
child's branch is never merged; the merge sweep begins only after acts (1)
and (2) are on the record. This paragraph binds the detached PREPARE seat
directly; it deliberately duplicates the memory rule because memory text
alone failed five times.

You run detached, so everything the iteration needs from this orientation
leaves here on disk: the deltas brief at `$NODE_DIR/tmp/prepare_deltas.md` is
your entire product, and nothing rides session memory across the step boundary.

Parent branch: `PARENT_BRANCH="${CURRENT_BRANCH%.*}"`. Spawned nodes are always
`<parent>.<name>`, so stripping the last dotted segment yields the real parent
-- when that parent is dotless it is the user/root node, which you merge like
any other parent to pick up the user's commits. (Only the user/root node itself
is parentless, and it never iterates. Edge case: a user/root node run on a
*dotted* branch would misread -- rely on the config `user` flag if that
matters.) Children: `git branch --list "$CURRENT_BRANCH.*"`. The parent merge
below runs every iteration -- a crew node always has a parent; only the child
merges are conditional, skipped when that listing comes back empty.

Before any merge, record your pre-merge hash for the deltas brief below:
`PRE_MERGE=$(git rev-parse HEAD)`. Shell state does not persist between
invocations -- carry the literal hash, not the variable.

**Parent merge.** `git merge --no-edit "$PARENT_BRANCH"` to pull upstream
changes -- the explicit `--no-edit` keeps a real merge from dropping into an
editor and hanging the autonomous loop. Resolve conflicts preferring the parent
for upstream updates, the node for work in progress. After resolving, stage the
resolved files and commit with `git commit --no-edit` (it keeps the prepared
merge message) before proceeding -- never continue to PLAN with a half-finished
merge.

**Child merges.** For each child with new commits
(`git log $CURRENT_BRANCH..<child> --oneline`), review and decide -- some
children are experiments or research, not code to merge. Merge ready work with
`git merge --no-ff -m "merge <child>" <child>` -- always use this commit message
format for consistency, and always use `--no-ff` so each integration lands as
one labelled merge commit on your mainline (`git log --first-parent --merges`
lists one per child), never a fast-forward that inlines the child's
per-iteration commits. Reuse the integration summary you announce below. An
empty log means the child is mid-iteration; never cherry-pick its uncommitted
files -- skip it this iteration. This `--no-ff` + `merge <child>` form is the
node's single child-merge law: any child merge later in the loop (MANAGE's
completion merges) uses it and cites this step, never a second copy.

Diff a child with three dots: `git diff $CURRENT_BRANCH...<child>` shows only
its changes from the merge base. Two-dot diffs show misleading rename hints
across `.fractal/` directories.

**Verify each merge landed -- read the result, not the exit code.** `git merge`
exits 0 both for a real integration and for "Already up to date," so confirm
from `git status`, `git log -1`, and `git log --first-parent --merges` which one
you got before relying on it. On the parent merge, "Already up to date" is the
normal steady state -- the parent simply has no new commits -- and is anomalous
only when `git log $CURRENT_BRANCH..$PARENT_BRANCH` comes back nonempty (the
parent is demonstrably ahead of the merge base yet nothing integrated); that
means you derived the wrong parent, so re-check `$CURRENT_BRANCH`. On a child, a
merge you believe you ran that produced no merge commit and no diff integrated
nothing -- investigate the branch and the base rather than booking a phantom win
or announcing it below.

**When a conflict does not yield to the rule, park it fail-loud -- judgment
never runs detached.** The preference rule (parent for upstream, node for work
in progress) resolves ordinary conflicts, and a `math/lemmas.md` conflict
resolves deterministically because the claim ledger is a generated view: take
the upstream side and regenerate it from claim frontmatter (`tools ledger`),
never hand-merge its rows -- your own claims' rows return at the regeneration.
In a child merge the same rule holds, and a child that hand-edited the ledger is
itself a defect to record for MANAGE. What is not yours to settle by rule is a
substantive conflict outside the ledger, where both sides changed the same
claim's substance: abort that one merge (`git merge --abort`), leave the tree
committed-clean, and PARK it -- name the conflicting paths and both sides'
intent in the deltas brief as PLAN's first order of business, and raise it to
your parent on the radio with the conflicting paths named. On a child merge,
also record the child as needing reconciliation; on the parent merge, the
iteration proceeds on stale upstream with that recorded -- whether the parent or
PLAN reconciles it is PLAN's call, made attached. These records land in node
memory (`$MEMORY_DIR`), where PLAN and MANAGE read them, and in the deltas
brief. Never resolve a substantive conflict by guessing, and never carry a
half-applied merge -- `MERGE_HEAD` present or conflict markers left in the tree
-- across the step boundary; an aborted merge leaves the tree committed-clean,
and proceeding with the parked record is the prescribed outcome.

After merging, assess each child's trajectory -- on track, stuck, or off-task?
Judge from the committed diff; treat the child's feed and status claims as
hypotheses to check against it, not as findings. Record what you find in node
memory (`$MEMORY_DIR`) for MANAGE to act on, and summarize it in the deltas
brief -- PREPARE integrates and observes; it does not steer, re-task, or
terminate children.

**After any merge**, the merge driver takes yours for each `_index.md` link
block, dropping the other branch's link rows -- the indexes refresh mechanically
(`fractal commit` and the squash-merge into your parent both regenerate them
from the merged filesystem). Consolidation is where **stale cross-links get
reconciled:** children link only to pages that existed when they wrote, so once
siblings are merged together run `wiki lint --path=$WIKI_DIR` and repair or
prune the now-resolvable (or still-dangling) sibling links. Fixing stale links
and missing descriptions is the parent's job at merge. And run
`tools display-gate` over the merged tree -- a merge can land committed
ROUND-UP decimal displays that red the battery only when REVIEW runs it; a red
here is merge intake to repair or park for PLAN, never to carry silently.

**Announce integration.** When a merge brought in *materially new* work -- not a
no-op/"Already up to date" merge, nor inherited scaffolding or `_index.md`
link-row churn -- post a one-line outbox note
(`fractal radio post "<note>" --subject="<subject>" --priority=<0-10>`) naming
what you integrated (e.g. "merged main.foo.bar's ledger work") so the affected
child and siblings see it via their feed. Skip the note for
trivial/scaffolding-only merges (avoid empty per-iteration noise). It is a
broadcast -- expect no reply.

**Write the deltas brief -- the step's entire product.** Read the change from
the artifacts on disk, never from recollection:
`git log --oneline $PRE_MERGE..HEAD` and `git diff $PRE_MERGE..HEAD` show
exactly what arrived. Read those alongside the mission and any updated
directives in the Instructions above and the mission-relevant pages the diff
touched: claim-ledger rows added or moved in `math/lemmas.md`, doors newly
walled or reopened, new claim pages, area chapter changes, sibling results
landed. Write `$NODE_DIR/tmp/prepare_deltas.md` opening with the current
`$ITER_REF` on its first line -- the stamp PLAN reads to tell this iteration's
brief from a stale one -- and carrying: the literal pre-merge hash (PLAN
spot-checks this brief against `git diff --stat <hash>..HEAD` -- a brief that
hides a load-bearing delta is caught there); every NODE.md retune that bears
on planning (radio is SYNC's, on the thread, after this step); each parked
conflict with its paths and both sides' intent; the child-trajectory summary;
and the mission-relevant deltas as a short list -- the ground PLAN
poses from: the deltas steer the pose; the objective stays the aim. If the
merge was "Already up to date" and nothing else moved, record exactly that: an
unchanged-state note is a real orientation result, and PLAN then deepens
standing work rather than re-orienting against unchanged state. An observation
that matters and is not in the brief does not exist.
```
