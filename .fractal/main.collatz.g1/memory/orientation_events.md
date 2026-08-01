---
name: orientation_events
desc: |
  Orientation anomalies and their resolutions — races, brief misses,
  and merge events settled outside PREPARE's normal pass. Pruned in
  place; an entry drops when its lesson is absorbed or moot.
tags: []
sources: []
created: 2026-07-29T11:20:00Z
updated: 2026-08-01T03:50:00Z
---

# orientation_events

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

## MANAGE 134.2: census, grading, commissioning (the fleet record)

- **verify_reach_wave (docket #10): CLOSED.** Finished its
  operator-re-armed closeout ($29.75 on the $200 cap; ≈$169.67 total),
  merged AT THIS SEAT (8b7e1e8e tip, zero conflicts, estate-disjoint
  from the uncommitted 134.2 filing surface), GRADED ACCEPTED ×5
  (grading record: memory/verify_docket_10.md — all five rows
  refuted-as-stated; L603 2-adic replacement proof available; WELDLOT's
  two mathematical counterexamples; the 600s-timeout findings corrected
  as contention artifacts), RETIRED with zero unmerged commits. Repair
  queue heads 134.3 REVIEW.
- **verify_mint_recycle (docket #11): COMMISSIONED AND AT SEA** ($150 /
  $75-iter / 90m / 0/0/0, pin aca633b3, nine row paths cat-file-checked
  at the pin). Seed extracted fresh from the operator-fixed canon
  fill-sheet (NOT cloned from the #10 lineage), battery copied
  byte-identical from the #10 steward (the init default WAS the named
  stub defect — replaced at seeding per the law), codex wiring
  byte-verified, `spawn_check.sh` SEED CLEAN exit 0 — **the F12 item-1
  acceptance test PASSED with zero operator repairs.** SEALED until
  RETURN (the root's voided-df_bridge lesson: the commissioner sends
  nothing mid-run).
- **afs_transducer_kill: 50% judgment CONTINUE, no reorganization**
  ($217.56/$450 at census; three consecutive survived packages — 123.1
  Sturmian, 123.2 dichotomy, 123.3 drift-arm kill — is on-charge
  trajectory; 75% bites ~$337). **Mint grant DEA17162: L608 + L609**
  (the block's LAST TWO — the "through L612" note was wrong, L610–L613
  are the supply crew's old mints; fresh block requested from root,
  27A21F2C) for the N22–N25 package under the 1CDFB2AB-precedent
  conditions; both rows route to docket #12. Stamp ruling: neutralize
  iteration-stamp constants at next touch, never retroactively.
- **scout: HEALTHY, no re-arm due** ($319.45/$1025; 130.3 complete,
  4/4 fan-out real, ≥3 full iterations funded). Its 130.3 filings
  (pair_rigidity_saturation, backward_toll_window) merge at 134.3
  PREPARE; grades at 134.3 intake.
- **saturation_lemma leaf: DEFERRED to 134.3 MANAGE's first fleet act**
  — a steer-cited deviation from plan §4b's capacity trigger (83m
  remained; the trigger fired): (1) REVIEW's post-mortem steered the
  leaf's seed to carry the scout's pair_rigidity_saturation route as
  input (candidate supply of the leaf's exact charge at c=3/20), and
  that route merges only at 134.3 PREPARE; (2) the 130.3 grading may
  reshape the charge itself (supply-side extension vs from-scratch
  proof); (3) the id block is empty pending the root's grant. The
  commission stays staged in plan §4b; deferral never becomes
  cancellation.
- **Parallel L601 Lean landing flagged** (kernel 139.2 VacuityFamily
  vs my 134.2 PdFreeStratum/VacuityHarmless, both per their own
  orders): kernel replied (98CEADAD) and root escalated (27A21F2C) —
  merge weld expected at Statement.lean docstrings, both sides
  semantics-inert; recommendation on the wire that the fresh fidelity
  re-audit wait for the consolidated merge. Next PREPARE that merges
  the root wave RESOLVES THE WELD: keep both modules, weld the
  disclosure comment to cite both.
- **Battery of record:** 82/82 touched legs green across REVIEW's log
  (28) + this seat's chunks (54); 134.1's ess_sunit debt cleared;
  foreign-estate byproducts reverted before the token (the standing
  trio + nothing new). Token `27eaa19d…` on the 134.2 audits entry,
  computed at this seat after the sweep.

