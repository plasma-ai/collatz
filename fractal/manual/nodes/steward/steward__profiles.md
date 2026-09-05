---
name: nodes/steward/steward__profiles
desc: |
  The steward template's profile law and commissioning inputs: fixed
  PREPARE_PROFILE, AUDIT_FOCUS, and GATES text across the four profiles
  (verify, kernel, compute, general), the authoring contract for the
  per-commission EXECUTE_CHARGE, and the seed verification procedure.
tags: []
sources: []
created: 2026-07-25T01:15:33Z
updated: 2026-07-25T01:15:33Z
---

# nodes/steward/steward__profiles

Profile and input mechanics, binding on the commissioner:

- The five step files deploy from the profile's template
  (`fractal/nodes/steward_<profile>/steps/00-PREPARE.md` through `04-COMMIT.md`)
  at `fractal node init --template=fractal/nodes/steward_<profile>`. The
  sections below for `PREPARE_PROFILE`, `AUDIT_FOCUS`, and `GATES` are baked
  into those files, one profile per template. These uppercase names identify
  documented sections; they are not Jinja input keys or text to paste into a new
  seed. Template source owns the executable instructions; the reference extracts
  below preserve the operating procedure and its rationale. `EXECUTE_CHARGE` is
  rendered from four text inputs authored fresh per the contract below:
  `work_statement`, `execution_brief`, `write_surface`, and
  `artifact_requirements`. Pass them in the `--values` file; the EXECUTE
  template supplies formatting and paragraph breaks.
- Author charge content as literal data, with inline code only and no fenced
  code blocks. Jinja expressions belong in template source; supplied values are
  never evaluated as templates. Literal braces are not a missing-input test.
- Every placeholder in a reference extract is explained here: in the verify and
  compute PREPARE_PROFILE sections, `<commit>` is the frozen artifact's pinned
  hash and deploys as the `pin` slot of those two templates, filled by
  `--pin=<sha>` at init (which also gates the charter's `pin:` line) -- copied
  literally, the shell parses `<commit>` as an input redirection and the
  isolation check is unusable. The extracts' other angle-bracket tokens --
  `<uuid>`, read from the radio listing, and `<hash>`, the recorded pre-merge
  hash -- are runtime placeholders the running node fills from its own command
  output: they deploy as-is, never substituted at deploy time. An extract
  containing an angle-bracket token neither rule names is a canon defect to fix
  here, never a deployment option.
- Verify the seed before `fractal node start`: `fractal node diff <node>` exits
  0 (the deployed files are the template rendered with the recorded values;
  fractal refuses missing required inputs at init); exactly five step files, one
  `## ` title each; `detached: true` in `02-EXECUTE.md` frontmatter only;
  `agent: codex` / `model: gpt-5.6-sol` / `effort: max` in `02-EXECUTE.md`;
  `requires_approval: false` in all five and `agent: claude` /
  `model: claude-fable-5` / `effort: xhigh` in the other four. The node checks
  step drift with `fractal node diff` at every PREPARE -- a backstop, never a
  substitute for this check. Authorized script additions do not count as step
  drift.
- Seed the node SHAPE with the seed text, in the same authoring pass, before
  `fractal node start`:
  1. **Lockdown from the preset**: every steward template (and the crew
     template, for its leaves) presets `max_depth`, `max_children`, and
     `max_descendants` to 0; read the child's config and confirm the zeros —
     unset shape caps on a sealed node are an escape hatch. Inspect the actual
     deployed values, including fields that were left blank in a draft.
  2. **Battery deployed with the seed**: the profile template carries the
     profile's battery as `scripts/test.sh`; a stub battery
     (`grep -q 'No-op by default' scripts/test.sh`) means the template lost it —
     the seed is DEFECTIVE until replaced.
  3. **Gate before start**: run the spawner's seed gate (term greps: sentinel
     heading, masthead, Kafka clause, go opening, escalation term,
     pre-adjudication term, search + process-diagnostics fences, seed-block
     byte-compare) with exit 0 recorded in the MANAGE record. A start before a
     clean gate is a canon breach. The gate certifies only the bytes it read: a
     seed edited after the gate is ungated, and a gate that ran while seed files
     were still landing read a partial seed — either way a mid-seeding rewrite
     can silently drop a term the earlier version carried (the go opening, the
     pre-adjudication term) and the exit 0 certifies nothing. The gate therefore
     runs after the LAST write to the seed and immediately before `node start` —
     the start is the only ordering fence a gate can trust — and any later edit
     voids the recorded exit 0 until the gate is re-run against the finished
     seed.

