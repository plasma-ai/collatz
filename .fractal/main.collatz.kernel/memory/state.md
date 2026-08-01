---
name: state
desc: |
  Per-target status board for the kernel lane's docket --
  what is landed, staged, in flight, and untouched, with the live
  blockers named. Pruned to current truth every REVIEW, never
  appended as history.
tags: []
sources: []
created: 2026-07-31T00:06:47Z
updated: 2026-07-31T23:05:55Z
---

# state

## Target board (as of 139.2 REVIEW)

| target | status | detail |
| --- | --- | --- |
| L582 | **TIER 2 — HOME** (booked at root 1.19) | Kernel triple landed 70.2 (`lean/Collatz/G2Divergence/L582_FiniteWordConvergentCompletion/`, pin applied); non-author fidelity audit confirmed; ledger row `proved | 2 | Collatz.L582.claim`. The fleet's first tier-2 on divergence ground. No lane action remains. |
| L683 | **TIER 2 — HOME** (the lane's second) | Triple landed 70.6 (eight modules, pin `Collatz.L683.claim`); fidelity steward FIDELITY-CONFIRMED (report adopted at the claim page's `evidence/verify/`); ledger row verified `proved \| 2 \| Collatz.L683.claim` live at 139.2 PREPARE/PLAN — the stale-cell watch is RESOLVED. Author-record defect lot closed whole (70.9 F4 + 139.1 defects 2–4). No lane action remains. |
| L581-PI | **KERNEL CONTENT LANDED + CAP DISCHARGED** (70.2/70.4/70.5) | Six modules + orbit instance at `lean/Collatz/G2Divergence/L581_SupercriticalCountEscape/`; zero claim surface by design; no exposed mathematical hypothesis (L326 cap discharged in kernel, sharp 40/27 + headroom beside it). Correspondence at `staged/l581_pi/`. Remaining: root-commissioned fidelity audit (queued behind the steward returns). |
| L393(a)+(b) | **KERNEL CONTENT LANDED** (70.3 fragment; 70.5 concrete faces) | Three modules + actual-orbit faces; zero claim surface; (c)+(d) permanently out of fragment scope. Correspondence at `staged/l393/` (digest repair executed 70.7, radioed `D13A01A7`) + `staged/odd_point_connector/`. Remaining: root's cheap re-audit of the repaired staging README (still queued root-side, no return in the 1.28 wave); cross-linking waits on it. |
| L619 | **KERNEL TRIPLE LANDED (70.8)** | Thirteen modules at `lean/Collatz/G0Cycles/L619_CornerPrefixBudgetExclusion/`, pin `Collatz.L619.claim`, grant application #3. Correspondence at `staged/l619_core/`. Remaining for tier 2: root-commissioned fidelity audit (queued). Row tier cell untouched (0). |
| **L325 stage 1** | **KERNEL CONTENT LANDED (139.1) — the row's COMPLETE clause set (a),(b),(c),(e)** | Seven modules at `lean/Collatz/G2Divergence/L325_DivcloseEquivalencePackage/` (Coordinates/OrbitClauses/LogBounds/AnalyticEquivalences/DyadicOccupancy/TameWindow/Content facade), 1,121 lines, plain decls, ZERO claim surface, no pin, no grant application consumed. Landing build: 8,804 jobs, `Manifest.json` regenerated, AUDIT PASS 4,674/149/29 — claims byte-unchanged at 29; manifest delta machine-verified to be EXACTLY the seven modules. Three independent clean-clone gates upstream (ATTACK run3 six-module, CONVERGE §10.1 seven-module, RESOLVE own-driver Phase A) + this seat's landing build all agree 4674/149/29. Ten controls total (nine refutation-class incl. this seat's NC9 at the P_0 empty-product base + the sign-site elaboration mutation); blind transcription probe (CONVERGE) + this seat's own hand-transcription probe both elaborate (probe re-gated under `lake build`, all key decls on the exact trio). Clause (e) was CONVERGE's stretch take — no unrendered filed clause remains; stage 2 starts directly on the rigid triple. Correspondence for the fidelity auditor at `staged/l325_core/` (custody-clean: no machine-local paths, no session artifacts, no manifest checksums). Audit SURVIVED (audits.md 139.1). Courtesy radio to g2p at 139.1 REVIEW. |

## Phase-2 docket (ruling EB00ABFE option (b); priced plan SENT + ACKED `2C0C96B3`; amendment `E2DCADBE`; grant ruling `E7EC705B`)

1. **W1 — L325 (in flight):** stage-1 core LANDED (139.1); the
   `lean/Audit/` fingerprint rider LANDED (139.2 — `sha256Unfolded`,
   additive, EB00ABFE rider 2 DISCHARGED). Next: stage-2 rigid triple +
   `lean:` pin consuming the LAST `51FAA0B7` application —
   **root-CONFIRMED** (E7EC705B: scope extension to the Phase-2-first
   target, three binding conditions verbatim). Stage-2 covers the full
   seven-module package (no clause (e) leg remains). Staleness linter
   (~$5) rides the stage-2 staging iteration.
2. **NEW GRANT BLOCK (E7EC705B): SIX applications** for W2
   (L683-downstream + band coordinate, names reconciled with g2p live
   rows at that PLAN) and W3 (L371/L369/L372/L328) — each unlocked ONLY
   by a scratch-verified, faithfulness-walked triple, conditions (a)
   tier cell untouched, (b) same-iteration courtesy radio, (c) full
   battery green before COMMIT.
3. **L601 lane-owned disclosure repair: LANDED (139.2), lane-side
   CLOSED.** `VacuityFamily.lean` (injective Cantor-space family,
   pd-free at every position, literal-H1 vacuous, DIV*; conjunction
   carrier `vacuityWord_materiality`) + both disclosure surfaces
   repaired (Statement.lean docstring-only — declaration suffix proved
   identical to steward pin `7840f2ce`; Proof/Minimal untouched);
   steward's two failing source-location legs now locate against the
   repaired bytes; no leg regressed. Remaining is not lane-side: root's
   fresh non-author re-audit + g1's card-note half; port's tier-2 gate
   waits on both. L601 tier cell untouched (0).
4. **NEW — residual fingerprint blind-spot repair** (139.2 CONVERGE
   finding, measured 24/29 exposure; conventions.md carries the
   figures): bare-`Collatz` constants tracked by no digest. Recommended
   shape: additive per-claim `sharedDeps` digest (option 2). NOT
   covered by the discharged EB00ABFE rider-2 ruling — needs its own
   sizing at PLAN and, being shared machinery, a root nod (courtesy
   radio sent 139.2). Light-iteration class if option 2.
5. **W4 — G1 sequencing:** root's ruling still pending beyond the L601
   repair item; do not start G1 lifts.
6. **Re-price gate** after L325 stage-2 lands: re-priced remainder
   radioed to root.

## Live blockers

- **Root-side queue (nothing owed lane-side):** L581-PI fidelity audit;
  L619 fidelity audit; L393 staging-README cheap re-audit (blocks
  `staged/l393/` ↔ `staged/odd_point_connector/` cross-linking); L601
  fresh non-author re-audit (UNBLOCKED by the 139.2 lane repair —
  root commissions; g1's card-note half also outstanding).
- **139.2 scratch clones (CONVERGE/RESOLVE):** APFS reflinks under
  `tmp/converge/scratch/` + `tmp/resolve/scratch/` — ~2 GB REAL growth
  (CONVERGE §13 measured; `du` shows ~8 G apiece but apparent).
  Disposable now the byte-set is landed and gates are green; MANAGE
  counts them from the 139.1 floor, at real size.
- **`tmp/` hygiene: SWEEP EXECUTED (139.1 MANAGE).** ~380 GB freed
  (attack 205G→8.2G, converge 132G→16G, resolve 82G→8.4G, attack_l581
  8G→1.6M; volume 663G→464G used, 1.3T free). Kept per plan:
  `tmp/converge/scratch/battery/head_repo`, all of `tmp/review/`, all
  files <10 MB (every archived 70.x record file survives), and all
  139.1 live scratch (attack/dev + candidate + verification dirs,
  converge/scratch, resolve/scratch + promote). Log:
  `tmp/review/sweep_139_1.log` (37 deletions). The next accumulation
  watch restarts from this floor.
- **Battery side-effect convention (found 139.1 MANAGE):** FULL
  evidence legs re-run other fronts' `evidence/main.py` and can rewrite
  their committed outputs with run-noise (elapsed-seconds, the running
  worktree's own path) and drop new untracked output files. Those bytes
  are outside this lane's write fence: restore tracked ones to HEAD
  bytes (`git show HEAD:<f> > <f>`) and delete stray untracked outputs
  before COMMIT — the battery's evidentiary weight is its green log in
  `tmp/review/`, never the output bytes (corpus rule 4).
- **The dependency fence (Seam B):** unchanged — plain decls only, no
  `Collatz.L<m>.*` constants in any closure (L325 landed within it;
  resident plain connector decls are lawful imports).

## Standing notes

- **Reusable asset (139.1): the quantitative clock dictionary.**
  `tclockP_eq_divcloseP` + `nextOddIndex_eq_oddSteps` +
  `oddPointNat_oddSteps` (TameWindow.lean) transfer the correction
  product EXACTLY between the T-clock and the odd-point clock — the
  corpus previously held only the qualitative summability bridge
  (`summable_oddTimes_iff_oddPointValues`). Any G2P argument pricing a
  quantity on one clock now moves it to the other with no loss. Routed
  to g2p by the 139.1 courtesy radio. Door contact checked (CONVERGE
  §12, RESOLVE concur): `face_internal_contradiction`'s non-sweeper
  half is now kernel-certified (`divclose_infinite_tame_forces_divergence`)
  — NOT an unlock (the sweeper pin remains the blocker), but a future
  sweeper instrument meets a certified partner.
- **L325 rendering scope facts (disclosed, for stage 2 and the fidelity
  auditor):** (2)/(3) rendered as bounded monotone partials with
  Tendsto-bridges kernel-certified; ℝ-valued dyadic tsum bracket
  carries condition (1) (ENNReal alternative named, not taken);
  occupancy total with `Nat.card` junk off `hinj` (NC5 witnesses
  load-bearingness); clause-(b) lemmas carry no positivity hypothesis
  (valid strengthening, disclosed); "below" rendered `≤` in the tame
  bound; clause (e) proved at the base point with the filed-shape
  corollary at `s₀`; the filed 18/5 kept (not the optimal 3.476…).
- **Plain-namespace hygiene (70.6, non-blocking):** nine generic
  unprefixed L683 names in the shared `Collatz` namespace; promote to
  `Collatz/Core` only in a dedicated core-refactor iteration, never as
  a side edit. L325's package adds `TOrbitDiverges_iterate` and
  `oddSteps_succ` in resident naming style — same future lot.
- **L581 live-row note (70.9):** the ledger row L581 reads tier 0, no
  pin, no separate L581-PI row; the commission pointer's "(tier 1)" was
  the entry-criterion standing. No stale-pointer radio owed.
- **L326 sharp-constant finding (70.4, Tier-0, radioed to g2p):** filed
  GLOBAL CAP `(10/9)e^{1/3}` provably not sharp; `40/27`
  kernel-certified; true constant `4/3` (computational). Owner action
  is the g2 front's.
- **L601 disclosure repairs, first lot (70.6):** both junk conventions
  disclosed in `Statement.lean`, pd-free vacuity boundary pin in
  `Fidelity.lean` — landed. The verify_l601_fidelity2 DEFECT verdict
  names the REMAINING lot (see docket item 3).

## Calibration headline

Forced kernel lifts run ~0.3–0.55× priced ATTACK on vocabulary-resident
statements; a lift with a novel analytic-certificate module runs near
par (L619 0.91×); L325 stage-1 ran 1.04× on a $20 nominal (clause (c)
analytic leg + six modules — the nominal was set at the class ceiling,
so par here means the class band held). Joint CONVERGE+RESOLVE law
holds at scale: $31.08 actual vs $30 priced on a 1,121-line product —
and the joint line ABSORBED the clause-(e) lift (CONVERGE took the
optional leg inside its line). See calibration.md.
