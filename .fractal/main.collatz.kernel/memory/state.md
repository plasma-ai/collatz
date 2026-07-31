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

## Phase-1 target board (as of 70.4 REVIEW)

| target | status | detail |
| --- | --- | --- |
| L582 | **KERNEL TRIPLE LANDED** (70.2) | `lean/Collatz/G2Divergence/L582_FiniteWordConvergentCompletion/` under root grant `51FAA0B7`, `lean: Collatz.L582.claim` pin applied. Remaining for tier 2: the root-commissioned non-author fidelity audit — auditor reads `staged/l582/`. Never say "tier 2" from this lane. |
| L581-PI | **KERNEL CONTENT LANDED + CAP DISCHARGED** (70.2 fragment; 70.4 unconditional) | Six modules at `lean/Collatz/G2Divergence/L581_SupercriticalCountEscape/` (70.2's three + 70.4's GlobalCapDischarge/GlobalCapSharp/SharpHeadroom); zero claim surface by design. 70.4 discharged the exposed L326 input in the kernel: `l581_globalCap_of_orbit` proves `L581GlobalCap` from `hpos + hT` alone (no `hinf`), and `l581_pi_supercritical_count_escape_of_orbit` states the PI core with exactly its four filed premises — no exposed mathematical hypothesis remains. Sharp constant 40/27 + kernel-certified headroom (40/27 < (10/9)e^{1/3}) landed beside it; audit PASS 3840/115/27. Audits SURVIVED (audits.md 70.2, 70.4). Correspondence at `staged/l581_pi/` (incl. `l326_global_cap_correspondence.md`). Remaining for the row: the root-commissioned fidelity audit. |
| L393(a)+(b) | **KERNEL CONTENT LANDED** (70.3, hypothesis-form fragment) | Three modules at `lean/Collatz/G2Divergence/L393_ExactFactorization/` (Definitions/Factorization/FakeDiv, 17 load-bearing decls, trio axioms, zero claim surface — clauses (c)+(d) permanently out of fragment scope, no `lean:` pin, no grant application consumed). Both (b) sentences exact (fake-DIV emptiness one-direction-only; dip cost `3 * Real.log 2 * (d − W − log₂ x₀)`); (a)'s factorization has NO fake-DIV premise in its type. Audit SURVIVED (audits.md 70.3: hand-transcription probe + three prior purged-clone reproductions). Correspondence at `staged/l393/`. g2p courtesy radio `E94A9BF8`. Remaining for the row: the root-commissioned fidelity audit. g2p's grading LANDED (70.4 parent merge): the (a)+(b) two-cycle verification record is filed on the claim page ("staged for kernel formalization"; pool4 lot 1 + root regrade at 6b3e19e1 both cited); the row's tier is held at 0 by (c)+(d) alone; statement text unchanged from pin 363fde28 — fragment fidelity unaffected. |
| L683 | **open — l683o3 construction leaf AT SEA** (commissioned 70.3 MANAGE; observed 70.4 PREPARE mid-iteration 1: own prepare brief written, nothing committed beyond init — too early to judge from committed diff) | 70.3 PLAN disposition: SPAWN `l683o3` ($260 tranche) rather than lane-level WALL. CONVERGE 70.3 §5 (RESOLVE-adjudicated ADOPT, staged at `tmp/resolve/promote/l683o3_seed_amendment/`) amended the charter: mission = discharge ANY of **`GT6Census` (recommended)** / `GT6DyadicEventual` / `GT6Dyadic` — all three reductions to `GarciaTalFloor` are machine-proved (`L683QualitativeTarget.lean`, sha `154a5c0e…68bb`, compiles in two independent clones, trio axioms). Pre-flight facts for the seed: staged l683 drafts have NO ROT vs current HEAD; the synchronized-pigeonhole checkpoint is the leaf's FIRST checkpoint (merge-free-only pigeonholes are an architectural dead end — the reduction needs synchronized collisions on the orbit range); `GT6Dyadic`'s explicit form is vacuous for `29 ≤ j ≤ 4032` (bite threshold j = 4033) — the qualitative `GT6Census` avoids ~4000 vacuous cases and all explicit-constant analysis. After the leaf: assembly + triple conversion under a grant application is this lane's REVIEW work, from staged bytes only. |

## Live blockers

- **Root grant `51FAA0B7`:** applications remain; only TRIPLES consume
  one (L683's future conversion will; L393 consumed none). Conditions
  per application: tier cell untouched; courtesy radio to the owning
  front same iteration; full battery green before COMMIT.

- **The dependency fence (Seam B):** unchanged — plain decls only, no
  `Collatz.L<m>.*` constants in any closure (L393 landed within it;
  import allowlist machine-checked).

## Standing notes

- **L326 sharp-constant finding (70.4, Tier-0, radioed to g2p):** the
  filed GLOBAL CAP constant `(10/9)e^{1/3}` is provably not sharp —
  `40/27` kernel-certified with the headroom itself a kernel theorem;
  true constant exactly `4/3` (computational evidence, extremal
  search); the 40/27 → 4/3 kernel-proof obstruction is recorded inline
  in `staged/l581_pi/l326_global_cap_correspondence.md` (self-contained
  — no scratch-record pointers). Owner action is the g2 front's; tier
  cells untouched.

## Calibration headline

Forced kernel lifts keep running ~0.4× priced ATTACK (L326 cap: $11.23
vs $25; L393: $12.48 vs $30); the first analytic-leg lift priced no
differently than vocabulary-resident ones — the exact-rational
telescoping route avoided `Real.log` entirely; RESOLVE overruns its
line when it full-depth-verifies a sibling seat's new work
(attack-charge spend, not padding). See calibration.md.