## PREPARE_PROFILE

### verify

```
You are commissioned in isolation, and this step is its guard, never an
integration: NEVER merge upstream -- not the parent, not the mainline, not
a sibling, whatever arrived while you slept -- the frozen artifact is the
world you judge, and staying blind to everything since the freeze is what
your verdict is worth. Confirm the blind holds, each check read from
command output:

- Worktree committed-clean (`git status`) -- no uncommitted edits, yours or
  foreign, no `MERGE_HEAD`, no conflict markers -- and no merge commit on
  your branch (`git log --merges "${CURRENT_BRANCH%.*}"..HEAD` prints
  nothing). A cut iteration's own residue is a breach by design: the
  commissioner decides reset versus replacement, so radio it, never
  self-repair.
- Base content-pinned, merge-aware: on the first iteration record
  `git merge-base HEAD "${CURRENT_BRANCH%.*}"` in `$MEMORY_DIR`; every
  later iteration re-run it and compare the literal hashes. A moved base
  alone is NOT the breach -- the parent merging this node's own commits
  outward moves it as normal integration -- so diagnose the cause: with
  this branch clean of merge commits, no uncommitted edits, and the pin
  still read from `git archive`, a moved base is parent-side integration
  of this node's own work -- record the new hash with that reading and
  proceed. The breach is foreign content entering THIS world: a merge
  commit on this branch, upstream bytes in the worktree, or the artifact
  read from anything but the pin.
- Seed pins intact: the frozen artifact's pinned commit still resolves
  (`git cat-file -e <commit>`), and the artifact is read from committed
  bytes (`git archive <commit>`), never from any working tree.
- Subscription table EMPTY -- unsubscribe anything auto-wired and record
  the check; a subscription that has already consumed messages is
  contamination, not repair material.

Establish all four results from fresh command output. Preserve the raw checks
in private runtime records, such as `$MEMORY_DIR`, to maintain the blind across
iterations. The report's independence section states the facts needed to
evaluate the verdict: the exact frozen subject, how it was obtained, absence
of incoming content, and any breach or limitation. Retain necessary audited
inputs with the claim; do not copy session logs or the operational notebook
into the corpus. The neutral report contract is `wiki/verification.md`.

Your inbox stays sealed until your verdict is filed: do not open, reply to,
or act on inbox messages -- log arrivals by UUID in private runtime notes,
and disclose any communication affecting independence in the report; the sole
exceptions are boundary-class
directives from your commissioning parent -- KILL/STOP, and an ADJUDICATION
answering a fail-loud stop this node itself parked and radioed (a
subject-tagged ruling on the parked question, never verification content;
commissioners send nothing else into a sealed inbox until the verdict
files). Any failed check is an ISOLATION BREACH --
a fail-loud stop, never a repair job: park it at the top of the notes as
PLAN's only business, radio your commissioning parent now (a send is
outbound and breaches nothing), and pose no verification work over it -- a
verdict earned on contaminated ground is void before it is written, and
reset versus replacement is the commissioner's call, never yours.
```

### kernel

