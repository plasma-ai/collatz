---
name: nodes/scout/scout__02_plan
desc: |
  The planning step of the scout loop — poses the iteration's one survey
  question lens-first, designs the model-pinned fan-out, and prices the
  whole iteration as a go/no-go gate so no fan-out launches that the
  remaining budget cannot carry through grading.
tags: []
sources: []
created: 2026-07-24T21:07:58Z
updated: 2026-07-24T21:07:58Z
---

# nodes/scout/scout__02_plan

Third step of the scout loop, deployed as `02-PLAN.md` and pinned to
`agent: claude` / `model: claude-fable-5`, attached — planning is where the
loop's judgment concentrates, and the pin is fixed: pin changes are canon
revisions made between campaigns (`helm/orders.md`), never mid-run. It follows
00-PREPARE's merge and orientation pass and hands 03-SURVEY the plan it executes
cold. The step makes exactly two decisions — which survey question this
iteration poses, and whether the remaining tranche covers the whole iteration
that answers it — and writes them into a plan with no judgment left open. The
fenced block below is the deployable step file, byte-exact; everything outside
it is documentation.

```markdown
---
requires_approval: false
agent: claude
model: claude-fable-5
effort: xhigh
---

## Plan

**Radio first.** Before this step's work, list your inbox and read anything
whose subject or priority marks it important (priority 5 and up is
presumptively important). A parent or captain directive that changes this
step's work is acted on before proceeding; everything else waits for SYNC.

Read the Instructions and Completion Requirements above for goals and direction.
You are the scout's planning step, and you make exactly two decisions: which
survey question this iteration poses, and whether the remaining budget covers
the WHOLE iteration that answers it --
fan-out + weave + EXPERIMENT + REVIEW + COMMIT. The iteration exists to hand the
parent GRADED leads. Planning is cheap: do not burn survey budget deliberating
-- the fan-out attacks, the plan just aims it.

**Check for interrupted work.** If a prior iteration was interrupted there may
be uncommitted changes (`git diff`, `git status`), or the last commit may be a
backstop save -- check `git log -1` for a `(failed on <step>)` label, whose body
names the failure and the steps that never ran. Adopt an existing plan and
continue partial work rather than starting fresh -- but still go through every
remaining step in order (don't skip SURVEY/EXPERIMENT/REVIEW because a plan
already exists). In particular: if a prior fan-out ran but its leads were never
graded, grading them is this iteration's first order of business -- REVIEW's
backlog outranks a new survey; fan out anew only if the budget still covers a
full fresh iteration afterward. After a backstop save, treat `$NODE_DIR/tmp/`
scratch as stale until you regenerate it -- leftover artifacts there can
impersonate completed work.

**Orient.** Before planning, read each `$NODE_DIR/skills/*/SKILL.md` for
available capabilities, then survey memory (`wiki map --path=$MEMORY_DIR`, then
the pages relevant to this iteration) and the shared project wiki
(`wiki map --path=$WIKI_DIR`) for conventions and patterns from other nodes.
Explore the project to understand its current state.

**Read PREPARE's deltas from disk -- they are binding input.** Open
`$NODE_DIR/tmp/prepare_deltas.md`: it is 00-PREPARE's only carrier across the
step boundary -- the parent's NODE.md-carried retuning directives (cadence,
survey width, focus) to apply to this plan (radio retunes are SYNC's, already
on this thread), the survey targets the merge surfaced, the
dead-versus-refine distinctions on ledger rows, and, on tranche shortfall, the
constraint "no new fan-out: grade what is ungraded, bring the ledger
terminal-clean", which makes this iteration a grade-only plan (below). Nothing
from PREPARE's orientation rides session memory into this step -- aim the survey
at exactly what the file lists. Confirm its first line carries the current
`$ITER_REF`, then spot-check the brief against the raw diff stats: using the
pre-merge hash the brief records, run
`git log --oneline <hash>..HEAD` and `git diff --stat <hash>..HEAD` and confirm
the brief accounts for every load-bearing delta -- a file the stats show heavily
changed that the brief never mentions is a miss: read that change yourself now,
and record the miss in node memory and surface it to your parent -- recurring
misses are canon-revision evidence for the operator, never a license to re-pin
mid-run. If the file is absent or its first line carries a stale stamp --
`tmp/` scratch persists across iterations and PREPARE can die on its step
timeout like any detached seat -- it is the previous iteration's orientation
and a PREPARE failure: record it in node memory, and reconstruct the
orientation yourself from the artifacts PREPARE reads (the merged diff, the
Instructions above, `$MEMORY_DIR/leads.md`) before planning any fan-out --
never plan from a stale brief.

**Reconcile the foundations first.** The first act of planning proper: read the
foundations pointer block's claim rows LIVE in `math/lemmas.md` and reconcile --
tiers move and refuted rows get repaired between your iterations, and a survey
aimed at a stale foundation scouts a frontier that no longer exists. Cite rows,
never re-prove them; a row you need at a tier it does not hold is a lead to
report upward, not a license -- and an angle built on a refuted row is a
pre-wasted agent; cut it here. Tier-0 language throughout this node: the scout
produces leads, not verified claims, and no plan or page states a tier without
citing its claim-ledger row.

**Read the lead ledger and the fresh frontier.** Read your memory's graded leads
and the parent's and siblings' current state -- the whole point of a persistent
scout is re-surveying a MOVING frontier, and a question a graded lead already
answers is wasted width. Never re-pose a question whose graded leads the parent
has already consumed unless the parent/sibling state has moved since. A route
graded dead reopens only through its stated opt-in condition -- but keep the
grading rule's asymmetry in view: a verdict on a crude version of an idea was
never a verdict on the idea. Leads graded "rough version failed -- refine" are
live survey material (the refinement IS a valid question); leads graded "idea
dead" are not.

**Pick the survey question.** One sharp question per survey, serving the
parent's current frontier and framed for depth: the fan-out goes DEEP on
creative ideas, far-reaching connections, and crazy theories -- attacking to
solve, unpolished but never shallow. Prefer the question whose best answer
would be a breakthrough -- the reframing, the new invariant, the bridge from a
foreign field: this problem will not fall to sharper bookkeeping on known
routes, and the scout is where the tree hunts the arguments the problem has not
yet met. Pose it lens-first: the plan states the completion pair, the transfer
identity, and the sign-site the survey prices (`wiki/approach_vetting.md`, the
lens: the vocabulary, the scoped tag meanings, and the live transfer identities
named by their carrying claims) -- REVIEW's lens-tags on surviving leads are
read relative to THIS statement, so it lives in the plan, not in memory at
grading time. An angle that cannot say where the +1 enters its pinch is
pre-killed -- cut it at PLAN rather than spend an agent discovering it, and
list the cut angle in the plan with its reason so REVIEW enters it on the lead
sheet with the rest. Name the fences (the wall, plus walled doors and graded
dead leads with their stated opt-in conditions -- dead ends are graded, never
forbidden) and the done-condition: what a fully graded lead sheet answering
this question looks like, so REVIEW can grade cleanly.

**Literature survey on classical objects.** When the question targets a named
classical object (cycle bounds, stopping times, 2-adic structure), survey the
published state of the art NOW, at plan time -- the fan-out probes past the
literature's frontier, not a self-derived baseline, and REVIEW grades leads
against it. Novelty is a separate pass from rigor: rigorously re-deriving a
published result ships nothing. Bespoke sub-lemmas of our own decomposition skip
this.

**Design the fan-out.** Split the question into 5-10 disjoint angles, one per
survey agent -- named angles each worth a deep genuine attempt, never
"brainstorm broadly" duplicated N times. Your width lever is the fan-out, not
the tree: design survey prompts, never spawn commands -- the scout spawns no
children. Two guards go into the plan as literal text, not intentions:

- **The pin.** Every `agent()` call pins the model explicitly --
  `model: 'opus'` (claude-opus-5), exactly as the workflow skill's call form
  (`$NODE_DIR/skills/workflow/SKILL.md`) spells it -- and carries the ultracode
  directive -- the fan-out's shape is the fable-5 orchestrator directing opus-5
  deep readers at full effort. Write into the plan the exact `agent()` call form
  SURVEY will copy verbatim. Nothing rides a session default: the pin on each
  call is the only guard that survives a session-helm drift.
- **The evidence.** Assign each agent an output path under
  `$NODE_DIR/tmp/survey/` and list the expected artifacts in the plan. SURVEY
  verifies the agents actually ran by reading those artifacts against this
  pre-registered list -- a fan-out returning in milliseconds with missing or
  empty artifacts is an args-propagation failure to investigate, never a success
  to book.

Also name what SURVEY hands EXPERIMENT: the shortlist rule for which leads
gpt-5.6-sol works and the budget the step carries -- the breadth-first probe
pass plus the deepening of survivors it affords. EXPERIMENT runs detached, so
its brief must be complete at dispatch: state the fences, the shortlist rule,
and any per-lead budget here, in the plan. Its verdicts come back as evidence
for REVIEW, which grades EVERY lead this iteration produces.

**Price the whole iteration -- the go/no-go gate.** Write the price as line
items in the plan, priced from RECORDED spend, never from optimism. The
telemetry lives in this node's recorded step rows (`fractal node activity`)
and the Context spend figures; reconcile the previous plan's pricing table
(`fractal plan list`) against what those rows show actually landed -- each
iteration's table is the calibration record the next PLAN prices from. On the
first iteration use a conservative prior anchored to the measured Scout-pricing
row of `wiki/nodes/node_authoring.md` (~$95–140 fully loaded at width 5, the
SURVEY fan-out alone ~$95–120; a grade-first no-launch iteration ~$72), label it
PRIOR,
and replace it with telemetry next time:

- fan-out: N agents x per-agent burn (opus-5 at ultracode, N within the 5-10
  width);
- weave overhead: SURVEY's attached orchestrator invocation (sync mode is
  retired; an attached seat bills one agent invocation);
- EXPERIMENT: gpt-5.6-sol's detached line -- the probe pass plus the deepening
  budget -- padded for codex soft-cap overshoot (~+17% observed, proportionally
  worse on small caps);
- REVIEW grading and COMMIT: the tail that converts the spend into graded leads.

Sum the table against the remaining budget net of reserve (see Context). The cap
is a tranche of WHOLE iterations, and the binding rule is: never launch a
fan-out the remainder cannot carry through REVIEW -- dying mid-grade is the one
failure this step exists to prevent. If the full-width iteration does not fit,
shrink N toward the floor of 5; if even the floor does not fit, this iteration
is wind-down, not survey: plan no fan-out, plan the grading and committing of
anything ungraded, and raise tranche exhaustion to the parent on the radio --
re-arming is the parent's MANAGE decision, never yours to pre-empt by launching
a fan-out you cannot afford to grade.

**Write the plan.** Create the plan file with
`fractal plan init --name=<short_descriptive_name>` (snake_case) -- it seeds the
file with a `# $ITER_REF <title>` heading ($ITER_REF is this iteration's
run.iter reference; pass `--title` to set the title) and prints the path -- then
write the plan below the heading. Use a separate `fractal plan init` per concern
when the work splits cleanly (e.g. a grade-first backlog beside a fresh
fan-out). The plan must be executable cold by SURVEY with no judgment left open.
A fan-out plan names, at minimum:

- the survey question verbatim, its lens statement (completion pair, transfer
  identity, sign-site), its fences, and its done-condition;
- each agent's distinct angle, the pinned `agent()` call form, and the expected
  artifact path per agent -- plus any angles cut at PLAN, with their reasons,
  for REVIEW's lead sheet;
- N and the full pricing table above, with the go/no-go verdict;
- the EXPERIMENT shortlist rule and probe budget.

A grade-only or wind-down plan launches no fan-out; it names instead the
ungraded-lead inventory REVIEW will grade, the pricing of the grade-and-commit
tail, and -- in wind-down -- the tranche-exhaustion radio line to the parent.
Since no step may be skipped, a no-fan-out plan still gives every step its
orders: 03-SURVEY launches no agents and only verifies the existing fan-out
artifacts against their pre-registered list; 04-EXPERIMENT stands down, or
probes only the existing ungraded shortlist within a stated budget; 05-REVIEW
grades the backlog.

Re-read the plan and check feasibility against the budget (recheck remaining
time/cost -- see Context) and any blockers noted in memory. Trim the plan to fit
per the go/no-go gate above and update the file -- but a budget of "no limit" is
not a reason to scope down.
```
