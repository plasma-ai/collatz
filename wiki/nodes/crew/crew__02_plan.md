---
name: nodes/crew/crew__02_plan
desc: |
  The planning step of the crew loop — it spot-checks PREPARE's deltas
  brief and settles parked conflicts, frames the iteration's attack pose
  lens-first, reconciles foundation ledger rows live, decomposes aloud,
  prices the fixed loop's two ledgers, and writes the delegation
  contract ATTACK-I runs on cold.
tags: []
sources: []
created: 2026-07-24T22:46:06Z
updated: 2026-07-24T22:46:06Z
---

# nodes/crew/crew__02_plan

Third step of the crew loop, deployed as `02-PLAN.md`. It runs attached on the
attached thread, pinned `agent: claude`, `model: claude-fable-5` — the seat
where the loop's judgment concentrates; the pin is fixed per
[[nodes/steps|steps]]. It receives the detached 00-PREPARE's deltas brief and
runs immediately before the detached 03-ATTACK-I, which reads this iteration's
plan files in `$PLANS_DIR` cold (the files headed with the current `$ITER_REF`)
— so this step must leave a posed attack problem among them, every iteration.
The step is lens-first by design: a hedged pose buys a hedged attack and an
unverifiable claim, so the lens is forced sharp before any compute is priced —
and when the posed sub-problem targets a named classical object, the literature
survey runs here, at PLAN time, so the attack targets the published frontier
rather than a self-derived baseline. The loop it aims is fixed — the nine steps
and their pins are [[nodes/steps|steps]]'s doctrine — so the plan prices
magnitudes, never shapes. The fenced block below is the deployable step file,
byte-exact. The deployable step file is `nodes/crew/steps/02-PLAN.md`, a surface
of the crew template fractal reads at the child's fork commit
([[nodes/node_types|node_types]], Deploying step files); this page is that
file's doctrine, and a change to the step lands in both in one commit.
