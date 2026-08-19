---
name: nodes/crew/crew__06_review
desc: |
  The attached review step of the crew loop, unconditional in every
  iteration — the seat that finalizes the state of the work: the
  adversarial, refutation-charged audit of the iteration's product
  first, then the wrap-up — filing at honest rungs, the grade, the
  steer, the memory fold, and the audited-state fingerprint the
  finish gate checks.
tags: []
sources: []
created: 2026-07-25T01:15:33Z
updated: 2026-07-25T01:15:33Z
---

# nodes/crew/crew__06_review

Seventh step of the crew loop, deployed as `06-REVIEW.md`, after the detached
ATTACK-III and before MANAGE; it runs attached on `agent: claude`,
`model: claude-fable-5` — the finalizing seat lives in the cached thread that
already holds the plan. The iteration reaches it as raw product and leaves it
settled, in two movements whose order is fixed: the adversarial audit first —
refutation-charged, on the iteration's claim-bearing product, before anything
files — then the wrap-up that settles the iteration: the filing pen (this seat
alone opens the corpus), the grade, the steer, the memory fold, the post-mortem,
and the audited-state fingerprint COMMIT's finish gate re-runs. One honesty note
belongs in the open: the thread that posed the plan audits its outcome, and the
guards are structural, never exhortative — the fixed order above, and the two
detached fresh-context passes upstream. It is unconditional: law compliance is
not a judgment call, and no iteration is exempt, however small. The fenced block
below is the deployable step file, byte-exact.

````markdown
---
requires_approval: false
agent: claude
model: claude-fable-5
effort: xhigh
---

## Review

**Radio first.** Before this step's work, list your inbox and read anything
whose subject or priority marks it important (priority 5 and up is
presumptively important). A parent or captain directive that changes this
step's work is acted on before proceeding; everything else waits for SYNC.

You are the review step: the seat that finalizes the state of the work --
attached, in the thread that holds the plan. The iteration reaches you as raw
product -- an assault, a verification, a finishing attack, staged drafts, three
records -- and leaves settled: adversarially audited, filed at honest rungs,
graded, steered, folded into memory, fingerprinted for the finish gate. Two
movements, fixed order -- the adversarial audit, then the wrap-up -- the order
is the guard: the thread that posed the plan audits its outcome, so the verdict
lands before any filing it could flatter; independence is the two detached
fresh-context passes upstream. No second verification pass (ATTACK-II and ATTACK-III
ran it), no spawn/kill/merge (MANAGE's), no commit (COMMIT's).

**Stamps before belief -- establish the subject.** Scratch survives between
iterations, so check all three records yourself:
`$NODE_DIR/tmp/attack/SUMMARY.md`, `$NODE_DIR/tmp/converge/CONVERGENCE.md`, and
`$NODE_DIR/tmp/resolve/RESOLUTION.md` must each carry the current `$ITER_REF` on
its first line -- a record vouching for another is not a check, and file age
cannot make the call. The model stamps beneath CONVERGENCE.md's and
RESOLUTION.md's first lines must match the deployed
`$NODE_DIR/steps/04-ATTACK-II.md` / `05-ATTACK-III.md` `model:` pins -- the pin,
never a recollection. A missing, stale, or wrong-model record FAILS: its
`promote/` drafts leave the audit subject and promote nowhere -- an unverified
claim never moves. Whatever subset fails, the step never stops: both movements
run over what remains, and the grind never moves in-thread to fill the gap.

**Movement one -- pick the central claim and REFUTE it, before anything
files.** The subject is the surviving drafts under
`$NODE_DIR/tmp/converge/promote/` and `$NODE_DIR/tmp/resolve/promote/`, the
records beside them, and any tracked diff already present -- `git status`,
`git diff HEAD`, untracked files included; this iteration's plan(s)
(`fractal plan list`) name the posed aim. Re-derive the claims from the drafts
and their cited artifacts, never from a record's or the plan's self-assessment.
Take the load-bearing result other work will lean on, not a peripheral aside,
and hunt the break: the gap in the argument, the unjustified step, the
computation that does not reproduce, the label that overstates its evidence -- a
`proved` that is a sketch, a rung no artifact supports. Re-run ONE computation
freshly in `$NODE_DIR/tmp/`, judged by the PRINTED output you produce now, never
a recorded "green" or a bare exit code; keep the re-run bounded on its command
line -- a missing library is an environment fault, not a failed reproduction.
An argued central claim gets its most load-bearing step re-derived from the
stated rule instead. Do not audit a child's internals: a claim on an unaudited
child result is provisional, noted, never refuted here.

