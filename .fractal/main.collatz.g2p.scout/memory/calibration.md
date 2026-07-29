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

## Salvage state: CONSUMED

- The killed-transcript backlog is fully mined and graded; the ledger is
  terminal-clean (see leads.md). Digests remain under `tmp/survey/mined/`
  until the next launch-path reset; the extractor
  `tmp/survey/mine_transcripts.py` is reusable for any future salvage.
- The grade-only iteration shape (no fan-out: verify + mine at SURVEY,
  two capped probes at EXPERIMENT, heavy REVIEW) recorded at ~$37 all-in:
  PREPARE 5.63 + SYNC 0.63 + PLAN 2.98 + SURVEY 4.91 + EXPERIMENT 6.04 +
  REVIEW 11.88 + COMMIT ~4.5. Use these line items to price any future
  no-launch iteration.
- EXPERIMENT seat verification basis on this box: the codex runtime log
  (codex.err) timestamps the seat inside the step window; the model rides
  the step frontmatter pin (gpt-5.6-sol) the loop dispatches — codex
  seats expose no per-message model rows (only workflow subagent
  transcripts do; cf. the pin finding below).

## Transcript-salvage yield (verified at extraction)

- Killed-agent jsonl transcripts REDACT thinking blocks in storage (empty
  text + signature only): the agent's narrative reasoning is
  unrecoverable. What mining recovers is the computational record —
  Bash commands, Write/Edit file contents, tool_result outputs — plus
  sparse assistant prose (deep readers emit almost no text before the
  final report-write). Yield observed: ~50–70KB of substantive digest per
  ~540–820KB transcript; extraction is scripted, in-context, minutes,
  ~$0 agent spend (`tmp/survey/mine_transcripts.py` is the reusable
  extractor). Price future salvage decisions on the computational
  record only — never on the hope of recovering reasoning.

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

## Tranche state: EXHAUSTED FOR FAN-OUT (the next PLAN's budget recheck reads this)

- Standing tranche arithmetic (recorded figures): remaining ≈ $57 gross
  after the grade-only iteration lands, reserve ≈ $20 inside it ⇒ ≈ $37
  net for build. A fully priced fan-out iteration does NOT fit: recorded
  full-width figure $105.93; even the defect-mitigated width-5 estimate
  (~$46 fan-out + ~$18 tail ≈ $64) exceeds net headroom. The grade-only
  shape (~$37) would fit once, but the ledger is terminal-clean — there
  is NOTHING left to grade.
- BINDING for the next PLAN: hold every fan-out, plan no new build work,
  idle at minimal cost (SYNC the inbox, keep the outbox liveness line),
  and wait on the parent's MANAGE event — re-arm with a fresh tranche,
  authorize a narrower shape explicitly, or retire the scout. Radioed to
  the parent at priority 9 at the iteration close.
- If re-armed: the survey queue stands in plan
  2026-07-29T16:13:08.908Z-10.2-grade_only_transcript_salvage.md (Ψ
  angles 01 + 05 top, narrowed survey 2, untouched surveys 3/4, plus the
  NEW backward-word complexity-ceiling target now on the occupancy route
  page); price fan-outs at fable rates (~$13–15/agent) unless the
  workflow pin defect is fixed upstream.
