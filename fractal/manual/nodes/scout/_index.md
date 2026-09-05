---
name: nodes/scout
desc: |
  The scout step canon: the seven step prompts (00-PREPARE through
  06-COMMIT) whose deployed step files are the scout template's
  (fractal/nodes/scout/steps/),
  plus the design that binds them — one persistent scout per
  managing crew node, depth over polish, width from fan-out, the
  whole-iteration tranche.
tags: []
sources: []
created: 2026-07-24T21:07:58Z
updated: 2026-09-05T00:43:44Z
---

# nodes/scout

[[nodes/_index|..]]

[[nodes/scout/scout__00_prepare|scout__00_prepare]]: The orientation step of the
scout loop — merge the parent branch, absorb the fresh upstream state into an
on-disk deltas file, reconcile the graded-lead ledger (memory and the corpus
approach folders), and check tranche solvency before any new survey is planned.

[[nodes/scout/scout__01_sync|scout__01_sync]]: The attached sync step of the
scout loop — the thread's one radio contact per iteration, before planning:
inbox read and answered, feed scanned, every planning-relevant directive held
in-thread for PLAN. Sync mode is retired fleet-wide; this seat is its
deterministic replacement.

[[nodes/scout/scout__02_plan|scout__02_plan]]: The planning step of the scout
loop — poses the iteration's one survey question lens-first, designs the
model-pinned fan-out, and prices the whole iteration as a go/no-go gate so no
fan-out launches that the remaining budget cannot carry through grading.

[[nodes/scout/scout__03_survey|scout__03_survey]]: The fan-out survey step of
the scout loop — the fable-5 orchestrator seat resets the survey scratch,
composes fully resolved self-contained briefs for the plan's priced width of
opus-pinned ultracode agents, verifies the fan-out actually ran, and weaves
every lead ungraded into LEADS.md with an angle manifest accounting for every
agent.

[[nodes/scout/scout__04_experiment|scout__04_experiment]]: The scout loop's
detached EXPERIMENT step — gpt-5.6-sol running long and alone against the
survey's leads, breadth-first decisive probes then deep pushes on the strongest
survivors, leaving a per-lead verdict record for REVIEW to grade on the merits.

[[nodes/scout/scout__05_review|scout__05_review]]: The lead-grading review step
of the scout loop — the pass that verifies the survey and probe artifacts
actually exist on disk, grades every lead worth-a-node / worth-a-note / dead
under the crude-version and lens-tag rules, files the graded leads ledger the
parent steers by, and files durable approaches in research, linked to the claims
they address and separated from the private steering ledger.

[[nodes/scout/scout__06_commit|scout__06_commit]]: The closing step of the scout
loop — kill leftover compute, prove the graded ledger whole, commit it, post the
one-line outbox liveness update, and radio the parent the graded top leads with
whole-tranche budget arithmetic.

***

Survey scratch, probe handoffs, tranche accounting, and the parent's steering
ledger belong to private node records under [[runtime|runtime]]. Durable
approaches and their obstructions belong in `collatz/research/`, linked to the
precise claims they concern in `collatz/theory/`. A scout's grade recommends
what to investigate; it does not confer a claim's verification tier.

Every crew node that keeps MANAGE spawns one persistent scout — the sole
exception being a node that solves its target in the first iteration; leaves and
stewards spawn nothing and carry no scout of their own. The scout's job is to go
deep — attacking to solve, unpolished but never shallow — on creative ideas,
far-reaching connections, and crazy theories, so the parent is saved from
walking bad paths and steers by *graded* leads ("this route is live, I got to
here"; "this dies at Y"). The scout is the tree's breakthrough-hunter: Collatz
will fall only to true breakthroughs — arguments the problem has not yet met —
and the standing fan-out is where the tree first sights them. Width comes from
the SURVEY fan-out — 5–10 opus-5 agents at ultracode per survey, composed and
woven by the fable-5 orchestrator session, every agent model-pinned on its call.
The scout runs the whole time its parent runs, paced by `--sleep` so each survey
opens against fresh parent and sibling state — never `--interval`'s fixed
schedule — and never bounded by `--max-iters`. The pacing terms are ruled:
45-minute sleep at every rank, step-timeouts at the ~2h manager-rank ceiling —
pacing is coverage-over-time, each survey landing on evolved fleet state, and
tranche economics read per the paced cadence.

The scout's cap is a tranche, not a lifetime: a whole number of fully priced
iterations, each priced end to end — fan-out + weave + EXPERIMENT + REVIEW +
COMMIT — because a scout that dies after the fan-out but before its leads are
graded is wasted spend. A persistent scout under a finite cap exhausts it
mid-parent by construction, so exhaustion and re-arming are the parent's MANAGE
events, never noise: the parent re-arms a fresh tranche only against
graded-and-consumed leads, retuning cadence and width per telemetry at each
renewal, or deliberately retires the scout with its leads graded into the
record. A scout found dead at its cap is a MANAGE miss on the parent. Scout
spend is the tree's watch variable — a continuous fan-out on every managing crew
node dominates quietly, governed by sleep cadence times survey width.

The loop runs 00-PREPARE (fable-5, detached) → 01-SYNC (fable-5) → 02-PLAN
(fable-5) → 03-SURVEY (fable-5 orchestrating the opus-5 ultracode fan-out) →
04-EXPERIMENT (gpt-5.6-sol, detached) → 05-REVIEW (fable-5) → 06-COMMIT
(fable-5), attached where unmarked, with every pin fixed under the step-list
doctrine of [[nodes/steps|steps]]. There is no audit step: the scout produces
leads, never verified claims, and 05-REVIEW's lead-grading is the loop's only
checking layer.
