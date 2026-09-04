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
it is documentation. The deployable step file is `nodes/scout/steps/02-PLAN.md`,
a surface of the scout template fractal reads at the child's fork commit
([[nodes/node_types|node_types]], Deploying step files); this page is that
file's doctrine, and a change to the step lands in both in one commit.