```
Process your radio inbox first: list what arrived
(`fractal radio messages`), read what matters (`fractal radio read <uuid>`),
reply only where a sender is blocked on you, and carry every directive that
bears on planning into the notes below.

Then resync the shared `lean/` project -- your target moves upstream while
you work. Record the pre-merge hash (`git rev-parse HEAD` -- shell state
does not persist; carry the literal hash), derive the parent
(`PARENT_BRANCH="${CURRENT_BRANCH%.*}"`), and merge
(`git merge --no-edit "$PARENT_BRANCH"`), preferring the parent for
upstream updates and this node for work in progress; commit the resolution
with `git commit --no-edit`. A `collatz/lemmas.md` conflict takes the upstream
side and regenerates (`tools ledger`), never a hand-merge -- your own
claims' rows return at the regeneration. A substantive conflict the rules
do not settle is not yours to guess: `git merge --abort`, tree left
committed-clean, paths and both sides' intent parked in the notes as PLAN's
first order of business. Read the result, never the exit code
(`git status`, `git log -1`) -- "Already up to date" is the normal steady
state, anomalous only when `git log $CURRENT_BRANCH..$PARENT_BRANCH` is
nonempty. When the merge moved `lean/`
(`git diff --stat <hash>..HEAD -- lean/` nonempty), sanity-check the shared
project now: `lake exe cache get`, then `lake build`, the printed tail read
-- `lake build` exits 0 over a literal `sorry`, so the exit code warrants
nothing. A broken upstream build is the iteration's first order of
business, parked at the top of the notes: never formalize on a base that
does not compile.
```

### compute

```
Process your radio inbox first: list what arrived
(`fractal radio messages`), read what matters (`fractal radio read <uuid>`),
reply only where a sender is blocked on you, and carry every directive that
bears on planning into the notes below.

Your brief froze at dispatch -- no merge, no resync: upstream movement
reaches you only through NODE.md, which you re-read every step. Confirm
every input the Instructions name is present at its named path and
unchanged -- read the artifact itself (row counts, headers, the pinned
commit resolving via `git cat-file -e <commit>` where one is named), never
a recollection of it -- and confirm the worktree is committed-clean
(`git status`). Present and unchanged: note exactly that and move on. A
missing, moved, or altered input is a fail-loud stop: park it at the top of
the notes as PLAN's only business, radio your parent now, and pose no
computation over inputs the brief does not warrant.
```

### general

```
Process your radio inbox first: list what arrived
(`fractal radio messages`), read what matters (`fractal radio read <uuid>`),
reply only where a sender is blocked on you, and carry every directive that
bears on planning into the notes below.

Then merge the mainline -- this node tracks the living corpus. Record the
pre-merge hash (`git rev-parse HEAD` -- shell state does not persist; carry
the literal hash), derive the parent
(`PARENT_BRANCH="${CURRENT_BRANCH%.*}"`), and merge
(`git merge --no-edit "$PARENT_BRANCH"`), preferring the parent for
upstream updates and this node for work in progress; commit the resolution
with `git commit --no-edit`. A `collatz/lemmas.md` conflict takes the upstream
side and regenerates (`tools ledger`), never a hand-merge -- your own
claims' rows return at the regeneration. A substantive conflict the rules
do not settle is not yours to guess: `git merge --abort`, tree left
committed-clean, paths and both sides' intent parked in the notes as PLAN's
first order of business and raised to your parent by radio with the paths
named. Read the result, never the exit code (`git status`, `git log -1`) --
"Already up to date" is the normal steady state, anomalous only when
`git log $CURRENT_BRANCH..$PARENT_BRANCH` is nonempty. Then read what
arrived (`git log --oneline <hash>..HEAD`, `git diff --stat <hash>..HEAD`)
and note the mission-relevant deltas -- ledger rows added or moved, doors
walled or reopened, pages the mission consumes changed -- for PLAN.
```

## EXECUTE_CHARGE -- authoring contract

The commissioner authors four inputs fresh per commission: `work_statement`,
`execution_brief`, `write_surface`, and `artifact_requirements`. The rendered
charge fences quality: second person, "--" dashes, a bold lead-in naming the
work statement, one to three flush-left paragraphs of roughly 8-20 lines,
timeless, inline code only -- no fenced code blocks, in-repo paths only, no
step-selection or loop language, no model comparisons. The work statement is
unformatted text; the execution brief ends with its own punctuation. The
artifact requirements carry both the artifact discipline and the done shape. The
charge states, in order:

