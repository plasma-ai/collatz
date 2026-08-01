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

Point 4 — width 4, design+literature briefs, effort max, 36.3 min wall,
LEAN poll cadence (4 bounded ~9.5-min foreground cycles, count-only
output): SURVEY step ~$73 recorded (~$15/agent + ~$13 weave/poll). The
lean cadence held the poll re-bill near the low end; the ~$72 width-4
price stands confirmed as the planning number.

Point 5 — width 4, synthesis/statement-design briefs, effort max, 49.0 min
wall, lean 9.5-min poll cycles: SURVEY step ~$70–76 recorded at the seat
(4 agents ~$60 + launch/weave/poll re-bill; re-bill grows with context —
the mid-run poll cycle at peak burn billed ~$22). The Workflow tool now
auto-backgrounds (a run_in_background arg is REJECTED as unexpected —
launch plain, then hold the seat with the poll cycles as before; the
completion arrives as a task notification). Width-4 planning number
stands ~$73±4.

Point 6 — width 6 (DEVIATION: plan priced 5), synchronous parallel Agent
calls, literature+theory briefs with 10-min compute fence, ~25 min wall:
fan-out ~$62 (~$10.3/agent, 182k–242k subagent tokens each), all six
reports delivered on-angle and deep. Per-agent price ~$9–10.5 confirmed
for the sync mechanic at this brief genre. THE DEVIATION LESSON: an angle
consolidated away at PLAN re-emerged at compose (the plan listed five
angles; compose dispatched six) — SURVEY must count its briefs against
the plan's priced width immediately before launch; the extra agent cost
~$10 and pushed the iteration toward its cap, squeezing the REVIEW tail
the pricing law protects. Deviation booked in the weave's angle manifest
and the COMMIT outbox; report 06 remains real ungraded input.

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

## Seat-holding on the sleep-blocked surface (BINDING mechanic; one fan-out lost learning it)

The harness surface can BLOCK foreground sleep/poll chains in Bash
("use Monitor with an until-loop") — AND the Monitor path is FATAL for
a fan-out: waiting on Monitor events means ending the assistant turn,
ending the turn ends the STEP process, and background tasks (the
Workflow run included) die at the step boundary. Measured cost: a
width-4 launch (wf_b194bd35-59b) killed at ~4–6 min with 4 started /
0 result rows, zero reports (deep agents write reports only at the
end), ~$10 burned; EXPERIMENT then ran against an empty survey. The
Workflow tool is therefore UNUSABLE for in-step fan-out completion on
this surface (no foreground wait mechanism exists for it).

THE WORKING MECHANIC (proven, full recovery same iteration): launch
the fan-out as N SYNCHRONOUS PARALLEL Agent tool calls in ONE message
— subagent_type general-purpose, model 'opus' pinned per call,
run_in_background: false — the turn blocks until all N return, the
seat held by construction. Measured: 4 agents, 20–26 min wall,
128k–188k subagent tokens each, ~$35 total (CHEAPER than the
workflow-based calibration points), all four reports delivered.
Verification analog: the receipts + reports on disk; the model pin is
carried in each call's parameters (standing serving-model caveat
applies unchanged). Brief contract identical (ultracode opener,
absolute report path, one angle, tier-0 law, receipt-only return).
The workflow skill's seat-holding law is unexecutable verbatim on this
surface — canon-revision evidence radioed to the parent (8B4A7B3E);
until the canon retunes, SURVEY uses the synchronous-Agent form with
every other protection (pins, briefs, artifact verification, salvage
accounting) preserved.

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

Third recorded miss class: "own-branch interrupted-iteration state
unnamed" — a deltas brief covered the merge wave in full but never
mentioned that the branch's own last pre-merge commit was a backstop save
(`(failed on REVIEW)`, agent error exit 1) sitting directly in the merged
range, with a COMPLETE un-graded fan-out + EXPERIMENT record (4 reports +
LEADS.md + probe record with VALIDATION PASS) alive in tmp scratch; the
brief's queued-pose section re-listed the already-surveyed pose as
STANDS-FIRST for a fresh fan-out. PLAN's interrupted-work check caught it
(git log -1 label + tmp inspection); a plan drafted from the brief alone
would have re-posed a surveyed question and orphaned ~$100 of delivered
survey product. Spot-check rule going forward: PREPARE reads its own
branch's last iteration commit label and inventories tmp/survey +
tmp/experiment BEFORE writing the queued-pose section; PLAN's
interrupted-work check stays the backstop. Surfaced to the parent on the
COMMIT outbox. A recurring pattern here is canon-revision evidence for
the operator, never a license to re-pin mid-run.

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

