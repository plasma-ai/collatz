---
name: calibration
desc: |
  Recorded burn calibration for pricing fan-outs, and the standing
  salvage state the next PLAN must adopt: ungraded weave backlog and
  mineable killed-agent transcripts.
created: 2026-07-29T15:16:23Z
updated: 2026-07-29T15:16:23Z
---

# calibration

## Fan-out burn (recorded, replaces the PRIOR)

- opus-5 at effort max under fleet load: ~$13–15 PER AGENT (the
  node_authoring PRIOR of ~$9.2/agent is 2.2× too light on this box).
  A width-6 fan-out alone ≈ $80–90 — it consumed nearly the whole
  $100/iter cap at SURVEY and forced a salvage stop with 4/6 agents
  killed pre-report. Price width 5 at ~$75 fan-out line, or negotiate
  the per-iter cap with the parent before width 6.
- Agents write reports ONLY at the very end (~50+ min wall under load);
  mid-run file silence up to 15 min is normal (long single API turns).
- Polling the journal with timeout-bounded tail costs ~$0.2–0.5/poll;
  the big spend jumps are the agents' completed rounds landing.

## Standing salvage state (adopt grade-first at next PLAN)

- Ungraded backlog: `tmp/survey/LEADS.md` (weave of run wf_1e6cc27a-95f)
  + two full reports on disk: `tmp/survey/02_entropy_value_complexity.md`,
  `tmp/survey/06_foreign_kill_shapes.md`. Both strongest-lead lines are
  reformulation-shaped (reset-chain transience; occupancy capacity
  shave) — grade them first.
- Four killed agents (angles 01, 03, 04, 05) left full deep transcripts
  (~540–600KB each) at the transcript dir recorded in LEADS.md — MINE
  them with cheap readers next iteration instead of re-running angles.
- EXPERIMENT stood down this iteration (budget); no probes run, no
  verdicts exist.

## Pin finding (verified; explains the burn)

- The Workflow tool did NOT honor the model pin on this box: all six
  agent() calls requested model 'opus' (agent meta.json files in the run
  dir: {"model":"opus"} x6), but recorded per-message rows in the landed
  transcripts show serving model claude-fable-5 uniformly. Consequence:
  fable-5 billing, hence ~$13-15/agent vs the $9.2 opus PRIOR. Radioed to
  the parent; until resolved, price any fan-out at fable-5 rates AND check
  recorded rows at weave time. Quality floor not breached (fable-5 is the
  higher tier), but pin evidence per the workflow skill cannot currently
  be satisfied as written.

## Tranche state (recorded at iteration close)

- Iteration spend ran to the ~$100/iter cap (fan-out overshoot; REVIEW
  squeezed to ~$4 — grading completed at COMMIT instead). Tranche after
  this iteration: ~$95-99 remaining, reserve ~$20. At RECORDED burn a
  full-width fan-out iteration (~$110+) does NOT fit under the $100/iter
  cap with grading tail. Next iteration MUST be the no-launch shape:
  grade-first adoption is done; the priced work is (a) mine the four
  killed-agent transcripts with cheap readers, (b) run the two
  pre-registered probes (reset-law re-verify script; occupancy null-model
  probe), (c) file mintable notes. That shape fits in ~$30-50. A new
  fan-out needs the parent to raise the iter cap or accept width 4-5 at
  fable pricing.