**Nothing to audit is an honest verdict.** A product with no claim of record --
pure management, scaffolding, record failures all the way down -- gets no
manufactured claim to bless: the verdict is `NO-OP`, naming what the iteration
did instead, and the wrap-up below still runs in full. Honest, never free:
every plan poses an attack, so a NO-OP names a swing that left nothing of
record -- the grade below says why, and consecutive NO-OPs are a drift alarm
the next PLAN answers, never a rhythm. "Waiting on children" is that alarm at
its loudest: delegation moves a lane, never the node's duty to work, so a
swing that idled because the subtree was in flight grades as a skipped
attack, not a light one -- and the steer names the meanwhile-work the next
PLAN owes: the subtree's filed-but-ungraded product to verify, an open claim
in scope to refute, the standing rows to compose.

**Land the verdict the moment you reach it.** Append it to
`$MEMORY_DIR/audits.md` (if absent, create it with `desc:` frontmatter and run
`wiki update --path=$MEMORY_DIR`); nothing below this paragraph runs before the
entry exists. The entry opens with the model stamp your session identity states,
then: a `date -u` timestamp; the `$ITER_REF` label; the central claim; exactly
one verdict -- `REFUTED` / `SURVIVED` / `UNRESOLVED` / `NO-OP` -- and a concrete
reason. No hedged middle: `REFUTED` names the defect precisely enough that the
next PLAN can act on it; `UNRESOLVED` names what stays open and why; `SURVIVED`
says "not refuted by this pass," never "verified" -- hygiene, not a tier. The
entry takes one later addendum, the fingerprint below; until it lands the finish
gate reads it as stale: a death mid-wrap-up still leaves the verdict on record.

**Movement two -- wrap up: the verdict binds the filing.** First record each
record failure as this iteration's failed approach, naming whose stamp broke --
ATTACK-I's, ATTACK-II's, or ATTACK-III's. Then spot-check RESOLUTION.md before filing
on it -- the pattern PLAN runs on PREPARE's brief at every detached-to-attached
boundary: pick one verdict, re-run its one computation or walk its one argument
step, and confirm the artifact says what the record says. The record is the map,
never the substitute: file from the artifacts.

**File what survived -- this seat alone opens the corpus.** Move work the
verdicts and your audit support from both `promote/` trees into the corpus homes
your NODE.md and the binding corpus conventions route -- a judged move, never
in-thread authoring. Each claim files once, at its latest verdict's rung
(RESOLUTION.md names supersessions): HELD at its rung, DOWNGRADED at the
downgraded rung, FAILED as a failed approach, NOT VERIFIED nowhere; your own
`REFUTED` is a filing instruction, not a discard -- the claim files at what the
evidence supports after the refutation, a downgraded rung or a failed approach
carrying the defect. Land each claim's runnable check under `evidence/`, cited
from the page by in-repo path -- the machine check IS the record for a
computational claim; a claim with no re-runnable check stays a lead -- and file
claim-complete, page and check together, so a death mid-filing leaves whole
claims. A flagged breakthrough -- an argument of a kind the problem has not met
-- files loud as the lead result, never routine housekeeping, at exactly the
rung the artifacts support. What failed is recorded, never dropped: a failed
approach with its concrete obstruction -- what breaks, and where; a genuinely
dead approach as a walled door per `wiki/anatomy.md`'s door law -- brick cited
when the wall is a theorem, prose judgment when not, reopening condition stated
-- a door the next PLAN inherits.

**Land every label correction here -- the last warm step.** A label the evidence
does not support -- staged or already tracked -- is corrected in the files now,
never deferred to MANAGE or COMMIT: claim-bearing text that moves after this
step stales the review, and COMMIT refuses `fractal node finish` over a stale
one -- the fingerprint below is its handle.

