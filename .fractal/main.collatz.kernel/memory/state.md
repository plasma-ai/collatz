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
updated: 2026-07-31T04:43:21Z
---

# state

## Phase-1 target board (as of 70.3 REVIEW)

| target | status | detail |
| --- | --- | --- |
| L582 | **KERNEL TRIPLE LANDED** (70.2) | `lean/Collatz/G2Divergence/L582_FiniteWordConvergentCompletion/` under root grant `51FAA0B7`, `lean: Collatz.L582.claim` pin applied. Remaining for tier 2: the root-commissioned non-author fidelity audit — auditor reads `staged/l582/`. Never say "tier 2" from this lane. |
| L581-PI | **KERNEL CONTENT LANDED** (70.2, hypothesis-form fragment) | Three modules at `lean/Collatz/G2Divergence/L581_SupercriticalCountEscape/`; zero claim surface by design. Audit SURVIVED (audits.md 70.2). Correspondence at `staged/l581_pi/`. Remaining lift below it is L326 itself (separate pose, not Phase 1). |
| L393(a)+(b) | **KERNEL CONTENT LANDED** (70.3, hypothesis-form fragment) | Three modules at `lean/Collatz/G2Divergence/L393_ExactFactorization/` (Definitions/Factorization/FakeDiv, 17 load-bearing decls, trio axioms, zero claim surface — clauses (c)+(d) permanently out of fragment scope, no `lean:` pin, no grant application consumed). Both (b) sentences exact (fake-DIV emptiness one-direction-only; dip cost `3 * Real.log 2 * (d − W − log₂ x₀)`); (a)'s factorization has NO fake-DIV premise in its type. Audit SURVIVED (audits.md 70.3: hand-transcription probe + three prior purged-clone reproductions). Correspondence at `staged/l393/`. g2p courtesy radio `E94A9BF8`. Remaining for the row: the root-commissioned fidelity audit; the row stays tier 0 (g2p's grading still in flight — live row showed one survived cycle at 70.3). |
| L683 | **open — O3 construction leaf commissioning (70.3 MANAGE)** | 70.3 PLAN disposition: SPAWN `l683o3` ($260 tranche) rather than lane-level WALL. CONVERGE 70.3 §5 (RESOLVE-adjudicated ADOPT, staged at `tmp/resolve/promote/l683o3_seed_amendment/`) amended the charter: mission = discharge ANY of **`GT6Census` (recommended)** / `GT6DyadicEventual` / `GT6Dyadic` — all three reductions to `GarciaTalFloor` are machine-proved (`L683QualitativeTarget.lean`, sha `154a5c0e…68bb`, compiles in two independent clones, trio axioms). Pre-flight facts for the seed: staged l683 drafts have NO ROT vs current HEAD; the synchronized-pigeonhole checkpoint is the leaf's FIRST checkpoint (merge-free-only pigeonholes are an architectural dead end — the reduction needs synchronized collisions on the orbit range); `GT6Dyadic`'s explicit form is vacuous for `29 ≤ j ≤ 4032` (bite threshold j = 4033) — the qualitative `GT6Census` avoids ~4000 vacuous cases and all explicit-constant analysis. After the leaf: assembly + triple conversion under a grant application is this lane's REVIEW work, from staged bytes only. |

## Live blockers

- **display-gate RED on this branch** (upstream defect, radioed
  `4245009B` p6): 2 ROUND-UP displays at
  `math/spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/`
  (`_index.md:359`, `evidence/main.py:54`) arrived with the 1.15/1.16
  parent merge — not on this branch at 70.2 close. This lane's math/ is
  read-only; the fix is g2p's/root's. Blocks the battery's exit 0 (all
  gates before display-gate run green), hence blocks completion
  requirement 2 until repaired upstream. Re-check each PREPARE.

- **Root grant `51FAA0B7`:** applications remain; only TRIPLES consume
  one (L683's future conversion will; L393 consumed none). Conditions
  per application: tier cell untouched; courtesy radio to the owning
  front same iteration; full battery green before COMMIT.

- **The dependency fence (Seam B):** unchanged — plain decls only, no
  `Collatz.L<m>.*` constants in any closure (L393 landed within it;
  import allowlist machine-checked).

## Calibration headline

Forced kernel lifts keep running ~0.4× priced ATTACK (L393: $12.48 vs
$30, after one unpriced exit-143 retry); verification legs ~0.7×;
RESOLVE scales with filing decisions rebuilt, not attack size. See
calibration.md.
