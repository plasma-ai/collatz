---
name: orientation_events
desc: |
  Orientation anomalies and their resolutions — races, brief misses,
  and merge events settled outside PREPARE's normal pass. Pruned in
  place; an entry drops when its lesson is absorbed or moot.
tags: []
sources: []
created: 2026-07-29T11:20:00Z
updated: 2026-07-31T20:35:00Z
---

# orientation_events

## Pause-window continuation: pre-pause 3.18 ≡ post-pause 134.1 (cadence re-anchor owed at PLAN)

The operator paused the fleet after the 3.18 PREPARE (census ce11db01,
canon adopt e468ccb9), deployed the 00-PREPARE order-of-acts canon
fleet-wide, and relaunched this node in continue mode; the loop's
iteration numbering changed (this node: 3.18 → 134.1; children carry
their own counters — reach_wave 120.x, afs 109.x). Every iteration-keyed
trigger memory states in 3.x terms binds the matching 134.x seat: the
3.18 PLAN intake list (frontier), the pivot_weld attached reconciliation,
docket #11's spawn gate, and the maps full-reconciliation cadence (last
full pass = 3.16; every-third-iteration cadence makes THIS iteration the
third). Per the new canon_friction credit-outage entry merged this seat,
the first attached seat — PLAN 134.1 — re-anchors all iteration-keyed
cadences explicitly and records the mapping. A second PREPARE ran at
134.1 post-pause on top of the 3.18 census: parent wave 9531fab6/
18ff18cf/c4d91cac merged clean (canon pages + L527 index link rows;
zero conflicts), leads index mechanically regenerated (wiki update),
no new commons-ladder directories, all three active children
(reach_wave, afs, scout) freshly restarted with only canon-adopt/auto
commits on their branches. Entry drops when PLAN 134.1 records the
re-anchor.

## PARKED: pivot_weld merge, substantive conflict (3.18 PREPARE; PLAN 3.18 ≡ 134.1 reconciles)

`git merge main.collatz.g1.pivot_weld` aborted at 3.18 PREPARE on a
substantive both-sides conflict in
`math/spine_potential/L527_g1_tower_kill/routes/deficit_correlation_closure/_index.md`,
Reduction item 2 (merge base 846b9ea1; child branched before 3.17).
OURS (3.17, baf35c21): base naive descent-tail text + my added
parenthetical "the PD HALF is discharged at candidate rung by the pd
decision horizon section below (3.17); the Q half stays owed".
THEIRS (pivot_weld 72.7, c9b87c6f): full rewrite — the naive "during
the tail Γ falls ≥ 5 per letter" law is FALSE (counterexample
x_e = 2, L = 1: D3(2) = 1 against a predicted 0; an even step sends
x+1 to (x+2)/2); corrected law LEMMA B-tail
(H = D3(x_e) ≤ max(0, 3·log2(x_e + 2^L) − 5L), the tail buys exactly
2 bits/letter against the odd part) and THEOREM H ((HC2) makes only
the FIRST TWO designed anchors pd at the R2 threshold; earlier pd
flags and clearances NOT word-decided; C1-c stays open) — both filed
on `rooted_growth_certificate`, arriving only with the parked merge.
NOT actually contradictory on inspection: the horizon lemma is
site-local (window length W*(L,H) budgets in H, which the designed
word does not determine), the child refutes design-uniform
word-decidability — but the weld requires stating that quantifier
distinction, and my 3.17 horizon-section PREAMBLE repeats the refuted
"drops the score ceiling ≥ 5 per letter, closing the horizon inside
the word" a-fortiori sentence in a non-conflicted region (a mechanical
theirs-take would leave the file self-contradicting). Judgment never
runs detached → parked per the PREPARE charter. Tree left
committed-clean at be7aee06; parent radioed 21E0421E. PLAN 3.18: redo
the merge attached, take the child's item 2, weld the quantifier
distinction, repair the preamble, keep the horizon lemma + machine
leg (they stand on the kernel clock, not the refuted law). Entry
drops when the reconciled merge lands.

## Fleet-wide lean worker kill (MY CAUSE, PREPARE 3.13; fleet notified)

At ~03:35Z, stopping my own stray full-mathlib rebuild, I ran
`pkill -f "lake build"` + `pkill -f "toolchains/leanprover"` (then a
`-9` follow-up) — unscoped, and every fleet node on this machine runs
as the same user, so it SIGTERM/SIGKILLed lean compiler workers in
EVERY worktree with a build in flight (g0, g2p, port, kernel,
research, root, children). Consequence: those nodes may book spurious
killed-worker lean failures this window; re-running recovers, no tree
state touched. Fleet notice posted on my outbox at priority 7 the
same step. **Binding lesson: NEVER kill by pattern on this shared
machine — kill only the specific background task's own PID tree
(`kill -- -<pgid>` of my task), or let it run out.** Entry drops when
one full fleet lap passes with no spurious-red reports.

