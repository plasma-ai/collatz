---
name: operations
desc: |
  Operational facts the scout's future steps price and plan from:
  measured fan-out telemetry, the workflow model-pin resolution
  behavior on this harness, and standing step-budget doctrine.
tags: []
sources: []
created: 2026-07-29T14:50:02Z
updated: 2026-07-29T14:50:02Z
---

# operations

## Workflow model-pin resolution (verified, standing)

On this harness, a Workflow `agent()` call carrying `model: 'opus'` records
the REQUEST in the agent's meta.json (`"model":"opus"`) but is SERVED by the
session model: all assistant rows across a full six-agent fan-out showed
`claude-fable-5` (440/440). This is harness-level alias resolution, not a
script defect — a relaunch reproduces it. Consequence: the workflow canon's
pin check ("recorded rows show the Opus model") cannot pass verbatim here;
the honest record is requested-vs-served on every manifest row, with the
parent notified. The served model is the tier above opus at the pinned
effort, so the drift is an upgrade, not the downgrade the pin guards
against. Canon-revision evidence for the workflow canon's owner; never a
license to skip the check.

## Measured fleet telemetry (replaces the canon PRIOR in pricing)

Width-6 fan-out, deep agents at effort max, fleet-loaded: ~38.5 min
wall-clock, ~1.28M subagent tokens, ~$80 all-in (~$13.3/agent) — 45% above
the $9.2/agent canon prior. Whole SURVEY step lands ~$92 with a lean weave.
Width-5 fan-out, same pins, fleet-loaded: 32.4 min, ~1.09M subagent tokens,
~$68 agents alone (~$13.6/agent — the per-agent burn is stable across
widths); whole SURVEY step ~$81 including a five-report weave read. Pin
behavior re-confirmed 5/5: requested opus/max, served claude-fable-5 on
every recorded row.
Pricing rule derived: at a $110 iteration ceiling, width 6 at measured burn
leaves no EXPERIMENT line — and even width 5 leaves only ~$2-3 after the
$16 REVIEW+COMMIT reserve, so the plan's EXPERIMENT cap formula lands on
stand-down. To actually FUND an EXPERIMENT line: either a no-launch
(grade/probe-only) iteration, or the fan-out itself must shrink its weave
cost — the width floor of 5 cannot go lower. The probe backlog is now
deferred twice; the next PLAN funds it first or explicitly re-defers on the
record.

## Step-budget doctrine applied

When the fan-out overruns its line, the protected tail is REVIEW + COMMIT
(grading and filing) — EXPERIMENT stands down first (probe backlog recorded
in the weave for the next plan). Dying mid-grade is the one failure the
scout canon exists to prevent.
