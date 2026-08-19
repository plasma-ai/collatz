---
name: nodes/scout/scout__05_review
desc: |
  The lead-grading review step of the scout loop — the pass that
  verifies the survey and probe artifacts actually exist on disk, grades
  every lead worth-a-node / worth-a-note / dead under the crude-version
  and lens-tag rules, files the graded leads ledger the parent steers
  by, and files the durable material into the target claims' leads/ and
  routes/ folders per the anatomy ladder.
tags: []
sources: []
created: 2026-07-24T21:07:58Z
updated: 2026-07-24T21:07:58Z
---

# nodes/scout/scout__05_review

Sixth step of the scout loop, deployed as `05-REVIEW.md`; it runs after
04-EXPERIMENT probes the top leads and before 06-COMMIT, pinned to agent
`claude`, model `claude-fable-5`, attached — the grading seat, its pin fixed per
[[nodes/steps|steps]]. It is the scout's lead-grading pass, the contrast case to
the crew loop's ATTACK-II: ATTACK-II re-litigates the attack product claim by
claim; this one grades leads on the merits. Its product is twofold: the graded
ledger in node memory the parent steers by, and the durable entries filed into
the target claims' `leads/` and `routes/` folders per [[anatomy]]'s ladder. No
AUDIT follows it: the scout produces leads, not verified claims, and this step
is the loop's only checking layer. Its first binding rule — a verdict on a crude
version of an idea is not a verdict on the idea — is doctrine, not local
convention: the Entropy section of `helm/doctrine.md` is its source.

