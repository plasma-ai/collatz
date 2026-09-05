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
because a detached session never weaves into REVIEW's. The deployable step file
is `fractal/nodes/scout/steps/04-EXPERIMENT.md`, a surface of the scout template
fractal reads at the child's fork commit ([[nodes/node_types|node_types]],
Deploying step files); this page explains that file's purpose. Keep the source
and the relevant guide consistent when behavior changes.
