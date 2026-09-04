---
name: integration_gate
desc: |
  The mechanical screen a lane candidate passes before it reaches the
  integration branch: the seven checks, what BLOCK, FLAG and BASELINE
  mean, rehearsed-target-delta attribution across cross-merges, the verdicts
  the screen cannot reach, and the merge facts a reader needs before
  treating a BLOCK as a defect.
tags: []
sources: []
created: 2026-07-27T12:52:06Z
updated: 2026-07-27T12:52:06Z
---

# integration_gate

A lane candidate is screened before it merges. The screen is mechanical: it
decides path ownership, id discipline, custody, refuted standing, generated-view
freshness and lint cleanliness, and it decides nothing about whether the
mathematics inside an owned folder is true. Anything it cannot decide is named
here rather than left to be discovered at the merge.

The discipline is the same at every altitude. A lane manager merging its own
sub-children screens them exactly as the integration branch screens the lane.

## Integration cadence

Merge debt is a standing hazard, not a style choice: branches that ride unmerged
for days land under pressure, and the recorded merge casualties — stripped
estates, silently dropped deletions, losses only the audit caught — cluster
exactly at the big catch-up merges. The cadence is therefore ruled:

- **Managers integrate their children at every iteration boundary.** A child
  branch with new committed work is screened and merged at the parent's next
  PREPARE, never batched for a later catch-up; an active child mid-iteration is
  skipped by the merge law, not deferred by preference.
- **Root merge-ups run every two days, or at every tier-2 or breakthrough event,
  whichever comes first.** The event-triggered merge-up carries the breakthrough
  into the shared tree while its verification context is warm; the
  clock-triggered one keeps the debt small and the screens tractable.

Every merge at every altitude passes the screen below; the cadence changes how
often the screen runs, never what it checks.

## Screen-before-merge law

Screening precedes the merge and any publication of the resulting integration
state. A published state can be consumed immediately by descendant branches;
after that, resetting it would rewrite history another branch already
incorporated. A post-merge screen may diagnose an incident, but it cannot repair
this ordering error.

The screen records the resolved target and candidate hashes. Only those hashes
were screened. If either named ref advances before the merge, the candidate is
screened again.

Those hashes are also what any post-merge certification decides against.
Ancestry of a mutable ref is not merge identity: "the lane tip is an ancestor of
the integrated head" is monotone under history growth, can already be true
before the merge under test, stays true forever after, and flips with nothing
but the branch pointer moving — parameterizing the ref name does not revive it.
The certifying predicate is hash-anchored: the head under certification is a
two-parent merge whose parents are exactly the screened target and the screened
candidate, with the candidate strictly past any previously absorbed tip and new
to the target line. A ref-ancestry check is at most a convenience display, never
the certifying predicate.

## What is screened

The authoritative candidate delta is `target base..rehearsed merge tree`: the
screen materializes the target, rehearses the candidate merge without committing
it, writes the resulting index as a tree, and compares that tree to the target.
This is what the merge would actually add at screening time.

The distinction matters after a cross-merge. A branch-history delta
`merge-base(base, head)..head` can include sibling or integration changes that
the candidate once incorporated but that are already represented in the current
target through a different history. It remains useful as a provenance
diagnostic, but it is not an attribution ruling in that case. The rehearsed
target delta excludes those duplicate published bytes while retaining every
candidate-owned addition that survives into the prospective merge. A candidate
cannot hide such drift merely by wrapping it in a cross-merge.

Rename folding is disabled in either view, so a move presents both its source
and its destination: without that, a diff that moves a forbidden file into an
owned folder reports only the owned destination and passes. The authoritative
mode also prints every scope violation; a truncated diagnostic is never a
complete repair list.

- **C1 scope containment.** Every changed path lies in a surface the candidate's
  docket owns. Shared admissions are the generated claim ledger (screened by C5)
  and the shared wiki root. Paths under the node estate root are not screened at
  all: a lane's branch carries its own estate, the harness strips it at
  merge-up, and nothing under it reaches the mainline — the screen reports how
  many such paths it set aside.
- **C2 custody.** A card under another owner's custody is byte-untouched — its
  claim page and its generated ledger row both. The custodian itself is exempt,
  by name.
- **C3 id discipline.** Every claim id the delta introduces falls in the
  candidate's allocated block; no refuted or retired id is re-minted; no id
  collides with the merge base, the target base, or another block; a claim
  folder's name and its frontmatter id agree. A claim is recognised by the
  corpus frontmatter contract — its index page declares `id: L<n>` — so a lead,
  route or evidence path that merely wears a claim-shaped name is not misread as
  a mint.
- **C4 tier honesty.** Every tier increase — on a claim page or in a ledger row,
  including a fresh mint born above tier 0 — is flagged for judgment. Authorship
  cannot be detected mechanically, so the screen flags and a reader rules.
- **C5 generated-view freshness.** The candidate is merged in a disposable
  worktree, the claim ledger is regenerated with `tools ledger`, and the result
  is compared byte for byte against the merged tree's ledger (equivalently,
  `tools ledger --check` gates the worktree). Drift means the generated view was
  hand-edited or left stale.
