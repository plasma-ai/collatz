---
name: telemetry
desc: |
  Measured pricing and pin-telemetry facts for this scout's survey loop:
  what a width-5 ultracode fan-out actually costs on this seat (agent burn
  bills into the step budget; seat-hold polling has a real per-window
  price), the resulting whole-iteration price against the plan prior, and
  the recorded-pin gap (journal/meta record model but not effort).
created: 2026-07-31T04:47:38Z
updated: 2026-07-31T04:47:38Z
---

# telemetry

## Measured survey pricing (calibration record; replaces the PRIOR)

- Width-5 opus/max fan-out, deep literature angles, ~38 min wall: agent burn
  ~$60-65 total (~$12-13/agent), billed INTO the step budget as the agents
  run — not a separate pool.
- Seat-hold polling (per the workflow skill's hold-the-turn law): ~$0.5-1
  per poll round-trip at long context; the dominant hold cost is the agent
  burn accruing between polls, not the polls themselves.
- SURVEY step fully loaded (launch + holds + verification + weave): ~$76.
- Whole iteration through SURVEY: ~$84 of the $100 cap — the
  node_authoring.md prior (~$78 fully loaded INCLUDING EXPERIMENT/REVIEW/
  COMMIT at width 5) understates this seat's cost by roughly 2x. Next PLAN
  must price from THIS row: a width-5 iteration fully loaded is ~$95-105,
  and the two-iteration tranche shape only survives with a narrower width
  (5 is already the floor) or a grade-heavy second iteration.
- Consequence booked at SURVEY end: ~$11 remained for
  EXPERIMENT + REVIEW + COMMIT; EXPERIMENT's planned $12 codex dispatch does
  not fit — stand-down (recorded as a decision) with REVIEW lean-grading
  from the reports' own summaries + LEADS.md is the budget-lawful tail.

## Pin telemetry gap (recorded, not a defect)

- The workflow's recorded rows (journal.jsonl result rows; agent meta.json)
  name the MODEL ("opus") per agent but NOT the effort tier. The persisted
  script file is the only record carrying effort:'max' on each call. Pin
  verification can prove the model held; effort holds only by script
  provenance. Surface to the parent if the canon ever demands recorded
  effort evidence.

## Fan-out shape notes

- Deep readers write reports only at the very end: report files at 0 bytes
  for 30+ minutes with transcripts growing 100-600KB is HEALTHY, not a hang.
- Journal rows: 'started' per agent at launch; 'result' per agent at
  completion; no mid-flight rows.

## Tranche state (next PLAN's budget-feasibility recheck reads this)

- TRANCHE-EXHAUSTED for fan-out purposes: the remaining budget cannot
  carry a fully priced width-5 survey iteration (~$107 measured,
  full-cost recorded rows) through grading. Parent radioed (priority 9
  at the exhaustion call; re-raised with the grade-only digest). The
  grade-only pass is DONE: filing debt discharged whole, probe wave
  P1-P5 graded and folded, ledger terminal-clean (see leads.md Filing
  state section). Next PLAN: still no fan-out — keep the loop minimal
  (grade/probe-scale work only if the parent directs), await re-arm in
  whole priced iterations at the measured ~$107 figure or retirement
  on the record.
- Grade-only iteration price (recorded shape): verify-only SURVEY at
  minutes-scale; 5-probe EXPERIMENT ~$15; REVIEW carrying ~11 corpus
  filings + ledger folding ~$25; COMMIT ~$6.
