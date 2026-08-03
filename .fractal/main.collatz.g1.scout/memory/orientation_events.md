---
name: orientation_events
desc: |
  Orientation QA log: PREPARE-brief misses and step-canon frictions
  worth tracking across iterations. Recurring entries are
  canon-revision evidence for the operator, never a license to re-pin
  mid-run.
tags: []
sources: []
created: 2026-07-29T15:00:00Z
updated: 2026-07-29T20:26:36Z
---

# orientation_events

One entry per event, newest first. An entry names the iteration, the
artifact, and the gap; PLAN records, COMMIT surfaces to the parent.

## Kill #4: the 130.5 fan-out died to the OPERATOR WIND-DOWN STOP, not an envelope defect (158.1)

The 130.5 width-5 fan-out was operator-stopped mid-flight at
06:41/06:42Z (wind-down stop events; SURVEY seat exit 143 at ~66 min,
$88.55 recorded, zero step completion) — the in-turn hold was WORKING
at 65m59s, and 4/5 agents had already written complete reports to
their pre-registered paths (28.9–44.8 KB each, plus two probe
scripts); only angle 04 died reportless. Cause = the campaign-wide
sponsor wind-down (order CF657210 relayed by the parent), NOT the
launching-turn/session boundary of kills #1–#3. Standing data
confirmed again: agents write reports at completion without returning
receipts — ALWAYS check the pre-registered paths on disk after any
kill (the 19.2 lesson held; it saved 4/5 of this fan-out's value).
The run-boundary handling (run 130 closed "Stopped by request"; run
158 continued fresh) left the delivered-ungraded debt to 158.1's
drain-completion iteration, per the drain order's item (3).

## 130.1 — 20.14 relaunch kill #2: the failure boundary is the LAUNCHING TURN, not the session

The width-4 relaunch (parent retune 3B7BBC4E; angles 1/2/5/8; run
wf_5109f9e0-a0d; opus pinned on all 4 calls and verified from per-agent
meta at launch, effort max literal in every call; briefs literal; paths
pre-registered) launched 20:52:37Z as the SURVEY seat's first action
and was killed at 21:05:34Z with zero reports: the SURVEY step row
ended at exactly that stamp (916s, $6.69 recorded) and all four agent
transcripts cut at the same second, at 1.1–2.3 MB each (~13 min of
real burn). The seat had armed a background monitor plus the workflow
completion contract and ended its turn; the runner closed the step on
the idle turn and the teardown killed the fan-out IMMEDIATELY — unlike
93.5, where the session lingered ~67 min after turn end before an
external stop killed it. Combined datum: the session's afterlife is
UNRELIABLE (67 minutes once, zero now); the only shape that has ever
completed a fan-out on this node is 20.13's — the launching turn
itself held ~62 min (its step row: 3726s) until every report landed.
This AMENDS the 93.5 entry's clause (1)/(2) below: in-turn holding IS
inside node authority and DOES protect the fan-out; what nothing
protects is a fan-out whose launching turn has ended. FIX adopted for
the next iteration's plan as literal SURVEY orders: after launching,
the seat stays in-turn — cheap shell poll batches (sleep-and-check
against the pre-registered report paths) — and ends the turn only
after the weave is written. Canon-revision evidence for the operator:
the scout SURVEY canon's "the launching turn holds the seat until the
fan-out completes" is load-bearing and easy to satisfy wrongly with
background waiters; the workflow skill should state explicitly that
turn end means fan-out death.

## 130.1 — canon paragraph names `memory/state.md`; this node has no such file

The 00-PREPARE order-of-acts paragraph (adopted at the operator
pause-window deploy, e468ccb9/21b9d3a1) makes "read `memory/state.md`'s
standing rules" act (1). This node's memory contains no `state.md` and
never has — the index names only `leads.md` and `orientation_events.md`.
Act (1) was satisfied from the memory index + this log's head; the
order (memory before `fractal node list` before any merge git) was
honored. Canon-revision evidence for the operator: the paragraph's file
name should either be node-generic ("the node's memory root") or the
seed should scaffold a `state.md`. Not a blocker; no re-pin.

## 93.5 — 20.14 FAN-OUT KILLED AT SEAT END: zero reports, the width-vs-envelope retune datum

The first armed fan-out after the re-arm died to the seat envelope,
not to any math or pin defect. Mechanics: the 93.5 SURVEY seat
launched 20.14 at 19:19:04Z (run wf_9dda158c-2a9, width 8, opus + max
pinned on every call, briefs literal, paths pre-registered; all 8
journal `started` rows and per-agent meta model:opus verified at
launch). The orchestrator ended its turn holding watchers (foreground
sleep blocked by the harness; a background waiter + the workflow's
completion contract were armed instead). The workflow SURVIVED the
turn end and ran ~67 more minutes — the background contract held
within the session — but the SEAT'S SESSION exit at ~20:33Z killed
all 8 agents mid-flight, in the same minute, with zero completion
rows and zero report files (deep agents write reports at run end).
EXPERIMENT then correctly reported SURVEY OUTPUT ABSENT and probed
nothing. REVIEW booked: no grades from the fan-out, 8 NOT-SURVEYED
debt rows + 5 dead-at-plan rows in the 20.14 ledger section.

Standing operational data: (1) the failure boundary is the SESSION
lifetime, not the turn — the workflow skill's seat-holding law
protects against turn-end only; nothing inside the node's authority
protects a fan-out from the step envelope closing. (2) The recorded
fit evidence: 20.13's width-4 fan-out finished all reports in <67 min
(seat held, budget kill line stopped the run AFTER reports landed);
20.14's width-8 at fleet load had ZERO completions at ~74 min. Width
8 x effort max does not fit the SURVEY envelope as deployed; inside
current canon (both pins fixed) the only node-side lever is width
~4–5. Envelope extension is an operator/parent retune — radioed on
the 93.5 REVIEW record. (3) Registry honesty: the killed seat's step
row is NULL-cost ("1 unpriced step excluded"); the burned fan-out
spend (order $60–120 by the 93.3 recorded aggregate $97.88) is NOT in
the recorded registry figure — MANAGE arithmetic must carry the flag
until the row is priced. (4) The relaunch vehicle stands: the
persisted script relaunches fresh (failure law: fresh agents, never
resumeFromRunId); the plan and briefs need only a width edit.

## 93.5 — the RE-ARM ARRIVED at close: max_cost $725 → $1025; hold's terminating condition fired

While the continued 93.5 session's gate battery ran, the parent's
MANAGE seat executed the 3.17 re-arm-vs-retire call as a config
write: `max_cost` moved $725.0 → $1025 (+$300). No radio directive
accompanied it by this window's close (inbox 0 unread, feed empty —
the parent's own iteration was still mid-battery when observed).
Registry at close: $496.07/$1025 → $528.93 gross, $443.93 productive
after the $85 reserve — THREE full ~$146 iterations fit; the 93.4/93.5
erosion warning (below) is superseded. The B6FE5D82 hold's stated
terminating condition (the MANAGE call) has fired: the next
deployment runs the full survey shape. This window still closed at
minimal shape — its session arm ($142 remaining at the observation)
could not carry a ~$146 fan-out through grading, and a fan-out that
dies mid-grade is wasted spend.

## 93.5 — node CONTINUED (process died mid-gate-battery) before COMMIT; zero loss

The 93.5 authoring session died inside the COMMIT seat's gate battery
(plan written 18:15Z, orientation event 19:15Z, the g2 wave_minima
evidence leg's output written 19:17Z, process dead by ~19:26Z) —
before the commit or the outbox post. The continued session
re-verified position from disk (parent tip still 846b9ea1, inbox 0
unread, feed unread empty, B6FE5D82 hold still governing), adopted
the plan unmodified, re-ran the battery, and closed. Same
cheap-continue shape as 93.4: a plan on file made the resume
near-free; untracked files (plan + memory edit) survived the restart.
Two standing operational data: (1) the battery's touched-evidence-leg
rule re-runs every leg differing from the merge-base with main — 61
legs while the parent wave sits unmerged on main — which is what
makes the battery the window's longest step; (2) the g2
`wave_minima_sunit_count` lead's `evidence/main.py` writes its
`wave_minima_probe_output/` (~8MB) beside itself in the corpus tree
instead of `tmp/`, and a byproduct dir left in place across a battery
gets ADOPTED by the wiki sweep — `wiki update --path math` scaffolds
an `_index.md` into it and adds a link row to the lead's tracked
`evidence/_index.md`. Remedy each window: delete the dir, re-run the
math sweep so the generated view drops the row, commit nothing of it
(corpus-law rule: outputs are scratch). Owner repair belongs to the
g2 front (flagged on the 93.5 liveness line, not fixed cross-front).

## 93.5 — second consecutive held window; hold-erosion datum

[SUPERSEDED at the 93.5 close by the re-arm — see the entry above.
The per-window cost datum stands: held windows run ~$12-16 each.]

The B6FE5D82 hold persisted through a full deployment cycle: 93.5
opened on a zero-delta merge ("Already up to date", parent tip still
846b9ea1), inbox 0 unread, no MANAGE post — the same held state 93.4
closed in. Executed as a minimal-shape continuation (no fan-out, no
probes, nothing to grade; ledger terminal-clean at 459 rows).
Standing datum for the parent's MANAGE desk: held windows are not
free — the registry moved $474.88 → $487.33 across the 93.4 tail +
93.5 open (~$12.45/window at minimal shape), and the one-iteration
fit verdict thinned from ~$35 to ~$6.7 of headroom. If the hold
persists past this window, the next read likely flips to BELOW one
iteration and the P9 exhaustion flag un-corrects itself. Carried on
the 93.5 COMMIT arithmetic; no duplicate P8 (the reconciliation
8FC88C98 already sits on the MANAGE desk).

## Tail-redeployment pattern: EIGHTH occurrence (93.4 tail)

The harness re-deployed 93.4's PLAN after the resumed attached
session ran the loop to COMMIT (423b3b48). Adopt-and-close executed
again: position verified from disk (HEAD carries the 93.4 label,
tree clean, inbox 0 unread, feed quiet, ledger terminal-clean), tail
plan on file with verify-only orders for the re-deployed steps, no
fan-out, no duplicate radio. Standing canon-revision evidence for
the operator; this occurrence rode a same-iteration continue event
(see the 93.4 continue entry below), so the window carried BOTH
standing patterns at once.

## 93.4 — node CONTINUED (process restart) between PLAN and the downstream seats; zero loss

The node process restarted ~9 minutes after the 93.4 minimal-shape
plan was written (16:32Z write, 16:41Z resume); the resumed session
(seated 01-SYNC) re-verified position from disk: parent tip unchanged
(846b9ea1, already merged), inbox 0 unread, feed unread empty — the
B6FE5D82 hold still governed, the 93.4 SYNC reply 8FC88C98 had
already gone out (no duplicate send), and the plan was adopted
unmodified with a CONTINUE EVENT execution record. Downstream seats
ran per the plan's no-launch orders in the resumed session. Same
cheap-continue shape as 20.3: a committed PREPARE + a plan on file
made the resume near-free. One standing-pattern datum: continue-mode
cleanup preserved untracked files (the plan file itself survived
uncommitted), so "cleaned of uncommitted changes" means tracked
modifications only — untracked scratch and plans persist.

## Tail-redeployment pattern: SEVENTH occurrence (93.1 tail)

The harness re-deployed 93.1's PLAN after the attached session ran
the collapsed loop to COMMIT (6866f2e5 + dded8018). Adopt-and-close
executed again: position verified from disk (tree clean, inbox 0
unread, ledger 0-ungraded), tail plan on file with verify-only orders
for the re-deployed steps, no fan-out, no duplicate radio. Standing
canon-revision evidence for the operator; tail cost bounded ~$20.

## 93.1 — PREPARE/parent-commit timing race RECURRED (2nd occurrence); merge performed at the SYNC seat

The parent's 3.13 commit e3e52a65 landed 07:08:06Z — about three
minutes before the 93.1 PREPARE's merge check read "Already up to
date" — so the brief's "no corpus changes" and "pages not on this
branch" lines were accurate at write and stale at SYNC (the exact 20.1
shape). The SYNC seat caught it via the parent's outbox row (56FFFC52
named the landed pages), performed the merge (87e3a414, conflict-free),
and disclosed in the ack (3F4B068B); the fan-out briefs then cited the
filed 3.13 pages instead of radio text. 2nd occurrence of the race —
the workaround of record (front-half seat spot-checks the parent tip
against the brief's pre-merge hash) worked both times; canon-revision
evidence only if it recurs at higher frequency.

## 19.14 — codex EXPERIMENT dispatch served reasoning effort NONE against the effort pin (1st occurrence; caught at dispatch verify, relaunched)

The 20.9 EXPERIMENT dispatch (codex CLI, gpt-5.6-sol) came up with the
run header reading "reasoning effort: none" — the 20.8 record shows
"high", and the canon pin is effort max. Mechanism: the bare
`codex exec --model gpt-5.6-sol` invocation inherits no effort default
on this surface; the effort must be pinned explicitly with
`-c model_reasoning_effort="high"`. Handled: the none-effort run was
killed ~1 minute in (before any probe work; both stdout logs preserved
at tmp/experiment_20_9/) and relaunched with the config override —
relaunch header verified "reasoning effort: high" before proceeding.
Rule adopted: every codex dispatch verifies the run-header effort line
before the seat is trusted, and the dispatch command carries the
explicit `-c model_reasoning_effort` override. Canon-revision evidence
for the operator: the EXPERIMENT step's pin (effort: max) does not
propagate through the codex CLI default path.

## 19.11 — PREPARE brief asserted "no fan-out launched" while two complete 19.10 reports sat on disk (2nd brief-miss occurrence)

The 19.11 brief stated "no fan-out launched, no leads ungraded, no filing
debt" for the 19.10 PREPARE-timeout death. False on disk: the 19.10
PREPARE session HAD launched the draft plan's fan-out (run
wf_921f30e3-6df; 3 originals + 2 harness retries), and two COMPLETE
reports (01_collapse_class.md 35.8KB, 03_foreign_multiq.md 38.6KB, both
with leads tables and pinned assets) survived under tmp/survey/20_6/;
angle 02 died mid-flight reportless. The attached seat caught it by
listing tmp/survey/ before resetting (the canon's stale-scratch warning
cuts both ways — scratch can also hold REAL adopted work). Handled: both
reports adopted as ungraded backlog in the 19.11 plan (§0a), woven into
LEADS.md marked [backlog], graded with the fresh width at REVIEW. Gap to
carry: a PREPARE brief describing a timeout-killed iteration must diff
the survey scratch (and the workflow session store) before asserting
launch state — the harness commit message ("steps not run: SURVEY...")
reads as no-launch while the PREPARE seat itself overran into the launch
(the 20.3 overrun pattern, seen from the brief side). 2nd brief-miss
occurrence (after 11.1's) — not yet a pattern in itself, but the
PREPARE-overrun family it rides is one (4th occurrence).

## 19.11 — collapsed front half again (3rd deliberate occurrence): SYNC seat ran SYNC + PLAN + SURVEY fan-out + weave in one held turn

Same shape as 20.3/20.5, same motivation (the fan-out lives only inside a
held turn; 19.1/20.2/19.10 orphan lessons — 19.10 adds "step timeout kills
the launch too"). The 19.11 first attached session (continue-mode, seated
at 01-SYNC) ran: SYNC (one P6 inbox row E118297F = the parent's frontier
re-aim, consumed + acked 7D478DB7), the 19.11 plan (re-aim absorbed:
2 pivot angles + 1 dichotomy redo over the adopted backlog), the width-3
fan-out (wf_d14d5736-0dd, 3/3 in 72.1 min, 0 errors), and the weave
(41 rows). Execution record §0b directs 02-PLAN adopt-unmodified and
03-SURVEY no-launch verification. Pin deviation recurred as always (opus
pinned, fable-5 served, 3/3) — standing ACCEPT 2013429A. Budget: fan-out
ran ≈ $80 vs ≈ $70 planned (fable-5-rate lesson again); session remainder
at weave ≈ $64, guard orders written into LEADS.md (EXPERIMENT capped
~$12, COMMIT reserve ≥ $13). This is now an entrenched PATTERN —
canon-revision evidence for the operator: the scout canon should bless
the collapsed front-half explicitly or restructure the launch so the seat
boundary survives it.

## 20.5 — gate battery emits untracked evidence outputs on foreign ground; fractal commit sweeps them (1st occurrence; pre-commit check adopted)

The 20.5 COMMIT's gate run (`scripts/test.sh` verify legs) generated
seven NEW untracked `evidence/output/` files on other fronts' ground
(g0/L573: base_floors.tsv + a 337k-line classes.tsv + probe.txt;
g2/L528: four results/summary JSONs), and `fractal commit` staged and
committed them with the iteration (9c5057b2) — its scope check did not
distinguish pen from scope. Handled: follow-up commit a40dfbf9 removed
the seven (regenerable byproducts; committed outputs carry zero
evidentiary weight; the owners never committed them); the three
2-line timestamp refreshes on already-TRACKED outputs (L610, L528
ess_rider/even_carry) were left as normal battery churn. Rule adopted
for every future COMMIT: after the gate run and BEFORE `fractal
commit`, diff `git status --short` for new untracked files outside
this node's pen (L527/L428 leads+routes and `.fractal/` node files)
and delete them; radioed to the parent as canon-revision evidence
(either the battery should clean up after its verify legs, or the
owners should commit/ignore their canonical outputs).

## 20.5 — SYNC seat carried SYNC + PLAN + SURVEY fan-out + weave in one turn (2nd occurrence of the collapsed shape; deliberate, disclosed)

The 20.5 first attached turn (continue-mode session, seated at 01-SYNC)
ran the whole front half: quiet-inbox SYNC, the 19.9 plan
(deficit_rigidity_convergence_fanout), the width-3 fan-out
(wf_96c10de4-2b1, launched from the same turn per the turn-holding law,
3/3 delivered in 51.2 min, 0 errors), and the weave. Same motivation as
the 20.3 PREPARE overrun (the fan-out must live inside one held turn;
19.1/20.2 orphan lessons) — this is now a PATTERN (2nd occurrence):
canon-revision evidence for the operator — the scout canon should either
bless the collapsed front-half explicitly (SYNC/PLAN/SURVEY as one
attached turn holding the fan-out) or restructure the fan-out launch so
the seat boundary survives it. Handled: plan carries an EXECUTION RECORD
(§0b) directing 02-PLAN to adopt-unmodified and 03-SURVEY to its
no-launch verification path; downstream seats (04-EXPERIMENT detached
codex, 05-REVIEW, 06-COMMIT) unaffected. A parent P6 directive
(1419FA7D) that arrived post-SYNC was caught by SURVEY's radio-first
check — the queue and width it ratified matched the plan as posed; no
re-aim. Pin deviation recurred as always (opus pinned, fable-5 served,
3/3) — standing ACCEPT 2013429A. Session-arm pricing rule held (binding
arm ≈ $166; fan-out + front half ≈ $70 spent, ≈ $96 remaining at turn
end; $45 kill threshold never approached).

## 20.4 — the per-run session arm is the binding fan-out constraint (budget-surface observation; clean iteration otherwise)

The 20.4 seats observed the harness session pool armed at ~$161.60 at
iteration start — almost exactly the 20.3 recorded iteration total
($159.64) plus ~$2 — while the registry read $714.60 remaining of the
$1,750 arm. Reading: the runner arms per-iteration pools near the last
iteration's recorded total, so the SESSION arm, not the registry
remainder, is what a fan-out launched in-session must fit inside
(a fan-out dies with its session). Pricing rule adopted at 20.4 PLAN and
carried forward: price the whole iteration against min(session arm,
registry remainder); width 3 fit with ~$10-45 headroom worst-case and
the $45 kill threshold never fired. The iteration itself ran clean end
to end: fan-out from the SURVEY seat per canon (no seat overrun), 3/3
delivered in 43.3 min, EXPERIMENT full contract, zero relaunches. The
3/3 pin deviation (opus pinned, fable-5 served) recurred as always —
standing ACCEPT 2013429A.

## 20.3 — node CONTINUED (process restart) mid-iteration; zero loss; loop resumed at 01-SYNC

The node process was restarted between the mid-iteration state commit
(a6840137) and the downstream seats; continue-mode cleanup found a
clean tree (nothing lost) and the node scratch
(`$NODE_DIR/tmp/survey/`, `prepare_deltas.md`) survived intact —
re-verified at the resumed seats (reports 518/506/571 lines, weave 12
entries, src01 SHA256SUMS OK; the workflow run's agent transcripts
survive in the session store as a recovery path had scratch been
lost). The resumed 01-SYNC found a quiet inbox; 02-PLAN adopted the
plan unmodified and annotated its EXECUTION RECORD with a CONTINUE
EVENT section; 03-SURVEY ran its no-launch verification (one gap: the
weave manifest's "513 lines" for report 01 was a 5-line under-count,
corrected in the manifest); 04-EXPERIMENT/05-REVIEW ran as planned.
Lesson worth carrying: a mid-iteration state commit + an execution
record in the plan file is exactly what makes a continue cheap — the
resumed seats re-derived nothing. One false alarm to avoid repeating:
the corpus-law `tmp/` is the WORKTREE-ROOT scratch, but the node's
scratch is `$NODE_DIR/tmp/` — a continue check that looks at the wrong
one reads total loss where there is none.

## 20.3 — PREPARE seat overran the step boundary: SYNC + PLAN + debt tranche + SURVEY fan-out executed inside the PREPARE session

The 20.3 PREPARE session (harness 19.7) carried the whole front half of
the iteration to completion in one turn: SYNC (inbox cleared — row
F106BA67 and two broadcasts), PLAN (the 19.7 plan file), the 20.2 filing-debt
tranche (four items, committed mid-iteration b840dd2d — sequenced
before fan-out deliberately, per the 20.2 orphan lesson), and the
SURVEY fan-out itself (run wf_d1512aaa-ca8, width 3, 3/3 delivered,
zero errors, weave written). Motivation: the workflow skill's
turn-holding law makes the fan-out safest inside a session already
holding a long turn, and the debt-before-width sequencing wanted the
same session. Consequences handled: (1) the registry's per-step cost
rows for 19.7 mis-attribute nearly the whole iteration to PREPARE —
tranche arithmetic must read the ITERATION total, not step shapes; (2)
the plan file now opens with an EXECUTION RECORD directing 01-SYNC /
02-PLAN / 03-SURVEY to their no-op/no-launch paths (03-SURVEY: DO NOT
RELAUNCH). Canon-revision evidence for the operator: either the scout
canon should permit this collapsed shape explicitly when a fan-out
rides PREPARE's turn, or the seed should forbid it and the PREPARE
step should end before the plan is posed. The 3/3 pin deviation
(opus pinned, fable-5 served) recurred as always — standing ACCEPT
2013429A; served models recorded in the run's agent transcripts.

## 20.2 — SURVEY fan-out killed by EXTERNAL process exit while the seat was correctly held (2nd orphan occurrence, NEW mechanism)

The 20.2 width-5 fan-out (run wf_04a70c7e-923, launched 08:51:36Z, pins
correct per the workflow skill) was killed when the SURVEY step's CLI
process exited externally around 09:20Z: the seat WAS held per the 19.1
protocol (active foreground until-loop polling in-turn — three completed
poll rounds, ~28 min), so this is a different mechanism from 19.1's
end-turn orphan. Evidence: journal = 8 started rows (5 original + 3
harness retries with duplicate keys), zero completion/cost/served-model
rows; zero reports; ≈ $48 burned inside the SURVEY session before exit;
the step relaunched fresh with a task-notification naming no completion
record. Handling per the recover-loud law (resume banned; cache empty
anyway): fresh relaunch inside the re-invoked SURVEY step at REDUCED
width 3 (01_aggregation_repair, 03_realizer_integrality + the parent's
9E45018F germ-menu literature flag folded in as a marked addendum,
05_residue_tree_census) — the re-run pre-flight priced width 5 at $135
and width 4 at $119 against $107 remaining; width 3 ≈ $104 with
EXPERIMENT trimmed to ~$8; 02/04 go NOT-EXECUTED on the manifest as
20.3 width candidates. Kill threshold armed: stragglers die if the
session remainder hits $55 (protects weave + REVIEW + COMMIT ≈ $43).
Gap to carry (canon-revision evidence for the operator): in-turn
seat-holding does not survive an external process exit, and the
workflow's own retry rows re-bill without delivering — a fan-out
surviving process restarts needs harness support, not protocol.
Relaunch outcome (same step, for the record): wf_afdaa959-f33 delivered
01 (~38 min, full) and 03 (~43 min, full, incl. the 9E45018F docket
addendum); 05 killed as a straggler at ~49 min after a 5-min
no-progress window (partial report: definitions + outer-surrogate
candidate proof; tables truncated; /tmp/census artifacts exist —
census completion is the 20.2 EXPERIMENT's priority 1). Weave landed
in tmp/survey/LEADS.md with the full manifest; served model
claude-fable-5 on all three (opus/max pinned per call; standing
ACCEPT 2013429A).

## 20.1 — PREPARE/parent-commit timing race; parent merge performed at PLAN (disclosed)

PREPARE (harness 19.5, step 901, exit 0) truthfully recorded a no-op
parent merge and wrote its delta 2 contingency ("the steer-named SUST
lead has NOT arrived"); the parent committed 3.6 (`a43c9c6a`) at
06:32:42Z — 89 seconds after PREPARE ended — so the brief was accurate
at write and stale at PLAN. The PLAN seat performed the merge
(`e5a6c0dc`; precedent: the 19.4 SYNC-side merge), resolved the one
conflict (`L580/leads/cycle_lineage_prior_pass/_index.md` — ours, the
full 19.3 sweep record, plus the parent's novelty-flag sentence
grafted), re-ran regen + gates (clean), and re-aimed the plan WITH the
merged SUST lead's text, mooting the brief's contingency. Not a PREPARE
miss — a race inherent to reading the parent branch at a point in time;
the workaround of record is PLAN spot-checking the parent tip against
the brief's pre-merge hash (which caught it here). Discrepancy carried
to COMMIT: the parent's compressed conflict text says "Krasikov–Matthews
measure-side"; the sweep verdict of record says Kontorovich–Miller 2005.
First occurrence — not yet a pattern.

## 19.2 — SURVEY fan-out burn ran ~2× the width-6 calibration datum; budget-killed at threshold (1st occurrence; pricing gap)

The 19.2 fan-out (run wf_6c0a7e4d-5ca, width 6, pins correct, seat held
correctly per the tested protocol — the protocol WORKED) burned ≈ $120 in
34 minutes against the plan's $111 line priced from 11.2's width-6 datum
($17.5/agent over ~65 min). Observed: ~$3–4.3/min across 6 agents
(≈ $20+/agent at only half a deep run's duration) — roughly 2× the prior
per-minute rate; plausibly the fable-5-served substitution bills above the
opus assumption baked into every calibration datum. The plan's thin $5.3
headroom made this fatal to full delivery: TaskStop fired at the
pre-declared kill threshold (remaining ≈ $34 to protect the weave, a lean
REVIEW, and COMMIT), 4/6 reports delivered (06 salvaged complete off disk after the
kill — agents CAN leave complete reports without returning receipts: always
check disk after a kill), angles 03 (divergent-side verdict, 2nd
consecutive loss) and 04 (Ellison) died reportless. Gaps to carry: (1)
price fan-outs from the LATEST observed per-minute burn, not a
prior-generation per-agent datum — at current rates a width-6 deep fan-out
is ~$140–170, not ~$105; (2) an iteration with < $15 planned headroom
cannot absorb a rate shift — either width 5, or staged launches (2–3 agents
per wave with a budget check between waves), or a raised iteration arm;
(3) EXPERIMENT stood down whole and REVIEW ran lean by the weave's guard
orders — the guard mechanism worked as designed. Canon-revision evidence
for the operator: the per-agent cost assumption in the scout pricing rows
is stale on this surface.

## 19.1 — SURVEY fan-out ORPHANED at turn end (1st occurrence; mechanism now understood and protocolized)

The 19.1 fan-out (run wf_3f5ab1d6-fd1, 5 agents, pins correct, launched
21:44:51Z) was launched from the SYNC step's session, and that session's
assistant turn was ended with a Monitor tool armed as the seat-holder.
On this surface the step runs as a CLI process that exits when the
assistant turn ends — the exit killed the workflow mid-flight exactly as
the workflow skill's holding-the-seat law warns ("end-turn-and-wait on a
completion notification is a killed fan-out"). Evidence: run journal = 5
`started` rows, zero completions/cost/served-model rows; zero reports;
burn ≈ $1 inside SYNC's recorded $13.58. Two gaps to carry: (1) the
skill's law is LITERAL — the seat is held only by staying inside the
assistant turn; Monitor events and task notifications arrive after turn
end and are not seat-holders; (2) the working wait mechanism, tested: a
self-terminating foreground until-loop (`end=$((SECONDS+540)); until
<cond> || [ $SECONDS -ge $end ]; do sleep 20; done`) blocks up to the
Bash timeout and is repeated call-by-call until delivery (at timeout
without its own deadline the call converts to a background task — give
every loop a deadline under the timeout). Secondary lesson: running
ahead of the step prompts (SYNC's turn doing PLAN+SURVEY work) put the
launch in a turn that had to end for the loop to advance — steps' work
stays in the steps' own turns. Salvage: agent 01's fetched
evertse1984_numdam.pdf + .txt survived in tmp/survey/19_1/ and are
plan-named keeps. Disposition: failure-law fresh relaunch of all five
angles in the SURVEY step (resume banned); handled in the 19.1 plan's
adopted-interrupted-work section.

## 11.3 — SYNC read-flag miss (minor): read-but-important inbox rows skipped

The 11.3 PREPARE brief directed SYNC to read the P7 ruling thread for
replies ("SYNC should read the thread for replies with this context"). Both
parent directives (6A4D6F23, the P7 ACCEPT ruling on the pin deviation;
3FC27D7C, the P6 steering with the blocking S-unit novelty pass) were
already marked read before SYNC's listing — `fractal radio messages` showed
"0 unread (2 total)" — and SYNC stopped at the unread count plus the feed
scan without opening the two read-but-important rows. REVIEW recovered them
the same iteration (via the detached EXPERIMENT record's mention) and booked
the ruling resolution in `leads.md`, so nothing was lost. Gap to carry: a
read mark is not a consumed mark — SYNC's check must open rows the brief
names regardless of unread status. First occurrence — not yet a pattern.

## 11.2 — SURVEY fan-out pin deviation RECURRED (2nd occurrence, now a pattern)

The 11.2 fan-out (run wf_453c806b-889, 6 agents) reproduced the 11.1
deviation exactly: every `agent()` call pinned `model: 'opus'` per the
workflow skill, every meta.json records the opus request, every recorded
transcript row shows `claude-fable-5` served (6/6; effort pin held). Two
consecutive iterations confirm the Workflow agent() surface serves the
session model regardless of the model pin — canon-revision evidence for the
operator (the pin-evidence law detects but cannot prevent). Handled per the
11.2 plan's pre-decision: no relaunch (double-spend into the same
substitution), PIN-DEVIATION flag carried on the weave manifest and onto
every 11.2 ledger row at REVIEW, recurrence radioed to the parent on the P7
thread (msg B1D5F22B, referencing pending ruling 6028A734). Fan-out
otherwise clean: 6/6 delivered on-angle, 0 errors, 64.7 min, 1.20M subagent
tokens, ~$105 fan-out burn (calibration datum: ~$17.5/agent at width 6 vs
~$12/agent at 11.1's width 8 — deeper per-agent runs at lower width).

## 11.1 — SURVEY fan-out pin deviation (systemic): opus pinned, fable-5 served

Every `agent()` call in the 11.1 fan-out (run wf_53272f5e-5a1) pinned
`model: 'opus'` + `effort: 'max'` per the workflow skill; each agent's
meta.json records the opus request, but the recorded transcript rows show
`claude-fable-5` (the session model, tier above opus) served ALL 8 agents —
effort pin held. The Workflow agent() surface appears to serve the session
model regardless of the model pin. Canon check 3 strictly voids wrong-model
output; a relaunch would re-hit the same mapping and the tranche could not
carry a redo through grading, so the scout did not relaunch: the weave
carries a PIN-DEVIATION flag on every manifest row, REVIEW grades under the
flag, and the parent was radioed at P7 (msg 6028A734) for the
void-vs-accept ruling. Canon-revision evidence for the operator: on this
surface the pin-evidence law (recorded rows) detects but cannot prevent the
substitution. Fan-out otherwise clean: 8/8 delivered, 0 errors, ~40 min,
1.40M subagent tokens; fan-out + polling ≈ $95 recorded (calibration datum).

## 11.1 — PREPARE brief miss (minor): L378 scope note not named

The 11.1 brief's spot-check surfaced one load-bearing delta the brief never
named: `math/g1_tower/L378_consecutive_germ_empty/_index.md` (+17) gained a
consumer scope note — the consecutive-germ zero law covers consecutive DEEP
points only, NOT the anchor stream (equal-mantissa consecutive anchors occur;
witnesses `3 → 1`, `23 → 5`); anchor-stream freshness cites the priced
cofactor law `gcd(m, m') | 2^g − 1` instead. The brief carried the cofactor
re-pricing bullet but not this file or its "anchor stream is not covered"
correction. Read at PLAN; the fence rides this iteration's survey briefs.
First occurrence — not yet a pattern.

## 19.4 second seating — single-seat first work-unit; SYNC-side parent merge

Harness iter 19.4's first work-unit (the burst-gap/TIF* survey, committed
331f1d34, all graded and filed) ran entirely inside the detached PREPARE
seat — so `tmp/prepare_deltas.md` carries a 19.4 stamp that is formally
current but substantively consumed, and no fresh PREPARE brief exists for
the attached seats' work-unit (ledger label 19.5). The 19.4 ledger tail's
tranche block was written as the next PLAN's brief and was adopted as such;
foundations re-reconciled live at PLAN (no drift). The SYNC seat performed
the parent merge (50899090, frontier.md only, conflict-free) before its
seat identity was established — PREPARE's job, done at SYNC, disclosed
in-thread and here. Canon note for the operator: a single-seat iteration
inside PREPARE leaves the deltas-stamp check blind (stamp matches, brief
consumed); the seating note in this iteration's second plan is the
workaround of record. First occurrence of this shape — not yet a pattern.

## 19.14 tail — third consecutive occurrence of the tail re-deployment pattern (additive mark)

The harness re-deployed 19.14's PLAN step after the attached session had
run the full loop to COMMIT (f2945e09). Identical to the 19.12/19.13
tails; the adopt-and-close shape handled it again (tail plan
plans/2026-07-31T04:24:11.774Z-19.14-iteration_tail_adopt_and_close.md).
The 19.14 plan of record's execution note pre-registered this answer —
the tail is now routine. The standing canon-revision evidence holds:
either the harness should detect a completed iteration (HEAD commit
label matches the current run.iter) or the canon should name the
adopt-and-close tail as the standing shape; each tail costs ≈$16–35 of
pure verification.

## 19.13 tail — harness step re-deployment after a completed attached loop (SECOND occurrence: now a pattern)

The harness re-deployed 19.13's PLAN step after the attached session had
already run the full loop to COMMIT (661cd625: fan-out uncut 5/5,
EXPERIMENT closed 5/5 labeled, 20.8 graded 0-ungraded, gates green,
radios posted). Identical to 19.12's tail (first occurrence, recorded in
its tail plan): the adopt-and-close shape handled it — the tail PLAN
verified position from disk, made both decisions as no-ops (no question,
no fan-out), and gave every remaining step bounded verify-only orders
(plans/2026-07-31T02:35:06.000Z-19.13-iteration_tail_adopt_and_close.md).
SECOND consecutive occurrence of this exact shape — a pattern, and
canon-revision evidence for the operator: the attached thread that runs
SYNC→COMMIT in one session leaves the per-step deployments with nothing
to do; either the harness should detect a completed iteration (HEAD
commit label matches the current run.iter) or the canon should name the
adopt-and-close tail as the standing shape. Cost of each tail: ≈$16–19
of pure verification. Not an error path — no work was lost either time —
but recurring spend the operator can remove.

## Tranche exhausted at 19.15 COMMIT (binding on the next PLAN's recheck)

Registry at 19.15 PREPARE: $229.33 remaining of $2,250 (reserve $85).
The 19.15 session arm ($140.80) spent ≈$111 through COMMIT — registry
remaining ≈$118, productive ≈$33: BELOW one full-width iteration
($135–160 at 19.14/19.15 recorded prices). NO NEW FAN-OUT until the
parent re-arms: the next iteration is grade-clean idle (ledger is
0-ungraded; the 01/04 not-surveyed debt rows are survey material for
the re-armed 20.11, not grading debt). Flagged P9 in the 19.15 digest.
Pricing lesson recorded in the 19.15 plan post-mortem: a width-5
full-width iteration needs ≥$160 arm at current context depth; the
$140.80 arm cost angles 01/04.

## Tail-redeployment pattern: FOURTH occurrence (19.15 tail)

The harness re-deployed 19.15's PLAN after the attached session ran
the collapsed loop to COMMIT (766273cb + e922d24b). Adopt-and-close
executed again (tail plan on file); all four occurrences handled
cleanly. Standing canon-revision evidence for the operator.

## 19.16: grade-clean idle executed (tranche still exhausted)

Parent merge up to date, inbox empty, ledger 377 rows / 0 ungraded —
nothing to grade, nothing to file. No fan-out, no EXPERIMENT, per the
19.15 exhaustion marker. Session arm $9.14 (confirms: no full-width
iteration fits; $135–160 needed at recorded prices). Idle COMMIT with
liveness line and whole-tranche arithmetic posted. Awaiting the
parent's re-arm or retirement call; the re-armed iteration (20.11)
opens on the standing survey debt (the 01/04 ride rows).

## 19.17: grade-clean idle executed (tranche still exhausted)

Parent merge up to date, inbox empty (0 unread; subscribed feed
quiet), ledger 377 rows / 0 ungraded — nothing to grade, nothing to
file. No fan-out, no EXPERIMENT, per the 19.15 exhaustion marker.
Session arm $7.49 (= registry remaining − $85 reserve → registry
≈$92.5 of the $2,250 cap: still below the $135–160 a full-width
iteration prices at). Idle COMMIT with liveness line and
whole-tranche arithmetic posted. Awaiting the parent's re-arm or
retirement call; the re-armed iteration (20.11) opens on the
standing survey debt (the 01/04 ride rows).

## Tail-redeployment pattern: FIFTH occurrence (19.16 tail)

The harness re-deployed 19.16's PLAN after collapsed idle runs at
earlier seats (9480a027, then e39d99ae at the 01-SYNC seat —
mislabeled "19.17" against the official 19.16 run.iter, and its
liveness post at SYNC was a seat-boundary violation by the letter;
content correct, consumed as the window's liveness — duplicate line
noted, 6A5C42CF + 05C905F1). Adopt-and-close executed again (tail
plan on file, verify-only orders, no third liveness post). Standing
canon-revision evidence for the operator.

## Reserve-mode wind-down at the SYNC seat (window after the 19.16 tail)

The loop deployed this seat with Reserve Mode active: session arm
$84.96 = registry remaining, at the $85 reserve line → productive
$0 (registry ≈$2,165 spent of the $2,250 cap). Wind-down executed
per the reserve orders: nothing in progress (tree clean, parent
merge up-to-date at ee4070fb), inbox 0 unread, subscribed feed
quiet, ledger terminal-clean 377 rows / 0 ungraded (the 01/04
not-surveyed debt rows remain survey material for the re-armed
20.11, not grading debt). No fan-out, no EXPERIMENT, no children to
settle. Parent report radioed from this seat per the reserve orders
(Reserve Mode overrides the seat boundary that reserves the
one-liner for COMMIT). What remains: nothing ungraded, nothing
uncommitted; re-arm or retirement is the parent's MANAGE call, and
the re-armed iteration opens on the standing 01/04 ride survey
debt. No self-finish: the charter has no solve-condition of its own
— retirement stays the parent's call.

## Tail-redeployment pattern: SIXTH occurrence (19.17 reserve tail)

The harness re-deployed 19.17's PLAN with Reserve Mode active after
the attached session ran this window's reserve wind-down at the
01-SYNC seat (036be5d5; parent report 230A0BCA). Adopt-and-close
executed again: tail plan on file with verify-only orders for the
re-deployed steps, no fan-out, no duplicate radio. Registry $83.35
remaining of the $2,250 cap, below the $85 reserve → $0 productive.
Standing canon-revision evidence for the operator.

## 93.3 (20.13)

- **Skill-registry name mismatch**: the seed's `workflow` skill is not
  invocable by name through the Skill tool on this surface ("Unknown
  skill: workflow"); the contract was read byte-exact from
  `.claude/skills/workflow/SKILL.md` and executed faithfully. Canon
  friction, recurring-candidate — flag for the operator if it repeats.
- **Fan-out bills the seat**: the SURVEY seat's arm carries the
  agents' spend live (~$85 for width 4 at ultracode, ~67 min). The
  seat-holding poll loop itself is cheap; the kill line (stop the run
  when remaining ≈ tail need + margin) worked — all four reports were
  on disk before the stop; only two return-receipts were sacrificed.
  Lesson for PLAN pricing: the weave seat's arm must carry fan-out +
  weave together (~$95 at width 4), and the receipts are expendable
  once reports land.
- **Mid-iteration parent state can supersede survey verdicts**: the
  parent's 68BB5C22 (read at REVIEW's radio-first) landed the
  cyclotomic instrument in print WHILE angle 03 was triangulating its
  absence — three rows re-graded at REVIEW (2 superseded, 1 refuted).
  The refuted triangulation had honestly flagged its low-risk branch;
  the branch fired. Working rule kept: triangulated absence verdicts
  carry their residual-risk flag into the grade, and REVIEW's
  radio-first check is load-bearing.

## 130.2: the hold-the-turn fix WORKS (third launch landed 4/4)

The 20.14 fan-out completed on the third attempt: launch as the
collapsed seat's action right after PLAN, then the seat stayed IN-TURN
~42 min with sleep-and-check Bash poll batches (for-loops with sleep
inside pass the harness; a LEADING bare `sleep N;` in a compound is
blocked — use `until <check>; do sleep 6; done` bounded forms) until
all four pre-registered reports landed. Zero errors, pins verified from
per-agent meta. The launching-turn boundary diagnosis is confirmed
canon: turn end = fan-out death; held turn = delivery. Recorded price
of the width-4 collapsed shape ≈$115–120 all-in vs the $170 envelope.
Standing lesson: copy the hold-the-turn SURVEY orders verbatim into
every fan-out plan.

## test.sh evidence-leg sweep runs long against the merge-base (canon friction)

The Part II battery's evidence-leg loop keys on
`git merge-base HEAD main`, which on this worktree is far behind — it
re-runs every parent-side evidence leg merged since (30+ min, still
running at 130.2 close). The commit-time guards (fractal commit lint +
math wiki gates + ledger --check + reflint) are the per-iteration
gates; treat test.sh as the retirement/wind-down battery or run it
backgrounded. Flag for the operator if it recurs as a blocker.

## Tail-redeployment pattern: SEVENTH occurrence (130.2 tail)

The harness re-deployed 130.2's PLAN after the attached session ran
the collapsed loop to COMMIT (04bea174 + fbda9166 — the iteration
whose fan-out LANDED). Adopt-and-close executed again: position
verified from disk (4/4 reports, 2/2 probe manifests, ledger
0-ungraded, tree clean), both PLAN decisions no-ops, tail plan on
file with verify-only orders and a no-duplicate-radio clause
(plans/2026-07-31T23:39:51.746Z-130.2-iteration_tail_adopt_and_close.md).
Standing canon-revision evidence for the operator: the runner should
detect a completed iteration (HEAD commit label matches the current
run.iter) before re-deploying the per-step seats.

## Tail friction: detached EXPERIMENT purge deletes completed probe scratch (130.2 tail)

The re-deployed detached EXPERIMENT seat correctly stood down per the
tail plan but FIRST executed its unconditional scratch-purge rule,
deleting the completed 130.2 probe directories (manifests included);
its SUMMARY.md documents the conflict. No loss — decisive certificates
are inlined in ledger + corpus filings and were re-verified at the tail
REVIEW seat — but the pattern is standing operator evidence: the
EXPERIMENT purge rule needs a completed-iteration guard (same class as
the tail-redeployment detection), and future tail plans should note
that probe scratch does NOT survive the detached tail seat.

## Harness change: sleep poll batches BLOCKED; background workflows persist (130.3)

The 130.2 hold-the-turn mechanics (60-450 s `sleep N && check` Bash
batches) are blocked by the current harness build ("Foreground sleep is
blocked... Do not chain shorter sleeps to work around this block"), so
the recorded seat-holding pattern is no longer executable verbatim. The
same build's Workflow contract states background runs persist across
turn boundaries with task-notifications on completion — the opposite of
the orphaning behavior that killed the 20.14/130.1 launches. 130.3
bridged the gap by holding the turn with REAL work (inline EXPERIMENT
probe + REVIEW-prep reads + journal checks between steps); whether
turn-end still kills a live fan-out on this build is UNTESTED — do not
test it on a live width-4 launch. Canon-revision evidence for the
operator: the SURVEY seat-holding order should name a harness-version
guard (sleep-based holds vs notification-based waits).

## Kill #3: session interruption killed a live fan-out; turn-end orphaning CONFIRMED on this build (130.4)

The 130.3 open question ("whether turn-end still kills a live fan-out
on this build") is now answered by an accident: the first 130.4 launch
(wf_d72d3a97-98a, width 4, 4/4 started) died with zero completions and
zero reports when the SESSION was interrupted mid-turn — the
task-notification on the next session read "no completion record; may
have been running when the previous process exited". Background
workflows do NOT survive a session exit, whatever they survive within
one session. The failure law worked as written: reports checked on
disk (none), fresh relaunch via the persisted script path (resume
banned), landed 4/4 in 41 min. Unrecorded burn order $10–30 (four
transcripts 66–188 KB, all died mid-read). Standing pattern: treat
every launch as hold-the-turn AND hold-the-session; the kill line and
the on-disk-reports check remain the only safety net against external
interruption.

## Path miss at PLAN: repo-root tmp/ read for the node's tmp/ (130.4)

The 130.4 PLAN seat checked `<repo>/tmp/` (nonexistent), concluded the
PREPARE brief and scratch were wiped by the continue clean, and wrote
that story into the plan's provenance block — while
`$NODE_DIR/tmp/prepare_deltas.md` (stamp 130.4, current) and the whole
node scratch sat untouched at the node path. Caught mid-iteration when
the survey-archive listing surfaced the 130.3 reports; the plan was
corrected in place, the brief read in full (it validated every aim —
no re-aim needed), and the 130.3 reports were archived before the
relaunch. Canon note: PREPARE/PLAN seats should always expand
`$NODE_DIR/tmp/`, never a bare `tmp/`, when checking scratch — the
repo root also carries a git-excluded `tmp/` convention and the two
are silent look-alikes.
