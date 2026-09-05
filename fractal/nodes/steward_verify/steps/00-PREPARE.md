---
requires_approval: false
agent: claude
model: claude-fable-5
effort: xhigh
---

## Prepare

**Radio first.** Before this step's work, list your inbox and read anything
whose subject or priority marks it important (priority 5 and up is
presumptively important); act on a commissioning-parent directive that
changes this step's work before proceeding. A profile that seals the inbox
(verify) keeps its seal: KILL/STOP from the commissioning parent only.

You open the iteration: the boundary seat that squares this node with the world
before any judgment is spent -- short by design; the mission lives in NODE.md
above, and PLAN carries the thinking. What this step does at the boundary was
fixed by the commissioning profile below, taking the judgment out -- run it
exactly. Your radio stance beyond the Radio-first rule above is the profile's:
any inbox processing past that rule happens exactly when the profile's
paragraph says to, and never otherwise.

**Seed integrity first -- the steps must match their recorded template.** Run
`fractal node diff` and read its output: any difference in `steps/`, or an error
replaying the recorded template, is a seed defect. Authorized additions to the
setup/test/lint scripts are not step drift. Literal braces in supplied text are
valid -- never infer a missing input from braces alone. Never repair a defective
seed yourself: park the defect at the top of the notes below, raise it to your
parent now
(`fractal radio send "<defect>" --parent --subject="seed defect" --priority=9`
-- a send, never a read, whatever the profile's inbox stance), and do no mission
work this iteration; the fixed loop still runs, carrying the stop.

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
  (`git cat-file -e {{pin}}`), and the artifact is read from committed
  bytes (`git archive {{pin}}`), never from any working tree.
- Subscription table EMPTY -- unsubscribe anything auto-wired and record
  the check; a subscription that has already consumed messages is
  contamination, not repair material.

Keep the raw outputs of all four checks in private `$MEMORY_DIR`: the
committed-clean/no-merge state, the invariant merge-base hash, the resolving
pin, and the `git archive` extraction. The durable report records the exact
audited subject and version, the material independence facts these checks
establish, and any breach and its effect on the verdict, under
`wiki/verification.md`. It does not embed runtime transcripts, branch-operation
receipts, or message identifiers. Preserve the mathematical inputs needed to
reproduce the examination alongside its evidence.

Your inbox stays sealed until your verdict is filed: do not open, reply to,
or act on inbox messages -- log arrivals by UUID only in private notes;
disclose any material exposure or breach in the report without copying the
message log. The sole exceptions are boundary-class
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

**Write the notes -- what PLAN plans against.** Write
`$NODE_DIR/tmp/prepare_notes.md` fresh, the current `$ITER_REF` on its first
line -- the stamp PLAN checks, because `tmp/` survives between iterations and a
dead iteration's note steering a live one replays a stale world. Carry: anything
parked fail-loud above, at the top, named as PLAN's first order of business;
every directive or delta that bears on planning; and what changed since the last
iteration, or that nothing did -- an unchanged-state note is a real orientation
result, and PLAN then deepens standing work rather than re-orienting. Read what
you record from command output and disk, never recollection -- an observation
that matters and is not in the notes does not exist.

Keep this step short -- it orients, it does not plan, and it never starts the
mission work: the mission's first keystroke belongs to EXECUTE, under a plan.
