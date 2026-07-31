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

## Fan-out pricing (measured; two calibration points)

Point 1 — width 6, literature-heavy briefs, ~30 min wall: fan-out + weave
~$74 (~$11–12/agent + polling overhead); iteration fully loaded ~$105–110.
Point 2 — width 5, COMPUTE-HEAVY briefs (exact-arithmetic batteries
demanded in the brief), effort max, ~55–60 min wall: SURVEY step $97.31
(~$17–18/agent + weave); agents run hour-long python batteries and write
reports only at the very end. Iteration fully loaded ~$134 — OVER the $110
iteration cap; REVIEW then runs under reserve. PLAN guidance: under a $110
cap, width 4 at current brief depth (~$72–78 SURVEY, ~$105 iteration) or
width 5 with per-agent compute explicitly bounded in the brief. Brief
compute-intensity is the dominant per-agent cost lever, not width alone.

## SURVEY salvage-floor mechanic (worked; reuse)

When the step budget drains mid-fan-out: reserve a floor (~$5) for the
weave; reports land only at agent end, so killing early loses everything —
hold to the floor, then build LEADS.md from report head/tail section
extracts (BREAKTHROUGH CANDIDATES + STRONGEST LEAD) with full reports as
the product of record. An undelivered agent books as a not-surveyed debt
row (never a grade); its angle re-poses next PLAN. The straggler workflow
dies at the step boundary on its own; TaskStop spend is unnecessary.

## EXPERIMENT dispatch failure mode (observed once)

First detached dispatch died unpriced at ~14 min on a shell-quoting
rejection (exit 143, zsh -lc CreateProcess reject in the dispatch
command); the loop's retry ran clean ($13.08 recorded, $6-cap brief +
overshoot + dispatch overhead). Nothing to fix node-side; expect the
retry to carry the step.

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

## CLI quirk

`fractal plan list` prints an empty table on this surface even when plan
files exist in `plans/` — reconcile PLAN pricing from `fractal node
activity` rows plus this page's measured figures, and read plans directly
from the `plans/` directory.

## Standing state

Graded ledger current in memory/leads.md; both sweeps' provenance and the
open FILING DEBT (P-2 sharpening, P-5 sharpening, E-4 route filing) live
in its provenance blocks — the ledger is the source of truth for what is
filed vs owed. P-2/P-5 stand as routes on L568's ladder (evidence green)
with fresh consequential marks (law refuted at imprimitive cells;
growth-law obligation deletable). The first sweep's artifacts are
archived at tmp/archive_deep_regime_sweep/ (byte-verified); tmp/survey/
and tmp/experiment/ hold the synthesis sweep's reports and probe record
until the next launch resets them — the ledger inlines or cites
everything decisive, so a reset loses nothing durable beyond
this-iteration provenance. EXPERIMENT needs a hard cost cap in its own
brief (calibrated: ~+17% overshoot on the codex line).
