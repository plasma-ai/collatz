---
name: state
desc: |
  Per-target status board for the kernel lane's Phase-1 docket --
  what is landed, staged, in flight, and untouched, with the live
  blockers named. Pruned to current truth every REVIEW, never
  appended as history.
tags: []
sources: []
created: 2026-07-31T00:06:47Z
updated: 2026-07-31T00:06:47Z
---

# state

## Phase-1 target board (as of 70.2 REVIEW)

| target | status | detail |
| --- | --- | --- |
| L582 | **KERNEL TRIPLE LANDED** | Full rigid triple surfaced at `lean/Collatz/G2Divergence/L582_FiniteWordConvergentCompletion/` (Statement/Proof/Fidelity beside the 70.1 Content + D3Bridge) under root grant `51FAA0B7`; `lean: Collatz.L582.claim` pin applied (tier cell untouched), `tools ledger` regenerated, gates green (3117 jobs; 3539 constants / 105 modules / **26 claims**, AUDIT PASS; manifest row `depends: ["L260"]`, trio axioms, statement sha `94df5eb0…`). g2p courtesy radio sent (`58926425`). Remaining for tier 2: the root-commissioned non-author fidelity audit — auditor reads `staged/l582/l582_correspondence.md` + tracked `Fidelity.lean`. Never say "tier 2" from this lane. |
| L581-PI | **KERNEL CONTENT LANDED (hypothesis-form fragment, permanent plain decls)** | Three modules at `lean/Collatz/G2Divergence/L581_SupercriticalCountEscape/`: `Content.lean` (the named PI theorem `Collatz.l581_pi_supercritical_count_escape` — card hypotheses + `L581RatioEscape`, all three conclusions at W+1; inline-proved L325(c) bridge), `Clause326iii.lean` (filed L326(iii) ⇒ H326, kernel-checked), `GlobalCap.lean` (L326 GLOBAL CAP ⇒ clause (iii); mod-3 lemma + packing floor `max ≥ 3p−5` proved outright). Zero claim surface by design (a `Collatz.L581.*` triple would be statement drift — the filed statement includes the corollary). Audit verdict SURVIVED (audits.md 70.2). Correspondence notes at `staged/l581_pi/`. Discharge chain machine-checked down to L326's own statement; the remaining lift is L326 itself (a separate pose, not Phase 1). |
| L683 | **leaf WALLED at O3 (report in; lane disposition = next PLAN)** | Leaf radio `7F17C622` (p6): dossier decomposed the lift into O1–O6; O3 (Garcia–Tal window estimate GT(6) + Heppner census) has no Mathlib coverage, bespoke price $215 vs ~$145 remaining tranche — structural wall, not merely priced out. Sharpening staged at `.fractal/main.collatz.kernel.l683/staged/l683/`: `garciaTalFloor_of_gt6` certifies O3 as the ONLY gap (O1 eliminated, O2/O4–O6 + assembly proved, ~$70 of tree built); O3.c binomial-tail core and O3.a/O3.b affine/carry base proved. Leaf recommends a dedicated O3 construction pose over filing L683 settled. Next PLAN decides: O3 pose vs lane-level WALL (which requires the p6+ radio to root + owning front per NODE.md). |
| L393(a)+(b) | next pose (own-thread, (b) before (a)) | Feasibility read at CONVERGE 70.2 §8 + RESOLVE §6: (a) is pure definitional/logical partition (no number theory); (b) reduces to `Σ < ∞ ⇒ P_∞ < ∞`, and that exp-bound reduction is now MEASURED (kernel-checked probe `l393probe_prod_bounded_of_sum_bounded`, staged at `tmp/resolve/promote/l393_feas/`) — expect (b) unconditional, importing the L581 modules. Clause (c) stays out permanently (metamathematical). Row tier 0 unmoved; page = pin `363fde28`. Re-check the live row before building. |

## Live blockers

- **Seam A: RESOLVED by root grant `51FAA0B7`** — standing license for
  the one-line `lean:` pin + `tools ledger` regen, worth exactly the
  four priced applications (L582 used one). Conditions, binding per
  application: (a) tier cell untouched; (b) courtesy radio to the
  owning front in the same iteration as the edit; (c) full battery
  green before COMMIT. Applies only when a target has a
  scratch-verified, faithfulness-walked TRIPLE — fragments (L581-PI)
  need no pin and land green on their own.
- **The dependency fence (Seam B):** unchanged — manifest `depends`
  records ANY `Collatz.L<m>.*` constant in a claim's closure
  (definitions too); reflint gates it against the page's `depends_on`.
  L581-PI landed within it (plain decls, no surface); L393 expects the
  same shape.

## Calibration headline

Forced-conditional lifts run at ~0.4× priced ATTACK (L581-PI: $14.51
vs $35; L582: $17.62 vs $55). L393 prices own-thread with confidence —
see calibration.md.
