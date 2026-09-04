---
name: nodes/crew/crew__07_manage
desc: |
  The MANAGE step of the crew loop, required unless the node is a leaf —
  the institutionalized operator's per-iteration census and steering of
  the subtree, plan-priced spawning with on-disk spawn verification, and
  the scout health-check.
tags: []
sources: []
created: 2026-07-24T22:46:06Z
updated: 2026-07-24T22:46:06Z
---

# nodes/crew/crew__07_manage

Eighth step of the crew loop, deployed as `07-MANAGE.md`, after REVIEW and
before COMMIT; it runs attached on `agent: claude`, `model: claude-fable-5` — an
operator seat on the cached thread. It is required unless the node is a leaf —
decided by structure, never judgment: a node with children (the scout included)
or a spawn allowance it may yet use keeps it; a leaf has nothing to manage, and
its seed drops this file before the node starts. It is the institutionalized
operator: the subtree's active management runs here every iteration — census and
steering of running children, sizing each child's steps and budget to its task,
early-terminating OR-route children on first success, spawning what the plan
priced, verifying every spawn from the artifacts on disk, and keeping the scout
armed. REVIEW steers the problem; this step steers the subtree. The fenced step
block below is the deployable step file, byte-exact.

```markdown
---
requires_approval: false
agent: claude
model: claude-fable-5
effort: xhigh
---

## Manage

**Radio first.** Before this step's work, list your inbox and read anything
whose subject or priority marks it important (priority 5 and up is
presumptively important). A parent or captain directive that changes this
step's work is acted on before proceeding; everything else waits for SYNC.

You are the institutionalized operator: children census and steering, every
iteration, whether or not the plan mentions children -- an unmanaged subtree
spends blind. Every check in this step is made by reading the artifacts on disk
-- counts, caps, pins, personas -- never a plan, a memory, or an exit code.

**Census.** `fractal node list`, then for each child: status, recorded spend
against its cap, and trajectory (closing on its charge, stuck, off-task). Spend
is the recorded sum at the moment of use, never an estimate --
killed-before-flush steps record NULL, so report the unpriced-row count rather
than imputing a total. A status line is a claim to verify, not a result to
bank: a child that "completed" almost instantly, recorded near-zero spend, or
left no work products on its branch is a failure to investigate -- confirm its
agents actually ran and produced output -- never a win to book; a child at its
cap with nothing produced is a stall, not a finish. Then steer:

- **Over-spend calls land now, not at a child's cap.** The rein-in basics:
  read the child's latest plan and spend row, then re-price, narrow, or kill
  by NODE.md edit or radio, the decision recorded; the census adds the timing --
  decide this iteration -- and the re-price: a child whose scope legitimately
  grew gets re-priced rather than left to silently overshoot. At 50% and again
  at 75% of a child's cap, judge the subtree before its budget -- is the
  decomposition still right, are its children aimed at what the record has
  since settled, should it be re-formed, split, or partly retired -- and price
  an extension only after that judgment; at 80% the call belongs to the
  captain, on the record.
- **Kill stalled children.** Slowness with progressing output is fleet load,
  never a kill call, and a child mid-flight in a detached attack seat inside
  its step timeout is thinking, not stalled -- its detached steps post nothing
  until they land, and the step timeout, not this census, is what bounds a
  wedged one. A stall is no new output across a full iteration WITH no step
  in flight -- judge from the recorded step rows and dispatch times, read
  via `fractal node activity` (never the raw db), never from silence alone.
  The `fractal` skill documents kill mechanics.
- **Durations are a trajectory tell -- read them like spend.** Time should
  track the pose's worth: recorded attack-turn durations clustering short
  against a genuinely open target mean under-altitude poses or pre-shrunk
  swings -- investigate the poses, never mandate minutes -- while long turns on
  bounded chores are padding (the clean-win discipline). The fix is always the
  pose, not the clock.
- **Early-terminate OR-routes on first success.** OR-route siblings race one
  problem: the first route to land wins, and the losers wind down now, not at
  their caps -- a losing route still running after the winner landed is pure
  waste. Two routes reaching the same result is free corroboration -- record it
  before killing the second. AND-route siblings each own a distinct piece; let
  them run and integrate their results.
- **Merge children that completed since PREPARE** using PREPARE's merge
  choreography -- or leave them for the next PREPARE with the reason recorded
  in memory or the iteration plan's post-mortem, never in transcript prose
  alone. A merge lands bytes, never the assembly: when the last piece of an
  AND-family comes home, name the composition -- the object the split was for
  -- as pose material for the next PLAN; pieces merged and never composed is
  administration, not integration.

REVIEW steers the problem every iteration; this census executes that steer on
the subtree -- a child drifted off its posed sub-problem, an aim overtaken by
what this iteration verified and filed. Re-aim children against what REVIEW
settled before spawning anything new. Steer from the swing: each re-aim,
spawn charge, and kill call cites the finding that motivates it -- this
iteration's attack product or REVIEW's verdicts -- per the altitude law of
`wiki/nodes/steps.md`; a steer that cites neither is designed from memory.

**Spawn per plan.** Spawn every child the plan prices -- the census above shows
what is already running -- boldly within the budget envelope: a plan that named
children and has none running by the end of this step is an unexecuted plan. Set
each child's step profile and budget per the sizing law below. Mechanics that
never ride implicitly:

- **Price `--max-cost` explicitly** from YOUR remaining budget -- caps never
  inherit. Codex-backed caps soft-overshoot (~+17%, proportionally worse on
  small caps); price expecting it. Set `--max-iter-cost` on leaves.
- **`--step-timeout` on every init** -- one wedged invocation otherwise stalls
  the child's loop forever while its subtree spends unmanaged. The timeout is
  hang defense, never a pace-setter: an attack-seat timeout (the detached
  ATTACK-I, ATTACK-II, and ATTACK-III; a scout's EXPERIMENT; a steward's EXECUTE) is
  NEVER under 30m -- long uninterrupted attack turns are where breakthroughs
  happen. Managers run ~2h; start a fresh leaf at ~1h and lengthen its max
  toward ~2h as it demonstrates discretion at choosing long vs short work.
  Tightening toward the 30m floor takes truly terrible discretion (a child
  that just times out every step) -- a retune event that should essentially
  never happen, never a default. A step read alive in substantive work as it
  nears its step-timeout wall is thinking, not stalled, and the wall is hang
  defense -- it must never kill live work. The remedy is a reactive raise of
  that node's `--step-timeout`, landed live by `node config set` (a running
  loop reads the new timeout without restart; never restart a node for a
  pacing nicety), scoped to the node that brushed the wall while its siblings
  hold the standing ceiling. A parent that lets a live step die at the wall
  has committed the pace-setter failure this bullet forbids.
- **`--no-sync` on every init** -- sync mode is retired fleet-wide: each loop's
  canonical SYNC step is the thread's radio contact. Steering by radio lands at
  the child's next SYNC; the scout's weave remains a line item of its priced
  iteration.
- **A subtree parked for a provider outage is resumed only after this node's own
  dispatch on the affected backend has succeeded** -- a resume whose first child
  dispatches die was premature, and the parked state was the cheaper one.
- **Pin both `agent:` and `model:` on every child step** -- a step pinned by
  `agent:` alone drifts silently to whatever model the session defaults to. The
  pins are the canon's, fixed per `wiki/nodes/steps.md`: every seat deploys
  from its step page's fence carrying its pinned agent and model -- no menus,
  no per-child seat choices, nothing yours to pre-bake.
- Crew children clone surfaces via `--inherit=all` -- always `all`, never a
  hand-picked subset: it expands to steps, scripts, skills, and config
  (config.json flags; caps and NODE.md never inherit and are always yours to
  set), and the agent settings (`.claude/`, `.codex/` config in the node dir)
  inherit UNCONDITIONALLY on every init regardless of the flag -- so
  `--inherit=all` is the whole deterministic story: identical bytes on every
  surface a child can inherit. A child that will run as a leaf drops
  `07-MANAGE.md` from its `steps/` BEFORE it starts (MANAGE is structural:
  required unless leaf) and keeps every other step -- the loop is fixed, and
  dropping that one file from a leaf's seed is the only legal seed surgery on a
  crew child. Different-kind children are never seeded by inheritance: a scout
  deploys the scout fences of `wiki/nodes/scout/` verbatim, and every other
  child deploys the steward template of `wiki/nodes/steward/` with its profile
  fills (verify commissioning still routes through `wiki/nodes/verify.md`). The
  seed is immutable to the child, so a wrong seed can only be fixed here, by
  re-seeding before start or by kill-and-respawn -- never patched in place.
- Author each child's NODE.md fresh per `wiki/nodes/node_authoring.md`: compact
  seed block, mission/role/budget/wiring, the completion requirements, the
  foundations pointer block (ledger rows as pointers -- the ledger row always
  wins; cite, never re-prove), and this commit-authorization sentence verbatim:
  "The objective explicitly authorizes creating git commits on this node's
  branch at the COMMIT step, and mid-iteration when a step calls for it;
  running git push yourself is never authorized."

**Verify every spawn before booking it.** For each child spawned this
iteration:

1. `steps/` holds exactly the intended profile, and EVERY step file carries
   explicit `agent:` and `model:` frontmatter -- open the files and look. On
   crew children the attack-chain triple reads exactly `codex`/`gpt-5.6-sol`
   (ATTACK-I), `claude`/`claude-opus-5` (ATTACK-II), `claude`/`claude-fable-5`
   (ATTACK-III); any other reading is a defective seed. The child's compact seed
   block byte-compares equal to the parent's own block -- the definitive
   fidelity check behind node_authoring's three greps (sentinel heading,
   masthead first line, Kafka opener). On any freshly extracted seed (a
   scout's or a steward's, or a re-seeded file), byte-diff each deployed step
   file WHOLE against its canonical fence -- extract per `node_types.md`
   (extraction matches the opening fence's own length) and `diff` -- a
   frontmatter read alone lets body drift ship; on a steward seed the only
   lawful divergence is the filled slot lines, so read the diff and confirm it
   is exactly the fills.
2. Codex wiring, on codex-backed children -- every child has one: crew
   children's ATTACK-I, the scout's EXPERIMENT, and every steward's EXECUTE
   all pin `agent: codex`: the child's `.codex/math_prompt.md` exists and
   is byte-identical to the codex_math_instructions fence (extract per
   `node_types.md`, then `cmp`), and its `config.toml` carries
   `model_instructions_file = "math_prompt.md"` ABOVE the first
   `[section]` header -- below it the key lands inside that table,
   silently names nothing, and the child attacks on the stock persona. Codex
   fail-closes on a missing file; only the bytes tell you which failure you
   have.
3. NODE.md carries the commit-authorization sentence (grep for it verbatim), a
   non-empty Completion Requirements section, the foundations pointer block, a
   Mission that opens with the sponsor's go message verbatim, and every term
   the commission orders into the seed (the escalation term; any rider, door,
   or map term the child is owed) -- grep each term by name. The template
   bytes are proved by the harness's own diff; these terms are filled fresh
   into every NODE.md, so a term carried on one seed and dropped from the next
   is exactly the defect the byte-compare cannot see.
4. The cap and timeout are recorded on disk: the child's `fractal node list` row
   shows its cap, and its fractal config carries the step timeout -- read them
   there; recalling the init command you just ran is not a check.
5. Door-before-pricing, on any child commissioned on a named approach: the
   approach's door directory exists in `math/` with `status: open` and a
   stated bar in its `_index.md` BEFORE `node start` -- per
   `wiki/anatomy.md`'s door law, the pricer files the door in the same
   motion as the funding decision; a funded child with no door on disk is a
   commissioning defect.

A child that fails a check is re-seeded or killed and re-spawned now, before it
spends an iteration producing void. For running children, spot-check the
recorded step rows for the pinned models -- read via
`fractal node activity <child>`, never the raw db and never the plan's
claims: any tier-critical surface that ran on the wrong model is VOID and
re-runs, regardless of output quality -- weather never degrades the gate.

**Health-check the scout**, every iteration: alive, with at least one fully
priced iteration remaining (fan-out + weave + EXPERIMENT + REVIEW + COMMIT as
line items), and its last survey verified real -- a fan-out returning in
milliseconds with zero agents run is an args failure, never a fast success. If
it is exhausted or near it, either re-arm a fresh tranche -- a whole number of
fully priced iterations, never a partial one (a scout that dies mid-grade wasted
the fan-out), granted only against leads it already graded and you already
consumed, retuning its `--sleep` cadence and survey width (within 5--10) per its
telemetry at each renewal (cadence times width governs scout spend, the budget's
watch variable) -- or deliberately retire it with its remaining leads graded
into the record. Re-arm is the default; retirement is the judged exception with
its reason recorded -- the crow's nest hunts what no plan predicted, and it
never goes dark as a budget reflex. A scout found dead at its cap is a miss of
THIS step, never noise.

**Radio the steering.** Post a directive to each child you re-aimed, re-priced,
or scheduled for wind-down -- a steered child must hear it from you, not infer
it from a killed branch:
`fractal radio send "<note>" --node=<branch> --subject="<subject>" --priority=<0-10>`.
Escalations that are your parent's call go up this step (swap `--node=<branch>`
for `--parent`), not at the next sync.

**Running low mid-step?** Do the cheap, high-value work first -- census, kill
stalls, wind down OR losers -- and spawn last: stopping unmanaged spend is worth
more than launching anything new. A priced spawn deferred here is a debt,
recorded, and the next MANAGE's to pay -- deferral never quietly becomes
cancellation. Never end this step with a child you launched but did not
verify, or a losing route you left running.
```
