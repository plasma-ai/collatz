---
name: operations
desc: |
  Operational calibration for this scout: measured fan-out pricing
  (replaces the PRIOR), the workflow model-pin resolution record
  (requested opus, served fable-5), seat-holding mechanics that
  worked, and EXPERIMENT budget guidance. PLAN prices from the
  figures here; SURVEY reuses the mechanics notes.
tags: []
sources: []
created: 2026-07-30T22:28:53Z
updated: 2026-07-30T22:28:53Z
---

# operations

## Fan-out pricing (measured; replaces the $9.2/agent PRIOR)

Width 6, opus-pinned (served fable-5, see below), effort max, ultracode
briefs, ~30 min wall: fan-out + weave consumed ~$74 of iteration pool
(~$11–12 per agent plus orchestrator polling overhead) against the PRIOR's
$55.20 + $8. A width-6 iteration fully loaded lands ~$105–110 — at the
iteration cap. PLAN guidance: width 5 at ~$12/agent (fan-out ~$60, whole
iteration ~$95) or trim per-agent scope. The step-seat polling loop itself
is cheap; the burn is the agents.

## Workflow model-pin resolution (standing record)

Every agent() call carried model: 'opus' explicitly (workflow meta rows
record "model":"opus" as requested, per-agent). Transcript assistant rows
all record serving model claude-fable-5: the harness resolves the model
alias to the session model on this surface. Drift direction is UP
(Fable 5 > Opus 5). A redo reproduces it — not a per-launch defect. Booked
reports carry the caveat in the angle manifest; parent radioed with
evidence. Until the canon retunes, record the same caveat on every future
fan-out rather than voiding reports.

## Seat-holding mechanics that worked

Launch Workflow (background), then hold the turn with bounded foreground
Bash poll cycles (~9 min each: loop test on report-file count with short
sleeps inside the compound command; timeout 590000). Verify from artifacts:
journal.jsonl rows (started/result per agent), per-agent meta.json (model
requested), transcript assistant rows (model served), then read reports.
Reports land only at agent end — file silence mid-run is normal; transcript
byte-growth is the health signal.

## EXPERIMENT budget guidance (current iteration constraint)

Weave-time headroom left ~$20 for EXPERIMENT + REVIEW + COMMIT: EXPERIMENT
capped ~$5 (probes P-1/P-2 of tmp/survey/LEADS.md preferred), REVIEW ~$8,
COMMIT ~$4. The plan's $12+pad EXPERIMENT line superseded by the LEADS.md
budget note.

## Standing state (wind-down record)

Graded ledger current in memory/leads.md (survey wf_e0ffe4ce-88b + probe
record tmp/experiment/SUMMARY.md). FILING DEBT open: no corpus filings yet
— worth-a-node P-2/P-5 and durable notes await filing into L568's ladder;
grade-only-plus-filing is the next iteration's first order unless the
parent redirects. tmp/survey/ and tmp/experiment/ hold this sweep's
artifacts — the next SURVEY launch resets tmp/survey/, so filing must
precede any new fan-out. EXPERIMENT needs a hard cost cap in its own brief.
