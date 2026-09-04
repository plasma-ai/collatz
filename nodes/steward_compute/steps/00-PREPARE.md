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

**Seed integrity first -- an unfilled slot is a seed defect.** Run
`grep -rn '{''{' "$NODE_DIR/steps/"` and read its output: it must print nothing.
Any hit means a commissioning slot was never filled and a later step would run
on template text -- never improvise a fill: park the defect at the top of the
notes below, raise it to your parent now
(`fractal radio send "<defect>" --parent --subject="seed defect" --priority=9`
-- a send, never a read, whatever the profile's inbox stance), and do no mission
work this iteration; the fixed loop still runs, carrying the stop.

Process your radio inbox first: list what arrived
(`fractal radio messages`), read what matters (`fractal radio read <uuid>`),
reply only where a sender is blocked on you, and carry every directive that
bears on planning into the notes below.

Your brief froze at dispatch -- no merge, no resync: upstream movement
reaches you only through NODE.md, which you re-read every step. Confirm
every input the Instructions name is present at its named path and
unchanged -- read the artifact itself (row counts, headers, the pinned
commit resolving via `git cat-file -e {{pin}}` where one is named), never
a recollection of it -- and confirm the worktree is committed-clean
(`git status`). Present and unchanged: note exactly that and move on. A
missing, moved, or altered input is a fail-loud stop: park it at the top of
the notes as PLAN's only business, radio your parent now, and pose no
computation over inputs the brief does not warrant.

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
