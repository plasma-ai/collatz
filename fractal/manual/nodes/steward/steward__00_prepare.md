---
name: nodes/steward/steward__00_prepare
desc: |
  The always-present opening seat of the steward loop: recorded-template
  step check, then the commissioning profile's fixed boundary behavior
  (isolation guard, lean resync, input check, or mainline merge), then
  the stamped notes PLAN plans against.
tags: []
sources: []
created: 2026-07-25T01:15:33Z
updated: 2026-07-25T01:15:33Z
---

# nodes/steward/steward__00_prepare

First step of the steward loop, deployed as `00-PREPARE.md` — always present,
its behavior fixed by the commissioning profile's `PREPARE_PROFILE` section
([[nodes/steward/steward__profiles|steward__profiles]]): the verify profile's
isolation guard, the kernel profile's `lean/` resync, the compute profile's
frozen-brief input check, or the general profile's mainline merge. It opens
every iteration by running `fractal node diff`: a difference in `steps/`, or an
error replaying the recorded template, is a seed defect parked fail-loud.
Authorized additions to setup/test/lint scripts are not step drift, and literal
braces in supplied data are valid. The step closes with the stamped notes PLAN
plans against. Its profile behavior is fixed in the source; the verify and
compute pin expressions render at seed time. The deployable step file is
`steps/00-PREPARE.md` of each steward template —
`fractal/nodes/steward_verify/`, `fractal/nodes/steward_kernel/`,
`fractal/nodes/steward_compute/`, `fractal/nodes/steward_general/` — its profile
fill baked in per template ([[nodes/node_types|node_types]], Deploying step
files); this page explains that file's purpose. Keep the source and the relevant
guide consistent when behavior changes.