## Filing-first iteration pricing (calibration point, thrice measured)

A no-fan-out filing iteration (SURVEY verify-only + EXPERIMENT under a
$12 hard cap + REVIEW authoring four corpus filings) runs well under
the $110 iteration cap — the REVIEW seat comfortably carries four
pages plus evidence adaptation plus ledger work when no fresh grading
backlog competes for it. Second measurement, full recorded shape:
PREPARE 5.47 / SYNC 0.60 / PLAN 3.61 / SURVEY 3.70 verify-only /
EXPERIMENT 6.43 (a $12 HARD cap honored with wide margin — staging
four evidence drivers from surviving records is cheap) / REVIEW ~15–17
(four filings + a gate evaluation + gates) / COMMIT ~6.5: iteration
~$42–45, roughly 40% of a fan-out iteration. The proven cadence
stands: heavy fan-out and heavy filing do not share an iteration.

Third measurement, the filing-first + REAL-battery variant (a heavy
pre-registered probe shortlist instead of cheap staging): PREPARE 4.48
/ SYNC 0.74 / PLAN 3.05 / SURVEY 3.52 verify-only + staging manifest /
EXPERIMENT 16.28 under a $14 HARD cap (honored breadth-before-depth;
the detached line compiled clang++ exact-arithmetic batteries — a
2^31-assignment split enumeration ran in 21 s — and dropped nothing) /
REVIEW ~$25–30 (three evidence trees authored and run green, two new
lead pages, one fold-in, battery grading, root radio) / COMMIT est
~7: iteration ~$60–65. Pricing note: a probe-heavy EXPERIMENT line is
cap + ~16% including dispatch overhead — the +17% overshoot prior
holds.

## Detached-line scratch purge and reconstruction (observed; expect it)

The per-iteration scratch purge can hit tmp/experiment source dirs
between iterations; the detached codex line, given the manifest,
reconstructed the named source directories from the node's immutable
session record and re-derived every number fresh — treat surviving
directory NAMES as unreliable and figures as authoritative only when
recomputed. The staging manifest (source sections + exact figures per
filing) is what makes that reconstruction cheap; keep building one at
SURVEY on every filing pass.

## EXPERIMENT source-restore mechanic (observed; reuse)

The detached line, told the archive order and given the filing
manifest, RESTORED the destroyed horn-sweep sources into
tmp/archive_horn_sweep/ from the node's preserved tool-call record and
reran every original executable to its own VALIDATION PASS (55-file
manifest) — so filings can stand on both fresh drivers and restored
originals. When a filing pass cites a reset scratch, ask the detached
line for restoration alongside the fresh drivers; do not assume the
record is gone.

## Standing state