- **C6 gate battery.** Wiki lint runs on every wiki root the delta touches — the
  math root always, the shared and helm roots whenever they are written — and
  the reference linter runs on the merged candidate. A `lean/` touch is flagged
  as requiring the Lean build and audit, which are too heavy to run per-merge
  and are never silently certified.
- **C7 refuted standing.** No refuted card loses its standing — not by a status
  flip, and not by deletion of the card.

## BLOCK, FLAG, BASELINE

**BLOCK** means the candidate does not merge as it stands. **FLAG** means the
candidate merges once a reader has ruled on a question the screen cannot answer;
a flag never blocks by itself. Both are reported for every check that raises
them — a candidate violating several checks is told about all of them at once,
not about the first.

**BASELINE** means the base itself fails the freshness or lint battery, so every
candidate would fail regardless of content. The screen runs those two checks
against the base alone before judging any candidate; when the base fails, the
verdict names the base's owner and the candidate is not evaluated. The merge is
still refused — the tree is not mergeable — but nothing is implied about the
candidate, and the repair belongs to whoever keeps the base. Without this, one
stale base blocks every lane at once and every lane manager hunts a fault that
is not theirs.

**A merge conflict confined to a generated view is neither a defect nor a lane's
fault.** The claim ledger is regenerated by every candidate that adds or changes
a row, so any two candidates that both mint a claim conflict *in the generated
view* even when their source edits are perfectly disjoint. The screen reports
this as a blocked candidate merge, because it cannot evaluate a tree it cannot
build. The resolution is mechanical — take either side of the generated file,
then regenerate — and it carries no implication about the work. Expect it on
every merge after the first.

**A branch-history BLOCK absent from the rehearsed target delta is not a lane
defect.** It records already-published bytes appearing through a second history.
The two reports are comparable only when they name the same resolved target and
candidate hashes. A BLOCK that survives in the rehearsed target delta is
candidate-owned and is never waived as cross-merge noise.

If the rehearsal itself conflicts, there is no target delta to attribute. The
screen blocks explicitly rather than falling back to branch history. Generated
views may be resolved by the mechanical recipe above; any other conflict
requires judgment before a new screen.

## What the screen cannot decide

- **Semantic fidelity.** Whether an edited proposition is true, whether a
  replacement preserves every scope fence, whether proof and statement match.
  Path ownership is not statement ownership.
- **Mathematical correctness inside an owned folder.** A candidate can write
  false mathematics under an admitted prefix and pass every check.
- **Entitlement to a promotion.** A tier increase is flagged, never judged. The
  screen cannot tell author from non-author, and cannot establish that an audit
  covered the whole statement.
- **Whether an edit inside an admitted claim folder is the mechanical repair the
  docket authorised or a substantive change it deferred.** Both look identical
  to a path check. The admission therefore carries its license class in the
  ruling record — the named mechanical edit class the docket authorised — and a
  merge whose diff touches an admitted path is read against that class before
  the verdict is consumed: path admission is entry, never license.
- **The content of the shared wiki root.** Every candidate is admitted to write
  it, including the pages that state the corpus law; its staleness is screened,
  but no check reads what those pages say.
- **A claim asserted without the frontmatter contract.** A claim-shaped folder
  whose index page declares no id is invisible to the id check by design. It is
  nonetheless caught — regeneration itself refuses a claim page with no id, and
  freshness, lint and the reference linter each name it independently — so the
  discipline holds by depth, not by the id check. The same is true of an id
  asserted only in a hand-appended ledger row: regeneration deletes the
  hand-appended row and freshness blocks the drift.
- **Deletion of a card that is not refuted.** No check names it. It is
  nonetheless caught, because a deleted card leaves a dangling generated link
  row that regeneration does not prune and lint refuses. That coverage is
  emergent rather than designed: it lasts as long as the wiki tooling keeps
  leaving the dead row behind.

## Running it

The screen's contract is this page; its runnable carrier is `tools screen` (the
[[tools]] page carries the invocation contract, the recorded-waiver mechanism
included: an `--admit CHECK:path --warrant '<text>'` pair prints a WAIVED
verdict line, so the screen's output is the complete decision record). The
screen takes the candidate's owner, a target base and a head. In its
merge-decision mode it prints the rehearsed tree identifier, one verdict line
per check and a final verdict; a non-zero exit means at least one block or a
failed baseline. It builds and destroys its own scratch worktrees — baseline and
candidate, the conflict path included — so it is safe to invoke per merge.
Reproduction is by re-run: the verdict lines are the product, and a committed
log carries no weight.

The revision the checks are run against is a second anchor beside the recorded
hashes, and it is a first-class parameter — defaulting to `HEAD` for the merge
ceremony, settable to a pinned hash for any later audit. Hard-wiring it to
`HEAD` re-imports the mutability the hashes removed: the verdict certifies only
while `HEAD` is the merge, and the next ordinary commit flips it to a refusal
naming a failure that did not occur. The rule generalizes: a certification whose
anchor is not itself pinned is a one-shot ceremony receipt, not re-runnable
evidence, and is never ordered re-run as if it were.