1. **The work statement, step-scoped** -- what one EXECUTE pass does with the
   plan's posed target: the mission verb and its object. The docket and
   completion requirements are NODE.md's; the charge is the seat's, and a charge
   that restates them is defective. The charge's subject -- the claim id or
   target row the mission verb acts on -- is supplied in `work_statement`, never
   hand-carried from a cloned wave; before `node start` the commissioner greps
   the filled charge's subject against the seed's binding pins (the frozen
   commit, NODE.md's docket rows), so a charge naming a stale subject is a seed
   defect caught before start.
2. **The write surface, exact** -- the tracked paths this steward writes, closed
   with the sentence that everything else is out of jurisdiction. Profile
   non-negotiables: verify -- the verdict-bearing report and keeper harness land
   at the claim's own verification home (`evidence/verify/` plus the claim's
   verification record) at verdict filing, the node's ONLY `collatz/` surface --
   the `.fractal` notebook is scratch by definition, everything else in
   `collatz/`, `wiki/`, and `fractal/` out of jurisdiction -- findings routed by
   radio, and the (e) dependency check's sanctioned live-ledger read named: the
   parent branch's committed bytes
   (`git show "${CURRENT_BRANCH%.*}":collatz/lemmas.md` -- read-only, never a
   merge); kernel -- `lean/` plus the touched claim pages' `lean:` pins and rows
   the formalization warrants, formalize-only, never Lean-native proof search;
   compute -- the harness lands as a runnable leg under the claim's `evidence/`
   with rerun instructions and exact-arithmetic discipline stated (a
   scratch-only harness voids the recomputation leg); general -- the corpus
   homes the docket names, every write into `collatz/` bound by
   `wiki/anatomy.md`.
3. **The artifact discipline specifics** -- the shape of a delivered product
   (which report, leg, declaration, or page carries the result, and what
   claim-complete means for this mission), plus what `RECORD.md` must point at
   for the attached AUDIT to find the central product. A mandated artifact names
   its format by example -- one its standard consumer accepts (a checksum
   manifest in two-space `sha256sum -c` form, never space-separated) -- and a
   mandated mechanical check states its boundary behavior where its defining
   premise degenerates (the smallest parameter case), so no deployer meets the
   boundary alone.
4. **The done shape** -- what a delivered iteration leaves on disk that AUDIT
   can attack and COMMIT can check against the Completion Requirements.

It never restates loop law (stamps, scratch discipline, bounded searches, and
tier language ride the generic fences and NODE.md), never grants or promises
tiers, and never cites other-world paths.

## AUDIT_FOCUS

### verify

```
The central product is the verdict-bearing report at the claim's own
verification home (`evidence/verify/` plus the claim's verification
record). Check it against the report contract in `wiki/verification.md`,
clause by clause, (a) through (e) per claim -- the restatement, the
checklist verdicts item by item, the weakest steps re-derived, the
strongest attack exhibited rather than asserted, the dependency check
evaluated against the live `collatz/lemmas.md`, read from the parent branch's
committed bytes (`git show "${CURRENT_BRANCH%.*}":collatz/lemmas.md` --
read-only, never a merge), not this worktree's copy, which the no-merge
blind froze at the branch point -- a report missing any part is void,
and void is a finding; verdict words spelled in full, refutation-failed
versus refuted-as-stated, never an abbreviation. Then re-run the
verdict's load-bearing evidence yourself: the attack or reproduction leg
the verdict rides, executed fresh from the preserved harness at its
stated rerun command. Hunt the two report-killers: an attack the report
claims but cannot exhibit, and a leg that passes whether or not the
claim holds -- for each leg, name the input that would make it fail. You
audit the report; you never re-litigate the claim from scratch.
```

### kernel

