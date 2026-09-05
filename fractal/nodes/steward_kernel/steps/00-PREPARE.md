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