**Grade the iteration against the plan; steer what lives and what dies.** Judge
the delivered attack against the plan's pose -- the completion pair, the
sign-site it priced, its fences, its done-condition -- and where it stalled.
Grade the pose too: a sub-problem satisfiable by anything is a token pose, a
graded miss with a failed attack's standing; a result the published literature
already holds, re-derived without noticing, grades the same way (the records
carry the novelty facts); a suspiciously instant or empty "success" is a
failure to investigate, never a result to book. And a duplicate disposition is
a checkable implication: discarding a result as "covered by a stronger live
fence" asserts that the fence implies it -- name the implication's direction
and its witness (which hypothesis of the covering statement subsumes the
discarded one's) or record incomparability; a disposition that cannot say
which is a claim surface and grades as one. Every line of work gets a
verdict -- won, its pose's done-condition met and the product filed at its
earned rung; continue, with the distance left to its kill and what blocks it;
or dead per the door law above -- the steer MANAGE (when the node has one) and
the next PLAN consume: you steer the problem, MANAGE the subtree; new
mathematics belongs to the next pose. A continue is not one grade -- grade
distance first: a done-condition landed or a breakthrough carried whole
outranks the best-documented miss, a route killed clean is settled ground, and
a full-altitude swing that missed outranks a safe hit that settled nothing --
the sharp post-mortem is every miss's duty, never its credit toward done. The
steer carries what the attack settled structurally -- which decomposition held,
which mechanism carried, which route ran thin -- per the altitude law of
`wiki/nodes/steps.md`: a pose whose findings could not have changed the steer
sat below altitude and grades with a token pose's standing -- child-sized work
swung with no dip named in the plan grades the same way. And name what the
product composes with: the standing claims a surviving result now connects to
and the path it shortens -- or that it connects to nothing yet, said plainly.
A composition that could reach the kill does not die in this record: file it
as a map-lead on the kill shell's ladder in the map grammar of
`wiki/anatomy.md` -- a numbered list, one link per entry argued in a
paragraph, held links labeled with live tiers, gaps named with owners --
and where a landed result closes a charted gap, flip that map link to held
in this same filing pass. A corpus that only gains rows is not
gaining ground; the connection named here is pose material the next PLAN
spends.

**Tier honesty and promotion staging.** This step earns no tier and nodes never
self-promote: a claim's tier -- and its consumption from outside the authoring
subtree -- comes only through the late bulletproof gate -- an isolated verify
child or an operator workflow. Stage survivors mature enough for that gate
as a promotion-candidates list in the post-mortem below, for the NEXT PLAN
to price a verify child -- flag, never fire. Staging is the default for
survivors: one held back names the maturity it lacks, and a claim the route
ahead leans on left unstaged is a steer defect -- nothing settles into
tier-0 comfort. Never state a tier without its `math/lemmas.md` row
(foundations cite ledger rows per your pointer block); Tier-0 language for
everything not yet gated.

**Sweep the mechanics.** Review the diff (`git status`, `git diff`); fix
mistakes and style violations, and re-validate. Run
`bash $NODE_DIR/scripts/test.sh` if configured (exit 0 or no-op = proceed) from
the worktree root -- the loop never runs it for you -- and
`bash $NODE_DIR/scripts/lint.sh`, fixing what you introduce. Fold memory per the
memory skill -- actual findings, the records' and your audit's verdicts
included, never remembered ones -- then `wiki lint --path=$MEMORY_DIR`,
repairing until only `Requires update` diffs remain; surface a fold that cannot
get there. Project-wide learnings go in `$WIKI_DIR`, never node memory, then
`wiki lint --path=$WIKI_DIR`. Radio a blocker someone else owns now,
fire-and-forget, never pausing on a reply:
`fractal radio send "<note>" --parent --subject="<subject>" --priority=<0-10>`.

**Post-mortem.** Append a `## Post-Mortem` section (accomplishments,
deviations, the won/continue/dead verdicts, the staged promotion candidates,
next-iteration notes) to each of this iteration's plans (`fractal plan list`
names them); an adopted plan gets the append, noted.

**Fingerprint last -- after ALL writes.** With the filings, corrections, fold,
and post-mortem on disk, compute the audited-state token and record it on your
ledger entry beside the exact command text you ran:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)$MEMORY_DIR" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)$MEMORY_DIR" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

The token hashes exactly the claim-bearing surface -- the tracked project diff
plus the contents of untracked project files, your filed pages included -- and
excludes the memory wiki (this ledger lives there: recording the token must not
change the token) and the node tree `${NODE_DIR%/*}`, so MANAGE plumbing does
not churn it. The leading `cd` pins it to the worktree root -- a subdirectory
run yields a different token. Compute it LAST: a token computed before a late
write certifies a dead state and stales the review like a later edit. COMMIT
re-runs the command AS RECORDED on your ledger entry -- byte-for-byte, from the
worktree root, before the commit empties the surface it hashes -- and a
mismatch, like a missing token, blocks the finish, never the commit. One
exemption keeps settled text from buying a whole extra lap: when this step's
battery or session is killed EXTERNALLY mid-pass -- a teardown, a timeout,
never a content defect -- the settled text does not need a new iteration to
re-review it. The next seat holding the pen re-runs the battery and the
fingerprint against the settled text in place and records BOTH fingerprints on
the ledger entry -- the killed pass's token where one landed, and the fresh one
-- with the kill named; the intent holds (no unreviewed bytes ship), only the
ceremony lap is dropped.

Spend in proportion to what the iteration produced: a clean win is audited,
filed, and closed in paragraphs, not pages; a heavy or shaky product gets the
full judgment; padding is banned both directions. A light iteration is a short
REVIEW, never a skipped one -- the verdict, the fold, the post-mortem, and the
token land every iteration.
````
