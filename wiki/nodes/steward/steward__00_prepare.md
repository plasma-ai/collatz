---
name: nodes/steward/steward__00_prepare
desc: |
  The always-present opening seat of the steward loop: seed-integrity
  brace grep, then the commissioning profile's fixed boundary behavior
  (isolation guard, lean resync, input check, or mainline merge), then
  the stamped notes PLAN plans against.
tags: []
sources: []
created: 2026-07-25T01:15:33Z
updated: 2026-07-25T01:15:33Z
---

# nodes/steward/steward__00_prepare

First step of the steward loop, deployed as `00-PREPARE.md` — always present,
its behavior fixed by the commissioning profile's `{{PREPARE_PROFILE}}` fill
([[nodes/steward/steward__profiles|steward__profiles]]): the verify profile's
isolation guard, the kernel profile's `lean/` resync, the compute profile's
frozen-brief input check, or the general profile's mainline merge. It opens
every iteration with the seed-integrity brace grep — an unfilled slot is a seed
defect, parked fail-loud — and closes with the stamped notes PLAN plans against.
The fenced block below is the deployable step file, byte-exact — its slot line
is replaced per [[nodes/steward/steward__profiles|steward__profiles]] at seed
time, and everything else deploys verbatim.

```markdown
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

{{PREPARE_PROFILE}}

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
```
