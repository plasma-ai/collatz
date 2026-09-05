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
`fractal/manual/nodes/steps.md`; a steer that cites neither is designed from memory.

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
  pins are the canon's, fixed per `fractal/manual/nodes/steps.md`: every seat deploys
  from its template step file carrying its pinned agent and model -- no menus,
  no per-child seat choices, nothing yours to pre-bake.
- Crew children are seeded from the crew template: `--template=fractal/nodes/crew`,
  read at your branch tip (fractal prints a notice when the root's copy
  differs, naming the `@main` form that reads it), never `--inherit` of a
  surface the template carries -- fractal refuses the rival source, and caps
  and NODE.md are always yours to set. A child that will run as a leaf is
  spawned `--exclude=steps/07-MANAGE.md` (MANAGE is structural: required unless
  leaf) and keeps every other step -- the trim is recorded in its
  `_template.toml` and honored by `node diff` and `node reseed`, and it is the
  only legal trim on a crew child; the template's preset already locks a leaf
  down (`max_depth`/`max_children`/`max_descendants` 0), so a steering child
  gets its allowance as explicit flags. Different-kind children are never
  seeded from your own surfaces: a scout is `--template=fractal/nodes/scout`, and every
  other child is `--template=fractal/nodes/steward_<profile>` (verify, kernel, compute,
  general -- the profile fills baked in; verify commissioning still routes
  through `fractal/manual/nodes/verify.md`). The seed is immutable to the child, so a
  wrong seed can only be fixed here -- `node init --reset` before start or
  kill-and-respawn, never patched in place; a canon revision reaches a stopped
  child through `node reseed`.
- Author each child's values fresh per `fractal/manual/nodes/node_authoring.md` and its
  template's README, and pass the TOML file as `--values`: separate `go`,
  `mission`, `role`, `budget`, `foundations`, `radio_wiring`, and `completion`
  inputs, plus a steward's `work_statement`, `execution_brief`, `write_surface`,
  and `artifact_requirements`. Foundations are ledger-row pointers, never
  copies; the ledger row always wins; cite, never re-prove. `--pin` carries a
  frozen artifact's commit. Required inputs have no dummy defaults: supply
  them all before init. The template owns headings, quotation framing, and
  fixed guidance; values are literal data and are never rendered again.
  The compact seed block and commission-derived authorization rule ride the
  template NODE.md. Check that the actual commission authorizes its required
  private branch commits; a copied template is not an authorization grant.

**Verify every spawn before booking it.** For each child spawned this
iteration:

1. `fractal node diff <child>` exits 0 -- the deployed steps, scripts, skills,
   and agent files are byte-equal to the recorded template rendered with the
   recorded values, the compact seed block included, and a leaf's trim is the
   recorded `--exclude`. Then open the step files and look: EVERY step carries
   explicit `agent:` and `model:` frontmatter, and on crew children the
   attack-chain triple reads exactly `codex`/`gpt-5.6-sol` (ATTACK-I),
   `claude`/`claude-opus-5` (ATTACK-II), `claude`/`claude-fable-5` (ATTACK-III);
   any other reading is a defective template, fixed at `fractal/nodes/` and
   re-spawned, never patched in the child.
2. Codex wiring, on codex-backed children -- every child has one: crew
   children's ATTACK-I, the scout's EXPERIMENT, and every steward's EXECUTE
   all pin `agent: codex`: the diff above covers `.codex/math_prompt.md` and
   `.codex/config.toml`; still open `config.toml` and confirm
   `model_instructions_file = "math_prompt.md"` sits ABOVE the first
   `[section]` header -- below it the key lands inside that table,
   silently names nothing, and the child attacks on the stock persona. Codex
   fail-closes on a missing file; only the bytes tell you which failure you
   have.
3. NODE.md carries the commission-derived authorization rule and the commission
   supplies its actual grant; local campaign mode is enabled. Confirm a
   non-empty Completion Requirements section, the foundations pointer block, a
   Mission that opens with the sponsor's go message verbatim, and every term
   the commission orders into the seed (the escalation term; any rider, door,
   or map term the child is owed) -- grep each term by name. The template
   bytes are proved by the harness's own diff; these terms are filled fresh
   into every sheet, so a term carried on one seed and dropped from the next
   is exactly the defect the byte-compare cannot see.
4. The cap and timeout are recorded on disk: the child's `fractal node list` row
   shows its cap, and its fractal config carries the step timeout -- read them
   there; recalling the init command you just ran is not a check.
5. On any child commissioned on a named approach, its durable mathematical
   description is linked from `collatz/research/`, with its support, limits,
   and open question clear before `node start`. The commission specifies the
   child's deliverable and acceptance bar privately. Funding does not create a
   corpus status or require a lead/route/door directory change.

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