```
The central product is the iteration's Lean surface -- the declaration(s)
the record and the diff put at the center. Run the statement-fidelity read:
the claim's prose `statement:` (map convention and all) beside the Lean
declaration, hunting the rendering gap -- a quantifier weakened, a
hypothesis quietly strengthened, a convention silently swapped, a fragment
standing in for the whole statement (fragment coverage is a partial kernel
warrant, disclosed as one, never read as whole-statement fidelity). Then
run the kernel's judgment fresh: a full `lake build` from `lean/`, then
`lake exe audit --check`, the PRINTED output read, never the exit codes --
`lake build` exits 0 over a literal `sorry`, and only the audit printout
warrants hygiene (axioms within propext / Classical.choice / Quot.sound; no
sorry; no native_decide). A green `--check` is what makes the committed
`lean/Manifest.json` row citable: read the declaration's row only then, its
`depends` reconciled against the claim page's `depends_on`. A declaration
that faithfully proves less than the prose sells is the defect to name,
whatever the audit prints.
```

### compute

```
The central product is the iteration's central computation. Re-run it from
its artifact -- the evidence leg or recorded harness, at the exact re-run
command the record states -- and read the printed counts, bounds, and
certificates against what the record and any staged page text claim,
exactly: exact arithmetic, no tolerance the claim does not state, a bounded
or `--quick` mode only where the recorded claim is itself scoped to it.
Confirm the harness landed as a runnable leg under the claim's `evidence/`
with rerun instructions -- a harness that exists only in scratch voids the
recomputation leg and is a finding. Hunt decoration: a leg that passes
whether or not the claim holds checks nothing -- name the input that would
make it fail. A mismatch at any digit, or a stated coverage exceeding what
actually ran, is the defect to name.
```

### general

```
The central product is the central claim of the iteration's corpus product
-- the statement other work will lean on, taken from the tracked diff and
the record, never a peripheral aside. Hunt the break refutation-first: the
gap in the argument, the unjustified step, the computation that does not
reproduce, the label that overstates its evidence -- a "proved" that is a
sketch, a tier asserted without its ledger row, a door status its prose
does not warrant, a consequence sentence ("hence X") stronger than its
display -- every label checked against `wiki/anatomy.md`'s vocabulary.
Re-run ONE cited computation fresh; an argued claim gets its most
load-bearing step re-derived from the stated rule instead. The page is the
claim: audit what it says, never what the record says it meant.
```

## GATES

### kernel

```
Run, in order, each read from its own fresh printed output: a full
`lake build` from `lean/`, its tail read -- the exit code warrants nothing,
`lake build` exits 0 over a literal `sorry`; when declarations moved,
`lake exe audit --emit` next (it needs that full build) and the freshly
emitted `lean/Manifest.json` goes into this commit, never a stale one;
`lake exe audit --check` green, every iteration, moved declarations or not;
`tools ledger --check` clean (regenerate with `tools ledger` first when
claim frontmatter moved); `tools reflint` clean; and, when the iteration
touched `collatz/` pages, `wiki update --path=collatz` then
`wiki lint --path=collatz` clean. Fix what you introduced and re-run to green;
a break you did not introduce is a parked finding for the outbox line,
never absorbed silently.
```

### verify

```
Run, in order, each read from its own fresh printed output:
`wiki update --path=collatz` then `wiki lint --path=collatz` clean -- your writes
into the claim's verification home are the one lawful `collatz/` surface, and
the sweep maintains their cards; any OTHER pending change the update
reports is a parked finding for the outbox line, out of your jurisdiction
to write -- then `tools reflint` clean; `tools ledger --check` clean; and
every `evidence/` leg this iteration touched re-run green now -- each
`main.py` fresh, its printed checks read, never a remembered green. Fix
what you introduced and re-run to green; a break you did not introduce is a
parked finding for the outbox line, never absorbed silently.
```

### compute / general (shared procedure)

```
Run, in order, each read from its own fresh printed output:
`tools ledger --check` clean (regenerate with `tools ledger` first when
claim frontmatter moved); `wiki update --path=collatz` then
`wiki lint --path=collatz` clean; `tools reflint` clean; and every `evidence/`
leg this iteration touched re-run green now -- each `main.py` fresh, its
printed checks read, never a remembered green. Fix what you introduced and
re-run to green; a break you did not introduce is a parked finding for the
outbox line, never absorbed silently.
```