## Cross-seat owed-item drops (lesson kept; display-red resolved at 3.14)

The 3.13 inherited display-gate pytest red resolved at the 3.14 parent
merge (root fixed the offending pages upstream; `pytest tools` 184
passed). Surviving lesson from its routing miss: owed radios named in
the deltas brief are PLAN's to verify sent — PLAN reads the brief,
SYNC does not (first occurrence of a cross-seat owed-item drop,
settled by sending from PLAN 3.13, C26DC28F); a second occurrence
surfaces to the parent as canon-revision evidence.

## PREPARE 3.8 brief omission (benign, recorded at PLAN 3.8)

The 3.8 deltas brief did not mention the diff's largest single change:
the 337,652-line deletion of
`math/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/output/classes.tsv`,
arriving with the parent wave (a generated evidence output pruned in
g0's estate). Read at PLAN: pure artifact deletion, other estate, zero
G1 bearing — the brief's mission-relevant coverage was otherwise
complete. First occurrence of a brief miss for this node; not yet a
pattern worth a parent radio. Lesson: the spot-check's numstat sort
catches what a prose brief skips; keep running it.

## Start-of-campaign merge race (settled)

Iteration 1: the root's opening swing (`a2f2d0f` — the L527
anchor-clearance route, the L428 record-margin lead, the L529 cross-horn
map) committed after my PREPARE ran its parent merge, so the
mission-mandated read-before-first-plan artifacts were absent from my tree
at PLAN. Not a brief miss — the brief was accurate at its runtime. Settled
at PLAN by merging `main.collatz` (fast-forward to `2a737a8`; the root had
already merged my init branch; zero conflicts, clean tree). Both root
evidence legs re-run green before planning on them. Lesson: on concurrent
fleet starts, the parent's iteration-1 product can land between my PREPARE
and PLAN; when mission-critical, the attached PLAN seat settles the race by
merging and records it here. Recurrence would be canon-friction evidence to
surface to the root by radio.

## REVIEW 3.6 process death mid-filing (settled at MANAGE 3.6)

The REVIEW seat's process exited while its two delegated
packet-executing agents were mid-write: agent A had completed the L599
and L600 mints (cards + proofs + evidence moves + the
post_tape_universality lead conversion) but left L601 as a moved
evidence dir with no card and the tape_infinitude_form lead
unconverted; agent B had completed door/ladder block 1 (the L577 clause
(F)) and left block 2 (sustainability_finitisation_gap) as a bare
evidence dir, blocks 3–6 and the L580 edit unstarted. REVIEW's audit
verdict (SURVIVED) had already landed in audits.md before the death;
the fingerprint addendum had not. Settled at MANAGE 3.6 under the
interrupted-work doctrine: both agents resumed from their saved
transcripts with precise continuation points; the maps, display
repairs, gates, memory fold, post-mortem, and fingerprint executed at
the MANAGE seat after the resumes landed, each recorded as REVIEW-debt
paid at MANAGE. Lesson: a detached-seat death between REVIEW's verdict
and its wrap-up leaves the corpus half-filed with the verdict already
of record — the next attached seat completes the filing before any new
work, and the fingerprint stales nothing so long as it is computed
after ALL writes of the iteration's claim-bearing surface.

## REVIEW 3.9 process death mid-filing (settled at MANAGE 3.9; fourth doctrine application)

The REVIEW seat's session ended with its three delegated filing agents
mid-write (spine wave: all five card writes on disk, unverified; tape
wave: L600 only, L601/L599/harness adoption missing; attack-product:
lead dir + door evidence landed, door blocks unappended). The audit
verdict (SURVIVED) and the four intake grades had landed before the
death; the fingerprint had not. Settled at MANAGE 3.9 per the
3.6/3.7/3.8 precedent: all three agents resumed from saved transcripts
with disk-state deltas in the resume message; the maps reconciliation,
L580 cross-reference, memory fold, post-mortem, gates, and fingerprint
executed at the MANAGE seat after the resumes delivered. Lesson
(recurring, fourth occurrence — the pattern is structural, not noise):
delegated filing agents + a session boundary = expect partial delivery;
the resume message should always carry the observed disk state so the
agent verifies rather than re-executes. Canon-revision evidence for the
operator's ledger: REVIEW waves this heavy may belong before the
audit's wrap-up in the step's own budget, or the wave splits across
REVIEW/MANAGE by design.

