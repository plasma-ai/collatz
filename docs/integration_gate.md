---
name: integration_gate
desc: |
  The optional mechanical screen for coordinated contributions:
  the seven checks, what BLOCK, FLAG and BASELINE
  mean, rehearsed-target-delta attribution across cross-merges, the verdicts
  the screen cannot reach, and the merge facts a reader needs before
  treating a BLOCK as a defect.
tags: []
sources: []
created: 2026-07-27T12:52:06Z
updated: 2026-11-26T03:05:47Z
---

# integration_gate

***

`collatz screen` is an optional aid for integrating coordinated contributions
with assigned scopes, claim-ID blocks, or custody constraints. It checks those
constraints, refuted standing, generated-view freshness, and lint cleanliness;
it does not decide whether the mathematics is true. Ordinary research does not
need an ownership docket or a screen verdict before it can proceed.

The required repository battery in [AGENTS.md](../AGENTS.md) still applies
before committing contributions, including the complete Lean gate (build, axiom
audit, self-test stamp, and kernel replay) when required. Using the screen does
not replace those checks, and passing a mechanical check does not establish an
independent mathematical verification tier.

The same screen can review a contributor branch or a coordinated set of parallel
changes. Ownership prefixes, allocated claim ids, and any custody constraints
are inputs to the review; using the screen does not require an agent harness.
Integrate small, reviewed changes regularly so that conflicts remain tractable.
Keep screen transcripts in ignored scratch; the accepted code, mathematics, and
verification warrants are the durable result.

## When a workflow relies on the screen

Run the screen before the merge whose safety it is being used to assess. A
published state can be consumed immediately by descendant branches; resetting it
would rewrite history another branch already incorporated. A post-merge screen
can diagnose a problem, but cannot make an earlier decision depend on checks
that had not yet run.

The screen records the resolved target and candidate hashes. Only those hashes
were screened. If either named ref advances before the merge, the candidate is
screened again.

Those hashes are also what any post-merge certification decides against.
Ancestry of a mutable ref is not merge identity: "the candidate tip is an
ancestor of the integrated head" is monotone under history growth, can already
be true before the merge under test, stays true forever after, and flips with
nothing but the branch pointer moving — parameterizing the ref name does not
revive it. Certification must identify the exact screened inputs and the
resulting tree. For a conventional two-parent merge, check that its parents are
exactly the screened target and candidate. For a squash integration, compare the
result against the rehearsed tree, including any explicitly reviewed exclusions.
A ref-ancestry display alone certifies neither case. Keep operational receipts
private; a mathematical verification record preserves the exact audited subject
and substantive judgment under [[verification]].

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
owned folder reports only the owned destination and passes. A claim folder moved
within the delta keeps its id, so C3, C4 and C7 pair its deleted and added index
pages by that id and judge the move as an edit of the card, not as a mint and a
deletion. The authoritative mode also prints every scope violation; a truncated
diagnostic is never a complete repair list.

- **C1 scope containment.** Every changed path lies in a surface the candidate's
  scope owns. Shared admissions are the generated claim views, `lemmas.md` and
  `standing.md` (screened by C5), and the shared conventions root `docs/`.
  Explicit `--exclude-prefix` inputs remove named private bookkeeping paths from
  scope attribution. There are no default runtime exclusions. An exclusion is
  not a publication filter: review the resulting contribution to ensure excluded
  private material is absent.
- **C2 custody.** A card under another owner's custody is byte-untouched — its
  claim page and its generated ledger row both. The custodian itself is exempt,
  by name.
- **C3 id discipline.** Every fresh claim id the delta introduces falls in the
  supplied allocation block, and its folder name and frontmatter id agree. C3
  checks the added path against the target and merge base; C5's generated views
  reject duplicate IDs in the rehearsed tree. These checks do not prove that the
  allocation is unused across history or disjoint from another unpublished
  block. Maintainers must establish that separately before assigning a block.
  The ID of a refuted card, or of any card no longer in the tree, must never be
  reused, even though the screen cannot see a card that is gone. A claim is
  recognized by the corpus frontmatter contract — its index page declares
  `id: L<n>` — so a lead, route or evidence path that merely wears a
  claim-shaped name is not misread as a mint.
