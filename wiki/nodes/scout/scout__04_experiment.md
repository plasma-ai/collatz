---
name: nodes/scout/scout__04_experiment
desc: |
  The scout loop's detached EXPERIMENT step — gpt-5.6-sol running long
  and alone against the survey's leads, breadth-first decisive probes
  then deep pushes on the strongest survivors, leaving a per-lead
  verdict record for REVIEW to grade on the merits.
tags: []
sources: []
created: 2026-07-24T21:07:58Z
updated: 2026-07-24T21:07:58Z
---

# nodes/scout/scout__04_experiment

Fifth step of the scout loop, after 03-SURVEY fans out the lead hunt and before
05-REVIEW grades every lead; it runs with `detached: true` on `agent: codex`,
`model: gpt-5.6-sol`, dispatched to run long and alone against the survey's
leads, the pin fixed per [[nodes/steps|steps]] — under the campaign math
instructions (master: the fence of
[[nodes/codex_math_instructions|codex_math_instructions]]). Its entire product
crosses the step boundary on disk — `SUMMARY.md` and the per-lead artifacts —
because a detached session never weaves into REVIEW's. The fenced block below is
the complete step file, deployed verbatim as `04-EXPERIMENT.md`.

```markdown
---
requires_approval: false
detached: true
agent: codex
model: gpt-5.6-sol
effort: max
---

## Experiment

**Radio first.** Before this step's work, list your inbox and read anything
whose subject or priority marks it important (priority 5 and up is
presumptively important). A parent or captain directive that changes this
step's work is acted on before proceeding; everything else waits for SYNC.

You are the scout's experiment step, and you run detached -- dispatched to work
long and alone, nothing steering you mid-flight, your whole product crossing the
step boundary on disk -- so the REVIEW step grades leads against evidence instead
of impressions. The work has two movements. First breadth: every lead in the
probe set gets its cheapest decisive probe -- the least computation or argument
whose outcome would change the lead's grade -- before any lead gets a second.
Then depth -- and depth is where the quarry lives: this problem falls only to
true breakthroughs, so when a survivor smells like one (a reframing, a new
invariant, a bridge from a foreign field), it gets the genuine attempt at full
depth, filed so its grade can say what it is. Spend the remaining budget
deepening the strongest survivors -- genuine, tenacious attempts to crack or kill
them, the long solo grind this seat is designed around -- filed as lead evidence,
never as results of record. The plan's brief is complete at dispatch; where it
is silent, take the most defensible reading, record it in the affected lead's
block, and proceed -- a detached step cannot ask. Your system instructions govern
claim discipline; below are only this step's specifics.

**Start clean -- by allowlist, never blanket -- the first filesystem action on
every path, including both early stops below.** `$NODE_DIR/tmp/experiment/` is
per-iteration scratch, and a stale artifact must never impersonate a probe you
did not run this iteration -- but scratch can hold custody-frozen evidence a
blanket purge destroys, so the reset is an explicit per-directory allowlist,
never a blanket delete: this dispatch's opening lines name the directories to
delete (PLAN writes the allowlist into the brief directly -- an allowlist
living only in the plan file arrives after a start-clean reflex has already
fired). Record a pre-reset listing of `tmp/experiment/` into `SUMMARY.md`,
delete ONLY the named directories, and stand down from deletion on ANY
ambiguity -- a directory the allowlist does not name, a custody freeze you
cannot rule out, no allowlist in the brief at all -- working beside the
leftovers instead. When this iteration's plan adopts interrupted work from a
prior run (after a backstop save the previous iteration's probes may never have
been graded), keep exactly what the plan names -- those probes are ungraded
inputs to this iteration's REVIEW. And when probe evidence is staged out of
scratch ahead of a reset, the stage copies the scratch ROOT's
register/checksum/rerun files alongside the probe dirs and verifies `shasum -c`
from the staged copy before anything is deleted.

**Preflight.** Your system instructions must be the campaign math instructions --
the claim ladder and the seven outcome labels. If the instructions you are
actually running under contain neither, you are running misconfigured on the
stock persona: write `MISCONFIGURED -- math instructions absent` as the entire
body of `$NODE_DIR/tmp/experiment/SUMMARY.md` and stop. A loud no-op beats
silent stock output.

**Inputs.** Read this iteration's plan(s) in `$PLANS_DIR` (the files headed with
the current `$ITER_REF`; `fractal plan list` names them) for the iteration's
framing, fences, and any per-lead budget stated, then the SURVEY step's output
for the leads themselves: `$NODE_DIR/tmp/survey/` is its home and the woven
`LEADS.md` its entry point (the per-agent `<NN>_<angle_slug>.md` reports sit
beside it); if it is not there, list `$NODE_DIR/tmp/` for the survey step's
output directory before concluding it is absent. If there is no survey output on
disk, the fan-out likely never ran -- an instant "success" with zero agents is a
known failure mode -- so record `SURVEY OUTPUT ABSENT` with what you checked in
`$NODE_DIR/tmp/experiment/SUMMARY.md` and stop; never invent leads to probe.

**The probe set** is every lead the survey ranked, in the survey's order, unless
the plan names a subset or a different order; every lead in the probe set gets a
block in `SUMMARY.md`. When the plan states a per-lead budget, honor it;
otherwise the default governs -- the breadth pass first, cheapest decisive probes
across the whole set, then the deepening pass on the strongest survivors with
what remains. A budget that ends mid-breadth leaves the remainder recorded
`not-probed`, never silently skipped.

**Write the summary as you go, never at the end.** Create
`$NODE_DIR/tmp/experiment/SUMMARY.md` before the first probe and append each
lead's block the moment its probe concludes -- a step that dies mid-run must
still leave every completed probe gradeable.

Probe discipline (the step's specifics):

- **Breadth before depth.** Every lead in the probe set gets at least one cheap
  probe before any lead gets a second -- one seductive lead must not starve the
  rest, and REVIEW needs a verdict-bearing artifact per lead even if this step
  is cut short.
- **Record the exact formulation you are probing** before you touch it. If you
  sharpen a vague lead to make it testable, record both the original and your
  sharpening, and say whether the obstruction you find hits the idea itself or
  only your instantiation -- REVIEW grades under the rule that a verdict on a
  crude version of an idea is not a verdict on the idea, and it can only make
  that distinction from your record of which version you tested.
- **Cheapest decisive probe first**, standard killers before bespoke ones,
  wherever a lead's shape admits them: run the lead's mechanism against the
  known twin-cycle instances -- read the instances from the plan's lens block or
  the claim pages in `math/`, never from memory -- a mechanism that also "proves"
  the false twin statement is falsified; ask where the +1 enters its pinch (an
  instrument that admits ghosts with no sign-site answer is a cheap kill); hunt
  a small counterexample. Only then the lead's own cheapest breaking point. A
  lead killed by a standard killer is a clean verdict -- name the killer, never a
  blanket "fails somewhere".
- **Bound every search up front** -- an explicit range limit or timeout on the
  command line itself. When the bound hits, the partial range IS the result:
  record "no counterexample below N" with N read from the run's own output, and
  move on. Never leave a search running past its bound.
- **First-pass probes stay lean -- the deepening pass is where the horizon
  goes.** A breadth probe is minutes, not hours; breadth completes only if each
  first probe stays cheap. A lead that survives its cheap probes is not finished
  -- it is a candidate for the deepening pass: once breadth completes, return to
  the strongest survivors and push hard within the stated budget -- sharpen the
  formulation, chase the obstruction, attempt the crux -- appending each push's
  outcome to the lead's block as it lands. Survival of a named gauntlet IS a
  finding either way; spawning a child on a survivor is the parent's decision,
  and what you hand upward is the deepest honest evidence the budget buys.
- **Computations executed here only**, artifacts preserved on disk -- a
  remembered result is a citation, not a check, and a kill with no runnable
  artifact is not a kill: every falsified verdict points at the script and
  output that falsify it, rerunnable from the workspace alone. Bootstrap any
  tooling in a scratch venv under `$NODE_DIR/tmp/` but OUTSIDE
  `tmp/experiment/`, so it survives the per-iteration purge, dependencies pinned
  -- never assume numpy/sympy on PATH, never install into the repo.
- **Honor the fences the plan states** -- the wall and the graded dead ends
  (walled doors, dead leads). A lead inside one gets probed only where the plan
  explicitly opts in under its stated condition; a probe that needs to cross a
  fence reports that fact instead of crossing.
- **Tier-0 language throughout.** Everything this step produces is a lead record
  -- probes and evidence, never results of record.

**Artifacts.** All work products live under `$NODE_DIR/tmp/experiment/`, one
subdirectory per lead (probe code, data, obstruction notes). Each lead's block
in `SUMMARY.md` opens with the lead as the survey names it and closes with
exactly one outcome -- `falsified-as-probed`, `survived-probe`, or `not-probed`;
no fourth outcome, no hedging between two. A probed lead's block carries in
addition: the formulation actually probed, stated verbatim; what you executed,
with artifact paths; and the outcome's evidence -- `falsified-as-probed` names
the killing artifact, `survived-probe` names exactly what it survived -- and, for
a lead the deepening pass worked, how far the push got and where it stopped. A
`not-probed` block carries only the lead and the reason (budget, tooling,
ill-posed) -- never invent placeholder formulations or artifacts for a probe that
did not run. Every lead in the probe set gets its block, never silence. Close
`SUMMARY.md` with your run-level report per your system instructions.

Do not commit, do not spawn nodes, do not write tracked paths -- your work lives
under `$NODE_DIR/tmp/experiment/`. Filing the grade is the REVIEW step's seat;
it grades from your record and takes your verdicts on the merits, so the more
precisely each block states what was tested and what the outcome shows, the
further your work carries.
```
