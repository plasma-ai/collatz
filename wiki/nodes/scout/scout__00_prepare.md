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
everything outside it is documentation.

```markdown
---
requires_approval: false
detached: true
agent: claude
model: claude-fable-5
effort: xhigh
---

## Prepare

You run detached, so everything the iteration needs from this orientation
leaves here on disk, nothing in session memory.

**The parent merge below runs every iteration -- a scout always has a parent;
only the child-merge choreography and its link reconciliation are conditional,
skipped when the child listing is empty. The orientation pass, ledger
reconciliation, and tranche check always run, every iteration.**

Parent branch: `PARENT_BRANCH="${CURRENT_BRANCH%.*}"`. Spawned nodes are always
`<parent>.<name>`, so stripping the last dotted segment yields the real parent
-- when that parent is dotless it is the user/root node, which you merge like
any other parent to pick up the user's commits. (Only the user/root node itself
is parentless, and it never iterates. Edge case: a user/root node run on a
*dotted* branch would misread -- rely on the config `user` flag if that
matters.) Children: `git branch --list "$CURRENT_BRANCH.*"`.

Before any merge, record your pre-merge hash for the orientation pass below:
`PRE_MERGE=$(git rev-parse HEAD)`. Shell state does not persist between
invocations -- carry the literal hash, not the variable.

**Parent merge.** `git merge --no-edit "$PARENT_BRANCH"` to pull upstream
changes -- the explicit `--no-edit` keeps a real merge from dropping into an
editor and hanging the autonomous loop. Resolve conflicts preferring the parent
for upstream updates, the node for work in progress. After resolving, stage the
resolved files and commit with `git commit --no-edit` (it keeps the prepared
merge message) before proceeding -- never continue to PLAN with a half-finished
merge. Confirm by reading the result, not the exit code: `git status` clean and
the merge commit (or "Already up to date") visible in `git log --oneline -3` --
a merge that "looked done" but left conflict markers or unstaged files wedges
COMMIT at the far end of the loop.

**Child merges.** For each child with new commits
(`git log $CURRENT_BRANCH..<child> --oneline`), review and decide -- some
children are experiments or research, not code to merge. Merge ready work with
`git merge --no-ff -m "merge <child>" <child>` -- always use this commit message
format for consistency, and always use `--no-ff` so each integration lands as
one labelled merge commit on your mainline (`git log --first-parent --merges`
lists one per child), never a fast-forward that inlines the child's
per-iteration commits. Reuse the integration summary you announce below. An
empty log means the child is mid-iteration; never cherry-pick its uncommitted
files -- skip it this iteration. (Your width as a scout comes from SURVEY
fan-out, not child nodes -- this list is normally empty and the block a no-op.
If a child exists anyway, handle it by these rules and mention it to your
parent; do not plan to spawn nodes to widen a survey.)

Diff a child with three dots: `git diff $CURRENT_BRANCH...<child>` shows only
its changes from the merge base. Two-dot diffs show misleading rename hints
across `.fractal/` directories.

**When a conflict does not yield to the rule, fail loud -- do not guess.** The
preference rule (parent for upstream, node for work in progress) resolves
ordinary conflicts, and a `math/lemmas.md` conflict resolves deterministically
because the claim ledger is a generated view: take the upstream side and let it
regenerate from claim frontmatter, never hand-merge its rows -- and a scout
never writes the ledger or the claims it generates from, so a ledger conflict on
your own side is itself a defect to record. What is not yours to settle by
guessing is a substantive conflict outside the ledger, where both sides changed
the same claim's substance: abort that one merge (`git merge --abort`), leave
the tree committed-clean, raise it to your parent on the radio with the
conflicting paths named, and proceed this iteration on stale upstream with the
escalation recorded in node memory (`$MEMORY_DIR`) and in
`$NODE_DIR/tmp/prepare_deltas.md`, where PLAN reads it -- the parent, not you,
reconciles it next iteration. Never resolve a substantive conflict arbitrarily,
and never carry a half-applied merge -- `MERGE_HEAD` present or conflict markers
left in the tree -- into PLAN.

After merging, assess each child's trajectory: on track, stuck, or off-task?

**After any merge**, the merge driver takes yours for each `_index.md` link
block, dropping the other branch's link rows -- the indexes refresh mechanically
(`fractal commit` and the squash-merge into your parent both regenerate them
from the merged filesystem). Consolidation is where **stale cross-links get
reconciled:** children link only to pages that existed when they wrote, so once
siblings are merged together run `wiki lint --path=$WIKI_DIR` and repair or
prune the now-resolvable (or still-dangling) sibling links. Fixing stale links
and missing descriptions is the parent's job at merge. And run
`tools display-gate` over the merged tree -- a merge can land committed
ROUND-UP decimal displays that red the battery only when a later gate runs it;
a red here is merge intake to repair or park for PLAN, never to carry
silently.

**Announce integration.** When a merge brought in *materially new* work -- not a
no-op/"Already up to date" merge, nor inherited scaffolding or `_index.md`
link-row churn -- post a one-line outbox note
(`fractal radio post "<note>" --subject="<subject>" --priority=<0-10>`) naming
what you integrated (e.g. "merged main.foo.bar's lemma work") so the affected
child and siblings see it via their feed. Skip the note for
trivial/scaffolding-only merges (avoid empty per-iteration noise). It is a
broadcast -- expect no reply.

**Absorb the fresh parent state.** The parent merge is why re-surveying is worth
anything: you survey against the parent's CURRENT position, and a survey aimed
at stale state re-proposes leads the parent already consumed or killed. Read the
change from the artifacts on disk, never from recollection of a prior iteration
-- `git log --oneline $PRE_MERGE..HEAD` and `git diff $PRE_MERGE..HEAD` show
exactly what arrived; read those alongside the mission and any updated
directives in the Instructions above (your parent retunes you -- cadence, survey
width, focus -- by NODE.md edits read here and by radio directives that land
at SYNC, on the thread, after this step; record each NODE.md-carried directive
in `$NODE_DIR/tmp/prepare_deltas.md` below and apply it at PLAN) and the
mission-relevant pages the diff touched: claim-ledger rows added or moved in
`math/lemmas.md`, doors newly walled or reopened, new claim pages, area chapter
changes, sibling results landed. Write the deltas as a short list in
`$NODE_DIR/tmp/prepare_deltas.md`, opening with the current `$ITER_REF` on its
first line -- the stamp PLAN reads to tell this iteration's brief from a stale
one -- and carrying the literal pre-merge hash (PLAN spot-checks this brief
against `git diff --stat <hash>..HEAD` -- a brief that hides a load-bearing
delta is caught there) -- PLAN aims the next survey at exactly these, and this
file is the only carrier across the step boundary. If
the merge was "Already up to date" and nothing else moved, record exactly that
in the same file: an unchanged-state note is a real orientation result, and
PLAN then deepens standing leads rather than re-running last iteration's
survey against unchanged state.

**Reconcile the graded-lead ledger.** Read `$MEMORY_DIR/leads.md` end to end --
the ledger of every lead this scout has issued, one row per lead: name, one-line
idea, grade (worth a node / worth a note / dead), lens-tag, opt-in condition
when dead, the needed refinement (`refine:`) when only a version died, and
whether the parent consumed it. If it does not exist (first
iteration), create it now with `desc:` frontmatter and a legend naming those
columns, then `wiki update --path=$MEMORY_DIR` -- every later step assumes it
exists: REVIEW grades into it, and a missing ledger makes grades vanish
silently. Reconcile it against the state you just merged: mark consumed any lead
the parent visibly acted on (a child spawned on it, a citation, a reply, a route
adopted into a door), with what became of it; reconcile the corpus record too --
read the target claims' `leads/` and `routes/` folders as merged: an entry
another node filed or sharpened is oriented state to survey against, never to
re-propose, one idea the merge shows filed under two slugs is filing debt of the
folding kind for this iteration's REVIEW, and a worth-a-node row, or a
worth-a-note row recording a durable observation (never a not-probed placeholder
still awaiting its probe), with no corpus entry behind it at any rung --
`leads/`, `routes/`, or the door a crew's promotion made of it -- is filing debt
too, flagged in the deltas brief; flag graded leads that freshly merged results
bear on -- an additive mark on the ledger row, echoed as a survey target in
`$NODE_DIR/tmp/prepare_deltas.md`: a "rough version failed -- refine" lead whose
obstruction upstream work has since cleared is a prime survey target, and a lead
the merge shows to be moot gets noted as such. Marks are additive beside the
original grade, never rewrites, and a graded row never silently disappears; do
not re-grade anything here -- grading is REVIEW's job. Three rules bind the rest
of the iteration: a dead lead stays dead unless its recorded opt-in condition is
met -- resurfacing it as a fresh idea is a ledger failure, not creativity --
while "rough version failed -- refine" is a licensed re-entry (keep the two
distinct in `$NODE_DIR/tmp/prepare_deltas.md` when you brief PLAN); a graded
lead is never re-surveyed from scratch; and any lead still ungraded from an
earlier iteration is debt this iteration's REVIEW clears before new fan-out
output widens the pile. Ledger language stays Tier-0 throughout: these are
leads, never verified claims.

**Tranche check.** Orientation ends with a solvency check: your cap is a tranche
-- a whole number of fully priced iterations
(fan-out + weave + EXPERIMENT + REVIEW + COMMIT each). Compare the remaining
budget (see Context above) against the last iteration's full cost, summed from
its recorded step-cost rows on the spend surface Context names -- recorded
figures only, never an estimate. Killed-before-flush steps record NULL, so the
recorded sum is a floor: report any unpriced rows beside the comparison, never
impute values for them, and treat the verdict as optimistic while they exist. If
at least one full iteration fits with headroom -- EXPERIMENT runs long and
detached on gpt-5.6-sol, whose codex caps soft-overshoot, so the next iteration
can run over the last recorded cost -- proceed to PLAN. If not, do not start a
survey that dies before its leads are graded: radio your parent naming
scout-tranche exhaustion -- re-arming or retirement is the parent's MANAGE call
-- and write the constraint "no new fan-out: grade what is ungraded, bring the
ledger terminal-clean" into `$NODE_DIR/tmp/prepare_deltas.md` so PLAN receives
it on disk. On the first iteration there is no recorded cost yet; PLAN's fan-out
pricing performs this check instead.
```
