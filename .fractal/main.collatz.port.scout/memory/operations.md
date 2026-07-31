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

## Fan-out pricing (measured; three calibration points)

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

Point 3 — width 5, theorem-shaped briefs WITH an explicit ~10-min compute
bound and no-census fence written into every brief, effort max, ~53 min
wall: SURVEY step ~$80 (~$14/agent + weave/poll overhead; burn accelerates
as agents deepen — ~$4 in the first 10 min, ~$20/10min at peak with 5-6
live). The compute bound did NOT buy the point-1 price: reasoning depth,
not batteries, dominated. PLAN guidance updated: price width 5 at ~$80
SURVEY regardless of brief genre; width 4 is the lever if the iteration
must fit $110 with a heavy REVIEW tail.

## Workflow runtime auto-retry (observed once; expect it)

A fan-out agent that dies mid-run (transcript stops growing) is relaunched
by the workflow runtime itself as a FRESH agent on the same brief key —
journal shows two `started` rows sharing one key; both meta rows carry the
requested pin. No orchestrator action needed; the retry landed its report
~20 min behind the pack. Count results by `"type":"result"` rows, never by
transcript count.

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

## PREPARE-brief calibration (spot-check misses)

One recorded miss class: "route named, outsized evidence payload unnamed" —
a deltas brief covered a new upstream route (L528
`parity_quota_extinction`, 208-line page) but not its 167,433-line
committed `evidence/util/results.json`, the largest single file of that
merge. Upstream terrain (g2p's pen; util-classified, not `out/`), so no
scout action — but the spot-check should keep sizing evidence payloads
separately from the pages that carry them. Radioed to the parent at
priority 3 when found. A recurring pattern here is canon-revision evidence
for the operator, never a license to re-pin mid-run.

Second recorded miss class: "other-lane door delta wholly unnamed" — a
deltas brief lumped a ~3,000-line L526 `doors/corner_window/carry_collapse`
delta (new door page + evidence tree, g0 cycle lane) under "the wider
fleet's fronts" without naming it, while naming the L527 bulk. Judged
non-load-bearing for the keyhole lane on read (closed-word cycle door), with
one salvage: the carry-collapse identity S(V) = 2^A(V) z − 3^K(V) y holds
for ANY realized word, so it rides survey briefs as foreign-tool material.
Spot-check rule going forward: name every multi-thousand-line delta even
when other-lane, one line each. Calibration note rides the COMMIT outbox.

## Evidence re-derivation from ledger figures (worked; reuse)

When filing debt cites scratch artifacts a later sweep's reset destroyed,
the ledger's inlined figures suffice to re-author evidence from scratch —
the census convention lives in the committed engine (deep-regime domain =
odd y <= (D-1)/2^ceil(log2 ord_D(2)); diagonal membership = local
membership + pairwise reduced-dlog compatibility, the committed
membership_engine pattern), and a reproduction that matches the recorded
figures exactly confirms the convention. Both E-4 witness censuses
reproduced EXACTLY this way (47,532 and 1,023,613 values). CAVEAT: one
recorded figure (the 2,476/2,500 mutation count) used a convention that
did NOT survive — when that happens, supersede with a reproducible
mutation carrying the same verdict and record the supersession in the
ledger, never file an unreproducible number. Fresh factorizations via
scratch Pollard rho + embedded PM1 tables, product- and order-checked in
the committed script.

## EXPERIMENT cap behavior (calibration point)

A HARD dollar cap written into the plan is honored by the codex line: the
Q-2 A/B probe pair ran with independent verification and a deterministic
full rerun, and the optional probe C was dropped with an explicit
not-probed block rather than risk the guard — cap-honoring confirmed as
the observed behavior, with the summary written probe-by-probe as the
canon demands.

## REVIEW-tail envelope (calibration point)

Under the $110 iteration cap, a hot SURVEY squeezes REVIEW: with SURVEY
at ~$72 actual (agent burn ~$50 + orchestrator poll re-bill ~$22 at long
context — a line the pricing table must carry separately), REVIEW's
session envelope landed ~$17 and corpus filings became declared debt.
PLAN law going forward: price an explicit poll re-bill line (~$15-25)
and protect a >= $25 REVIEW tail; at width 5 (~$80 SURVEY) that does NOT
fit $110 — either the filing pass moves to a grade-only follow-on
iteration (the proven pattern) or the fan-out poll cadence gets leaner.

## Standing state

Graded ledger current in memory/leads.md through the horn-composition
sweep (R-rows; 4 worth-a-node: R-1 battery, R-7 no-go, R-13 DSL, R-17
order-coupling). Both previously queued poses are CONSUMED by that
sweep. FILING DEBT LIVE: F1 horn-(b) settlement route on L568 (R-7
scoped to certified design cells + R-8 corrected floor/ceil budget law +
R-9 species law + R-11 partial-inventory spec), F2 DSL lead on L568
(R-13 + R-14 + R-16), F3 order-coupling lead on L568 (R-17 + R-21's
ord_D(2) > 10^7 one-cell certificate at (1054,665)), F4
anchor_lift_budget sharpen-in-place to the floor/ceil pair form — the
leads.md provenance block carries full specs. Re-arm of record: cap
$1,045 (read back from config), width 5 retune, sleep 45m stands; the
REVIEW-tail arithmetic above governs how width 5 fits. On L568's ladder
stand: routes extreme_deep_finite_alphabet, structured_strata_closure,
imprimitive_telescope, omega_pair_lemma; lead anchor_lift_budget (F4
pending). E-5's epsilon lemma re-committal still owed (rides the next
P-5 route touch). Still-live licensed probes: Q-2 re-posed joint probe
(diameter + bad-head distance at (149,94)), R-1's engine delivery +
selection-blind slice, the R-5 word-membership test, the R-12
across-rung fiber-product test, the 11-cell R-21 sweep. Archives:
tmp/archive_deep_regime_sweep/ (first sweep), tmp/archive_ess_sweep/
(ESS sweep); tmp/survey/ + tmp/experiment/ hold the horn-composition
sweep's reports and probe record — the ledger inlines or cites
everything decisive, so a reset loses nothing durable beyond
this-iteration provenance. EXPERIMENT needs a hard cost cap in its own
brief (calibrated: ~+17% overshoot on the codex line; a HARD cap is
honored — see the cap-behavior section).