- **C4 tier honesty.** Every tier increase — on a claim page or in a ledger row,
  including a fresh mint born above tier 0 — is flagged for judgment. Authorship
  cannot be detected mechanically, so the screen flags and a reader rules.
- **C5 generated-view freshness.** The candidate is merged in a disposable
  worktree, both generated claim views are regenerated with `collatz ledger`,
  and each result is compared byte for byte against the merged tree's copy
  (equivalently, `collatz ledger --check` gates the worktree). Drift means a
  generated view was hand-edited or left stale.
- **C6 gate battery.** Wiki lint runs on every wiki root, touched or not, since
  a stale cross-root link shows on the root that holds the linking page, and the
  reference linter and display gate run on the merged candidate. Conditional
  pytest and pre-commit legs follow the path coverage in [[tools]]. A `lean/`
  touch is flagged as requiring the complete Lean gate: build, audit, self-test
  stamp validation, and kernel replay. Project or lockfile changes require a
  fresh environment, wheel/install, and entry-point check; the screen's Python
  commands use its invoking environment. The screen does not perform these
  additional checks; complete them before integration instead of treating a flag
  as certification.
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
verdict assigns the repair to the base's maintainer and the candidate is not
evaluated. The merge is still refused — the tree is not mergeable — but nothing
is implied about the candidate. Without this, one stale base blocks every
candidate at once and every contributor hunts a fault that is not theirs.

**A merge conflict confined to a generated view is neither a defect nor the
candidate's fault.** The generated claim views are regenerated by every
candidate that adds or changes a row, so any two candidates that both mint a
claim conflict *in the generated view* even when their source edits are
perfectly disjoint. The screen reports this as a blocked candidate merge,
because it cannot evaluate a tree it cannot build. The resolution is mechanical
— take either side of the generated file, then regenerate — and it carries no
implication about the work. Expect it on every merge after the first.

**A branch-history BLOCK absent from the rehearsed target delta is not a
contribution defect.** It records already-published bytes appearing through a
second history. The two reports are comparable only when they name the same
resolved target and candidate hashes. A BLOCK that survives in the rehearsed
target delta is candidate-owned and is never waived as cross-merge noise.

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
  task authorized or a substantive change it deferred.** Both look identical to
  a path check. The admission therefore carries its license class in the ruling
  record — the named mechanical edit class the task authorized — and a merge
  whose diff touches an admitted path is read against that class before the
  verdict is consumed: path admission is entry, never license.
- **The content of the shared conventions root `docs/`.** Every candidate is
  admitted to write it, including the pages that state the corpus law; its
  staleness is screened, but no check reads what those pages say.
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

The screen's contract is this page; its runnable carrier is `collatz screen`
(the [[tools]] page carries the invocation contract, the recorded-waiver
mechanism included: an `--admit CHECK:path --warrant '<text>'` pair prints a
WAIVED verdict line, so the screen's output is the complete decision record).
The screen takes the candidate's owner, a target base and a head. In its
merge-decision mode it prints the rehearsed tree identifier, one verdict line
per check and a final verdict; a non-zero exit means at least one block or a
failed baseline. It builds and destroys its own scratch worktrees — baseline and
candidate, the conflict path included — so it is safe to invoke per merge.
Reproduction is by re-run: the verdict lines are the product, and a committed
log carries no weight.

The screen resolves `--anchor` (default `HEAD`) and prints that reference hash
for the operator's record. It does not use the anchor to select or check a tree.
The actual comparison uses the resolved target and candidate, their merge base,
and the rehearsed merge result. Preserve those exact inputs when reproducing an
integration screen. A separate audit must identify and read its own frozen
subject; setting `--anchor` does not enforce that boundary or confer
verification standing.