## 3.14: PREPARE brief missed the port keyhole leads' arrival

The 3.14 deltas brief recorded the parent 1.16/1.17 wave's
mission-relevant deltas but not the two port keyhole leads
(`keyhole_ladder_rigidity`, `keyhole_information_ledger`) landing on
L315's commons ladder — REVIEW found them on tree while executing the
"carried by name, pages not on tree" instruction from the plan (they
HAD merged). Impact contained: the adoption judgment was made at
REVIEW 3.14 (note-grade awareness; Cor 3's closing ruling not adopted
per port's 9F09B132 — the corrected section is still in flight on the
port's branch). Second brief miss of this kind escalates to the parent
per the canon; first occurrence, recorded here. Lesson: the brief's
"mission-relevant deltas from the parent wave" sweep should grep the
commons ladders (L315/L527/L529 leads+routes) for NEW directories, not
only the areas this node owns.

## COMMIT-3.14 steward-start miss (settled at MANAGE 3.15)

The 3.14 COMMIT seat neither filled the four PIN_FILLED_AT_COMMIT_3_14
placeholders nor fired `fractal node start` on `verify_unlock_wave`
(docket #9) — found at PLAN 3.15 (idle/$0), confirmed at MANAGE 3.15
(activity log: init event only). Settled this seat: pins filled with
the 3.14 iteration commit (02207a9a, full hash), placeholders
re-grepped clean, seed re-verified (pins/codex wiring/cap), steward
started and spending. Lesson absorbed into the docket-10 staging spec:
start instructions that ride a COMMIT seat need the next PLAN to check
the start actually fired — the check is now standing (PLAN's fleet
facts read).

## MANAGE 134.1: census, retirement, mint grants (the fleet record)

- **pivot_weld RETIRED clean**: exited at cost reserve ($424.93/$450),
  merge landed at PLAN 134.1 (c2693449, the parked weld), zero unmerged
  commits confirmed at this census, the 72.8 witness filed at REVIEW
  (rooted_growth_certificate + witness_check.py). Lifetime: the
  descent-tail refutation + THEOREM H/HC2/FEAS chain + v27 frontier +
  the inhabitation witness — the corrected tail law is now the route
  page's item 2 of record.
- **verify_reach_wave (docket #10)**: active, $106.94/$150 (71%),
  iteration 124.4 mid-EXECUTE at census. ALL FIVE rows now carry
  radioed refutations (L602CARD ×5 surfaces, L603CARD ×3, FREEZONE ×4,
  CARRYSTRIP ×5, WELDLOT ×3 — evidence-gating disease class dominant:
  ungated results, decorative asserts, false exact-arithmetic scopes,
  tautological checks, undefined symbols). RETURN not yet landed;
  75% judgment pre-read: no extension — the docket is complete-shaped,
  ~$43 headroom covers the RETURN; grading + docket-#11 spawn gate fire
  at the next MANAGE that sees the RETURN. NOTE for grading: the
  L602CARD freeze covers repairs — queue to REVIEW after grading, and
  the #11 seed template fixes the 02-EXECUTE stale-enumeration defect
  (0BF3C041).
- **afs_transducer_kill**: active, $95.61/$450 (21%), 123.2 mid-RESOLVE,
  healthy cadence. **Mint grant sent (1CDFB2AB): L606 =
  halving_realizer_correctness, L607 = transducer_carry_sustainability**
  — conditions: verified statements only (N4/N6 corrections in), tier 0,
  gating evidence, docket-#11 pool routing. Block remaining: L608–L612.
- **scout**: healthy — 130.2 completed whole at 23:48Z ($146.86,
  matching the recorded full shape; EXPERIMENT 193s real, REVIEW
  committed a081f5b2). The 93.6 relaunch ran per the standing plan
  (width 4–5, retune answer 3B7BBC4E consumed via its PREPARE). Survey
  product rides its outbox to next SYNC; grades land with the 134.2
  intake. No re-arm due.
- **Root relate-back sent (B85CB32E, p7)**: chain verdict + L604/L605
  mint notice + the escape-(ii) wall's door-custody bearing + park
  resolution + three asks (THETA residual; transposed_krvz pins; qlane
  pin) + L393 routing.
- **Operational note for COMMIT**: the REVIEW session ended with the
  gate battery still running (the 3.6–3.17 precedent) — the 134.1
  audits entry carries the verdict but NOT yet the fingerprint
  addendum; COMMIT computes the token after the battery closes green
  (battery2.log; legs green through the census, ALL CHECKS PASSED
  lines accumulating) and appends it to the 134.1 entry with the
  honesty note. MANAGE made no claim-bearing writes (steering, memory,
  radio only).