TRANCHE FINAL under the sponsor wind-down order 2E4E09B6, which REMAINS
BINDING (helm/ledger.md records it in force "until the sponsor's
re-launch"; no re-launch mandate entry has merged; helm/chart.md is the
drain estate map with all OPEN ITEMS commissioning-barred). THE NODE WAS
CONTINUED post-drain with the registry spend counter RESET ($0/$530 read
back; the loop's remaining-budget figure is mechanical, not a mandate) —
the honest tranche of record stays the parent census 5F890B67: ~$161 =
ONE fully priced iteration + reserve, spend it whole per this node's own
plan (shrunk fan-out or grades-only, PLAN's call), never stretch into a
partial second. The parent's own post-wind-down plan (137.4, on disk)
states the disposition: the scout finishes its armed tranche and RETIRES
ON THE RECORD with leads graded; its MANAGE never ran (137.4 failed on
ATTACK), so the wind-down relay and the retirement directive are STILL
OWED on radio — never self-finish without the directive (completion
requirement 1); after the one licensed priced iteration, subsequent
iterations before the directive are minimal keepalive (reconcile-only,
no fan-out, no probes). The DRAINED-signal analog for this node rides
the closeout COMMIT outbox to the parent; the root has already fired
its own drained signal. g2p consumption BOOKED on the ledger (F-6/F-16/
F-17/F-18 all ADOPTED per 8025B374; Q-2 booked twice per 24FF653D/
CCCB6004 with the convergence to their scout's tm_code_seed_transcendence
and the sharpener adopted at their pen). Parent-named survey frontier of
record, should PLAN choose the shrunk fan-out: near_critical_read_supply
clauses 6-8 (orbit-global gate sieve + lowest-endpoint supply cap,
density < 2^-13 uniformly, near-criticality buys no mass) with R4-U the
open obligation carrying a QUANTIFIED numeric bar for CV1-permitted
equidistribution bodies; the carry page §7.3 corrected criterion +
Bugeaud-Yao prior-art reading is fresh dedupe surface for anything
Mahler/NSP-adjacent (Q-14/Q-2 marks booked).

Graded ledger current in memory/leads.md through the PHI-BOUNDEDNESS
QUARRY sweep (Q rows: 5 worth-a-node — Q-1 bridge_nu_integrality
(convergent x5), Q-2 w_tm_witness_kill (candidate-proved at full depth),
Q-4 rep_clock_coset_minimum, Q-5 lemma_ep_class_kill (battery 15/15),
Q-6 truncation_deviation_law — 13 notes, 4 dead, 3 cut-at-plan; pose
(iv) L647 Phi_j is CONSUMED). FILING DEBT CLEARED — all five FD items
executed onto L647's ladder as four lead pages: FD-E
`leads/bridge_nu_integrality/` (with FD-H's rep-clock census + CAUTION
folded onto the page and Q-7's strict-deadline cargo preserved under
its evidence/assets/), FD-F `leads/w_tm_witness_kill/` (scope-honesty
clause on the page; AUDIT.md + PAPER.sha256 in evidence/assets; g2p
digest SENT, B3944118 — consumption to book on their reply, as with
the prior door digests), FD-G `leads/lemma_ep_class_kill/`, FD-I
`leads/truncation_deviation_law/`. Every evidence main verified green
from its corpus folder; driver-written output/ dirs stripped per the
regenerate-on-demand rule; the generated leads index desc filled; all
gates green (tools ledger --check, wiki update+lint math, reflint,
test.sh exit 0). Q-rows carry the FILED/FOLDED/PRESERVED marks. The
sweep's outbox digest fired at the reconciliation PREPARE (the grading
pass's own COMMIT line never posted — loop backstop commit; digest
debt cleared by radio). Merged dedupe surfaces for the L647-targeted filings:
confinement_digit_ledger (g2p lane, L528's ladder) THEOREM D discharges
L647's A1+B1 on unit-gap depth >= 2 words and names the general-word
residual; digit_forcing_alignment_bridge (L527's ladder) repaired
upstream — FD-E's row-A corollary cites, never duplicates. Parent
frontier correction: the gap-criterion converse is CLOSED upstream
(clauses 2a/2b on zero_read_depth_persistence, one identity, u=0/u>=1,
tape-rigidity scope caution filed) — the surviving parent frontier is
the near-critical regime (2^{v+1}-1)D < 2^A (near_critical_read_supply
now filed on L568's ladder: branch (R) decided, exact lowest-endpoint
class theorem, three-margin censuses). Pose queue after the filing
pass: (iii) relation-desert, (v) YAH stage-(b), the near-critical
frontier. Decisive Q-sweep artifacts stand PRESERVED in tracked corpus
paths (the tmp copies are expendable at the next scratch reset):
AUDIT.md + PAPER.sha256 under
`leads/w_tm_witness_kill/evidence/assets/`; PROOF_AUDIT.md +
deadline_edge.json (as rung_shadow_*) and results.json (as
rep_clock_results.json) under
`leads/bridge_nu_integrality/evidence/assets/`; deep_results24.json
under `leads/truncation_deviation_law/evidence/assets/` — all on
L647's ladder, each consumed by its tree's green main. tmp/survey/
still holds the six Q-sweep reports + LEADS.md weave + three probe
scripts (probe scripts also copied into the evidence utils).

Prior standing state (F-sweep record): graded through the Maynard
fibre-count successors sweep (F rows; 3 worth-a-node: F-1
fibre_itinerary_intersection — the convergent exact identity chain,
REVIEW-verified at 46075, filing debt FD-A; F-3 split_scale_repose —
Lemma W/T1/D, filing debt FD-B; F-6 l2_supply_chain — door-serving by
digest). Poses (i) AND (ii) are CONSUMED; the pose queue leads with
(iii) relation-desert, then (iv) L647 Phi_j (tier-1 ground), (v) YAH
stage-(b) re-scope. RE-ARM OF RECORD (parent 137.1 MANAGE, saved msg
6102D047): cap 530 read back from config = 132.x spend + FOUR fully
priced iterations at the ~$90 in-seat-fan-out price + reserve; cadence
45m holds, width per this node's pricing law; the synchronous-Agent
fan-out mechanic is parent-VALIDATED as the mechanic of record on this
surface (canon revision escalated to root by the parent's seat). NEW
dedupe surfaces for the next PLAN, read live from L568's ladder:
leads/mandatory_visit_supply_obstruction and
leads/zero_read_depth_persistence (finite-local supply lower bound
ZERO; lowest-endpoint no-dip lemma threshold (2^{v+1}-1)D >= 2^A sharp
only at (84,53); gap<=6 read-free criterion 1968/2048; converse
UNPROVED). 64.9 filings all four ADOPTED at standing. STANDING DUTY
next pass: any unfiled 64.10 survey estate is filed or retired ON THE
RECORD (known deferred items: E-5 epsilon re-committal rides the next
P-5 touch; SY-21's corpus fold rides the next no_go touch; check the
SY provenance for others) — no ghost debt. Frontier the parent names
for surveys: the near-critical regime (2^{v+1}-1)D < 2^A and
non-anchored bodies bearing on the gap-criterion converse (CV1
unchanged). FILING DEBT FD-A..FD-D CLEARED (see the ledger's FILING
RECORD): leads/fibre_itinerary_intersection +
leads/split_scale_repose filed on L568 with green evidence mains, the
folding fence folded into digit_fibre_count_estimate with a committed
evidence tree, door digests radioed to g2p (consumption to book on
their reply). THE F-1 BATTERY PASSED IN FULL and the root
breakthrough radio fired per the standing law (DE706AAD) — the
identity chain stands battery-confirmed at every enumerable and
decided row; the open kernel is the decorrelation mint (F-7 form,
now known Δ-generic) and the pose queue stands: (iii)
relation-desert, (iv) L647 Phi_j (twice-strengthened ground), (v) YAH
stage-(b), plus the parent's near-critical/gap-converse frontier.
The (a)-vs-(b) decider (01-T1) landed on (b): anchor-uniformity
measured true at both enumerable rows — frequency-side frames are the
spend target on the fair-share surface. Prior standing state
(SY-sweep record): 2 worth-a-node (SY-7 composed_deep_head_cap route
minted on L568, evidence green; SY-13 loudness_reformulation folded
into structured_strata_closure). Before that: the
non-lift selection sweep (S-rows; 1 worth-a-node: S-1
nonlift_congruence_cover, survived an exact full-period probe at its
second rung, demand layer re-posed special-family-only after the
generic law died on 475 exact argmins). The non-lift hatch pose is
CONSUMED. FILING DEBT FD-1..FD-4 CLEARED:
routes/nonlift_congruence_cover + leads/selection_independent_floors +
leads/r_shadow_law + leads/import_triviality_frontier all on L568,
evidence mains green, dedupe directive A338F812 honored; the S-11
"all 88 cells" figure superseded by the reproducible 80/88-aggregate /
88/88-structural pair (same verdict, mixed term indispensable). Q-7's
gate evaluated NOT MET (ess tree lemma self-labels tier-0 candidate
awaiting audit; no committed injectivity-enumeration leg) — deferral on
the row with two cheap flip conditions to re-check each PREPARE. R-1's
corpus deferral is recorded with reason (engine never delivered
runnable). Queued poses standing, preference order: (i) P-2×P-5
synthesis (deep-regime N^II bound); then the survey's own unprobed kill
tests as pose material (KT1/O2 for S-7, T2/T3 for S-9, E3 for S-12, T1
for S-8) ride EXPERIMENT shortlists rather than new fan-out width. Re-arm of record: cap $1,045 (read back from config), width 5
retune, sleep 45m stands; the REVIEW-tail arithmetic above governs how
width 5 fits. On L568's ladder stand: routes
extreme_deep_finite_alphabet, structured_strata_closure,
imprimitive_telescope, omega_pair_lemma, full_class_inventory_no_go,
deep_stratum_self_lift; leads anchor_lift_budget (pair-form sharpened),
order_coupling_law. E-5's epsilon lemma re-committal still owed (rides
the next P-5 route touch). Still-live licensed probes: the
height-weighted (149,94) joint probe (pre-registered on
full_class_inventory_no_go), R-1's engine delivery + selection-blind
slice, the R-5 word-membership test, the R-12 across-rung fiber-product
test, the 11-cell R-21 sweep. Archives: tmp/archive_deep_regime_sweep/,
tmp/archive_ess_sweep/, tmp/archive_synthesis_sweep_*/, and
tmp/archive_horn_sweep/ (restored, VALIDATION PASS); tmp/survey/ holds
the horn-composition reports, tmp/experiment/ the fresh PR-1/PR-2/PR-3
filing-readiness record — the ledger inlines or cites everything
decisive, so a reset loses nothing durable beyond this-iteration
provenance. EXPERIMENT needs a hard cost cap in its own brief
(calibrated: ~+17% overshoot on the codex line; a HARD cap is honored —
see the cap-behavior section).
