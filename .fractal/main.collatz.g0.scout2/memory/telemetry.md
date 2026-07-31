---
name: telemetry
desc: |
  Measured pricing and pin-telemetry facts for this scout's survey loop:
  what a width-5 ultracode fan-out actually costs on this seat (agent burn
  bills into the step budget; seat-hold polling has a real per-window
  price), the resulting whole-iteration price against the plan prior, and
  the recorded-pin gap (journal/meta record model but not effort).
created: 2026-07-31T04:47:38Z
updated: 2026-07-31T06:57:04Z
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
  COMMIT at width 5) understates this seat's cost by roughly 2x. Measured:  a width-5 iteration fully loaded is ~$95-105,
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

## Re-armed iteration (terminal rows)

- Width-5 opus/max fan-out: 36 min wall, ~57 USD agent burn billed into
  the step; SURVEY step total ~68 USD (launch + holds + verify + terse
  weave). Poll round-trips at very long context cost ~2-4 USD each —
  sparse 9.5-min blocking polls are mandatory at this seat.
- Whole re-armed iteration (PREPARE through COMMIT incl. retirement
  drain): ~100 USD at the iteration cap — the measured ~107 shape held;
  gates (terse weave, lean-grade REVIEW, protected COMMIT tail) all
  fired and absorbed the overage.
- Node terminal state: retired at return per parent directive; residual
  budget rides the wind-down reserve.