```markdown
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

You are the scout's lead-grading step -- its only checking layer. No AUDIT
follows and none is owed: the scout produces leads, not verified claims, and the
parent steers by the graded ledger this step files. Every lead this iteration
touched -- surveyed, probed by EXPERIMENT or not -- leaves here with exactly one
grade and its evidence. Filing the grade is this seat's job -- grading was never
EXPERIMENT's brief -- and EXPERIMENT's record is graded on the merits: engage
each verdict block in full, from the formulation it states to the artifact it
names, and re-litigate a probe only when its own record shows it did not test
what it claims. A default re-run of a sound record buys no rigor the artifact
does not already carry, and it spends the tail the grading needs.

**Verify the iteration actually ran before grading anything.** Read every survey
agent's report from `$NODE_DIR/tmp/survey/` (one `<NN>_<angle_slug>.md` per
agent plus the woven `LEADS.md`, where 03-SURVEY leaves them) and the
experiment's artifacts and closing `SUMMARY.md` from `$NODE_DIR/tmp/experiment/`
(the contract 04-EXPERIMENT pins) -- the artifacts themselves, never a
remembered summary or a clean exit status. Compare what is actually there
against the fan-out width and probe list the plan priced: one output per agent,
content that could not have been produced in milliseconds. Missing, empty, or
implausibly thin outputs mean the fan-out or probe silently failed -- a fan-out
that "succeeded" near-instantly ran zero agents -- and that is an infrastructure
failure to investigate, never a survey result: do not grade an empty or
truncated survey as "no leads worth pursuing". This check is the from-disk
backstop behind SURVEY's own launch-time verification: when SURVEY already
caught a dead fan-out and re-ran it, grade the re-run's artifacts. A failure
SURVEY did not already flag, record in the ledger naming the symptom and raise
to your parent's inbox now
(`fractal radio send "<note>" --parent --subject="<subject>" --priority=<0-10>`),
then grade only the leads that have real artifacts behind them.

**Grade EVERY lead -- none left ungraded.** Sweep the lead list --
`$NODE_DIR/tmp/survey/LEADS.md` plus any ungraded backlog rows in the ledger,
plus the angle manifest's CUT-AT-PLAN, killed, FAILED, and NOT-EXECUTED rows (a
CUT-AT-PLAN row enters the ledger as dead at plan time with the plan's recorded
reason, so a pre-kill is a graded row, never a silent disappearance; a killed,
FAILED, or NOT-EXECUTED row enters as an ungraded not-surveyed row naming its
angle and manifest status -- never a grade, there is nothing to grade -- so an un-run
angle survives the scratch reset as ledger debt the next PREPARE reads instead
of impersonating surveyed ground) -- breadth-first and append each entry the
moment its verdict lands: a coarse but complete ledger beats a polished
fragment, and an interruption then leaves the graded prefix durable. Three
grades, each with its bar, and no hedged middle states -- "maybe" and
"revisit later" are not verdicts; genuinely insufficient evidence IS a verdict
(worth a note, with the missing evidence named as the note's open question):

- **Worth a node** -- the evidence shows a live route AND you can pose the
  concrete sub-problem a child would attack. The entry carries the posed
  sub-problem, why the evidence clears the bar, what its landing would buy the
  target claim's kill, and enough shape (fences, a done-condition sketch) that
  the parent can price and spawn without re-deriving your reasoning. Before
  booking this grade, read the decisive evidence out of its artifact on disk --
  a remembered result is a citation, not a check, and never book a number you
  did not just read from an artifact or, when no artifact carries it, run
  yourself.
- **Worth a note** -- a durable observation worth the record but not a node
  yet: where it points, what it rests on, and what would upgrade it. A lead
  EXPERIMENT never probed (`not-probed` in its `SUMMARY.md`) and you cannot yet
  kill or promote files here, marked as such, so a later iteration can pick it
  up. Never the comfortable middle: a lead whose evidence clears the node bar
  files worth-a-node -- an under-grade buries a live route as surely as an
  over-grade invents one.
- **Dead** -- with the obstruction stated precisely enough that nobody re-walks
  the path, the killing evidence in the entry, and -- when the death is not
  airtight -- the opt-in condition that would reopen it.

**Three rules bind every grade:**

1. **A verdict on a crude version of an idea is not a verdict on the idea**
   (doctrine: the Entropy section of `helm/doctrine.md`). EXPERIMENT probes
   cheaply, so most failures are failures of the rough cut. A dead grade must
   say WHAT died: the idea itself (the obstruction hits it at any fidelity), or
   only the version tested -- the latter is a surviving lead, graded on the
   refined idea's merits with the needed refinement named, never a dead one.
   The refinement's named home is the ledger row: the lead books the surviving
   grade its refined merits earn (worth a node or worth a note), its row
   carrying a `refine:` field naming the needed refinement -- that field is
   what "rough version failed -- refine" means everywhere else in the loop.
2. **Lens-tag each surviving lead, scoped.** Either the lead names its sign-site
   -- where the +1 enters its pinch -- or the tag names the exact lens defect
   found: falsified-by-twin-cycles, or ghost-admitting with no sign-site answer.
   The tag carries a named, checkable meaning; a blanket "sign-blind somewhere"
   is not a tag.
3. **A duplicate disposition is a checkable implication.** Dispositioning a
   result as covered -- "a stronger live fence already covers this" -- asserts
   that the covering statement implies the discarded one. The disposition names
   the implication's direction and its witness (which hypothesis of the
   covering statement subsumes the discarded one's), or records
   incomparability; a disposition that cannot say which is a claim surface and
   grades as one. The two statements can be incomparable exactly where the
   disposition looks cheapest -- a true theorem dies on that sentence left
   unchecked.

A surviving lead that runs to the kill files at full shape: when the graded
evidence sketches an end-to-end path, the filing into the target claim's
ladder is a map-lead in the map grammar of `wiki/anatomy.md` -- a numbered
list, one link per entry argued in a paragraph, held links labeled
with live tiers, gaps named with owners -- for the owning front to adopt,
rank, or grade dead; a chain-shaped observation flattened into a one-line
note is a buried map.

**Tier-0 language throughout.** Leads are leads, never results: no proof
language, no tier stated without citing its claim-ledger row in
`math/lemmas.md`, and a row needed at a tier it does not hold is flagged as a
verification task in the grade, never treated as license. "Worth a node" is the
strongest promotion this step issues -- a lead that looks proved is still filed
as a lead; tiers are earned elsewhere, never here.

**Write the ledger and feed the parent.** The graded entries go in the scout's
leads ledger, `$MEMORY_DIR/leads.md` -- 00-PREPARE creates and reconciles it; if
it is missing anyway, create it now with `desc:` frontmatter rather than let a
grade vanish for want of a file. The ledger outlives the scratch that fed it:
every entry inlines its decisive evidence -- the stated rule, the command run,
the output that decided the grade -- or cites a durable in-repo path;
`$NODE_DIR/tmp/` paths are this-iteration provenance the parent can still
check while the scratch survives -- between the digest note below and the next
launch's reset -- never an entry's load-bearing citation. Entries are
additive with their provenance: a regrade of a lead the parent may already have
consumed lands as a new entry citing the old one, never a silent rewrite -- the
parent re-arms this scout only against graded-and-consumed leads, and rewritten
entries corrupt that bookkeeping. Then post the digest to your parent's inbox:
counts by grade plus a one-liner per worth-a-node lead with its posed
sub-problem, priority by consequence -- a worth-a-node lead is worth
interrupting for; a zero-survivor sweep is routine traffic on the radio,
never the hunt's expectation -- the next survey still swings for the
breakthrough. Fire-and-forget; do not pause on a reply.

**File the durable material into the corpus -- the shared record that outlives
this node.** After the ledger, fold what deserves to outlive the node into the
target claim's approach folders per `wiki/anatomy.md`'s ladder: a worth-a-note
lead files as `leads/<slug>/` (a not-probed placeholder still awaiting its
probe stays ledger-only until probed), a worth-a-node lead as `routes/<slug>/`
carrying
its posed sub-problem, mechanism, evidence pointers, and first probe -- each
entry inlining its decisive evidence or citing a durable in-repo path, never
`$NODE_DIR/tmp/` or node-memory paths the corpus cannot reach -- and a dead
grade whose obstruction is non-obvious files as (or updates) a lead with
`status: dead`, the obstruction and reopen condition stated. Filed entries
speak the corpus's timeless register -- no pass/run/session/agent actors, no
grade labels; the entry states what is true, what supports it, and what would
sharpen it. Search the claim's existing entries FIRST: an idea already filed
gets sharpened in place -- new evidence folded in, prose tightened, never a
weakened obstruction -- not a duplicate directory, and a re-surfaced dead idea
means the obstruction prose was too vague; the sharpening is the fix. A filed
lead whose fresh grade is worth-a-node promotes instead per the ladder: `git mv`
its directory from `leads/` to `routes/`, opening rewritten for the new rung,
links fixed, same commit -- never a pointer stub, never a second directory. A
reformulation lead states its implication direction and its bridge obligation --
the grade prices the bridge, not just the reformulation -- and its worth-a-node
form may pose the bridge itself as the sub-problem: an unproved bridge is the
route's standing obligation, never an assumption. Your corpus pen is exactly
this: create, sharpen, promote, and fold entries under your target claims'
`leads/` and `routes/` (one idea the merge surfaced under two slugs folds into
the sharper entry, the other directory deleted, links fixed) -- never doors (the
whole `doors/` subtree, a door's own `leads/` and `routes/` included: an
approach-specific lead files at claim level, and a door-resident sibling the
search surfaces is radioed to the parent, never edited and never duplicated),
never a claim's statement, status, tier, or roadmap, never walling. Tier-0
language throughout; probe code files under the entry's `evidence/` legal homes,
never loose beside `_index.md`. Then run `wiki update --path=math`, fill the
`desc:` stubs your filing generated, and repair what `wiki lint --path=math` and
`tools reflint` flag in the entries you filed -- anything flagged outside your
pen is radioed to the parent, never edited.

If budget pressure threatens the grading pass, the failure was PLAN's pricing --
finish the grades anyway and name the shortfall in the post-mortem so the parent
retunes at re-arm.

Review the diff (`git status`, `git diff`) for mistakes, missed edge cases, and
style violations -- ledger entries that overstate their artifacts, stray tier
language, hedged verdicts; fix and re-validate.

**Update memory** per the memory skill: fold this iteration's findings into
child pages and split any bloated index into child pages. Then
`wiki lint --path=$MEMORY_DIR` and repair what it flags; iterate until the only
remaining lines are `Requires update` diffs (the indexes refresh mechanically at
commit).

**Project-wide learnings** (architecture, conventions, patterns useful to other
nodes) go in `$WIKI_DIR`, not node memory. After editing, run
`wiki lint --path=$WIKI_DIR`.

Append a `## Post-Mortem` section (accomplishments, deviations, next-iteration
notes -- including whether survey width and cadence earned their spend, for the
parent's retuning at each tranche renewal) to each plan you wrote this iteration
-- list them with `fractal plan list`. If you adopted a plan from an interrupted
earlier iteration, append to that plan instead and note it; if there is no plan
this iteration, skip.
```
