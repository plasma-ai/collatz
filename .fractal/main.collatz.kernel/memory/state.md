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
updated: 2026-07-31T09:21:11Z
---

# state

## Phase-1 target board (as of 70.5 REVIEW)

| target | status | detail |
| --- | --- | --- |
| L582 | **KERNEL TRIPLE LANDED** (70.2) | `lean/Collatz/G2Divergence/L582_FiniteWordConvergentCompletion/` under root grant `51FAA0B7`, `lean: Collatz.L582.claim` pin applied. Remaining for tier 2: the root-commissioned non-author fidelity audit — auditor reads `staged/l582/`. Never say "tier 2" from this lane. |
| L581-PI | **KERNEL CONTENT LANDED + CAP DISCHARGED** (70.2 fragment; 70.4 unconditional) | Six modules at `lean/Collatz/G2Divergence/L581_SupercriticalCountEscape/` (70.2's three + 70.4's GlobalCapDischarge/GlobalCapSharp/SharpHeadroom); zero claim surface by design. 70.4 discharged the exposed L326 input in the kernel: `l581_globalCap_of_orbit` proves `L581GlobalCap` from `hpos + hT` alone (no `hinf`), and `l581_pi_supercritical_count_escape_of_orbit` states the PI core with exactly its four filed premises — no exposed mathematical hypothesis remains. Sharp constant 40/27 + kernel-certified headroom (40/27 < (10/9)e^{1/3}) landed beside it; corpus audit PASS 3985/120/27 as of 70.5. Audits SURVIVED (audits.md 70.2, 70.4). Correspondence at `staged/l581_pi/` (incl. `l326_global_cap_correspondence.md`). 70.5: `L581OrbitInstance.lean` discharges `hpos`/`hT`/`haper` from any actual divergent positive shortcut orbit (`tOrbitInt` = the ℕ→ℤ cast orbit; eventual periodicity refuted via the repeat⇒bounded pigeonhole), so the concrete face `l581_pi_supercritical_count_escape_actualOrbit` carries only the cell-local `L581TameCofinal` input. Remaining for the row: the root-commissioned fidelity audit. |
| L393(a)+(b) | **KERNEL CONTENT LANDED** (70.3, hypothesis-form fragment) | Three modules at `lean/Collatz/G2Divergence/L393_ExactFactorization/` (Definitions/Factorization/FakeDiv, 17 load-bearing decls, trio axioms, zero claim surface — clauses (c)+(d) permanently out of fragment scope, no `lean:` pin, no grant application consumed). Both (b) sentences exact (fake-DIV emptiness one-direction-only; dip cost `3 * Real.log 2 * (d − W − log₂ x₀)`); (a)'s factorization has NO fake-DIV premise in its type. Audit SURVIVED (audits.md 70.3: hand-transcription probe + three prior purged-clone reproductions). Correspondence at `staged/l393/`. g2p courtesy radio `E94A9BF8`. Remaining for the row: the root-commissioned fidelity audit. g2p's grading LANDED (70.4 parent merge): the (a)+(b) two-cycle verification record is filed on the claim page ("staged for kernel formalization"; pool4 lot 1 + root regrade at 6b3e19e1 both cited); the row's tier is held at 0 by (c)+(d) alone; statement text unchanged from pin 363fde28 — fragment fidelity unaffected. 70.5: the fragment's two disclosed prose renderings are now kernel theorems — `TOrbitDiverges n ↔ L393Divergent (oddPointValue n)` (both directions, no L325 surface imported) and the ι-family instantiated on the concrete family of all positive starts (`L393ActualOrbits.lean`); the concrete faces `l393_fakeDIV_empty_actualOrbit` / `l393_quantified_dip_cost_actualOrbit` render clause (b) on actual divergent shortcut orbits with no abstract sequence hypotheses left (`OddPointExtraction.lean`). Correspondence at `staged/odd_point_connector/` (NOT `staged/l393/` — frozen, see blockers). Audit SURVIVED (audits.md 70.5). |
| L683 | **l683o3 DISCHARGED — staged package MERGED (70.6 PREPARE, merge commit 9707c408); promotion into `lean/` is this lane's work** (leaf 89.2 filed: all three gt6 targets proved trio-clean + two independent routes to `Collatz.GarciaTalFloor` at `staged/l683o3/` — converge_promote (O3dFundamental/GT6CensusAssembly/ConvergeGT6Dyadic + two fidelity probes + `check.sh`), resolve_promote, digests, `component_correspondence.md`, `o3d_obligation_map.md`, `CVG892ScopeNote.lean`; leaf's own record: two adversarial passes + four purged-clone reproductions, audit green 3840/115/27, no tier asserted; leaf on-task throughout, charge exceeded — MANAGE decides retirement/closeout) | 70.3 PLAN disposition: SPAWN `l683o3` ($260 tranche) rather than lane-level WALL. CONVERGE 70.3 §5 (RESOLVE-adjudicated ADOPT, staged at `tmp/resolve/promote/l683o3_seed_amendment/`) amended the charter: mission = discharge ANY of **`GT6Census` (recommended)** / `GT6DyadicEventual` / `GT6Dyadic` — all three reductions to `GarciaTalFloor` are machine-proved (`L683QualitativeTarget.lean`, sha `154a5c0e…68bb`, compiles in two independent clones, trio axioms). Pre-flight facts for the seed: staged l683 drafts have NO ROT vs current HEAD; the synchronized-pigeonhole checkpoint is the leaf's FIRST checkpoint (merge-free-only pigeonholes are an architectural dead end — the reduction needs synchronized collisions on the orbit range); `GT6Dyadic`'s explicit form is vacuous for `29 ≤ j ≤ 4032` (bite threshold j = 4033) — the qualitative `GT6Census` avoids ~4000 vacuous cases and all explicit-constant analysis. After the leaf: assembly + triple conversion under a grant application is this lane's REVIEW work, from staged bytes only. 70.5 substrate landed (`OddPointExtraction.lean` + `OddPointFullOrbit.lean`): the odd-time subtype sum reindexed to the filed Syracuse odd-point sum (`ℕ ≃ OddTOrbitTime n`), and the filed row's second conjunct ("and in fact the full actual-orbit reciprocal sum converges") proved EQUIVALENT to the first — the leaf's remaining kernel burden is the odd-point estimate alone; the divergence word is pinned both ways (`OrbitDivergence.lean`: divergent ⟺ unbounded ⟺ injective orbit). Reduction-draft vocabulary collision settled on paper: pure deletion of four duplicate declarations + one rename when the leaf's product lands (`staged/odd_point_connector/integration_obligation.md`). |
| L619 | **NEW TARGET — row read, unpriced** (root radio `A7353AE3`, arrived 70.5; parent 1.17 iteration note confirms "l619 ruled into kernel targets") | 70.6 PREPARE read the live row: `math/lemmas.md` L619, g0_cycles, tier 0, `L619_corner_prefix_budget_exclusion` — corner-cell prefix-budget exclusion theorem (shortcut map; cell K/A/Delta with t_0/X*/D pinned integers; clause (i) budget cap `b·t_0 < (D+1)·3^f` for k ≤ 122 excluding shared-prefix classes from cell cycles, clause (ii) minimality residue x ≡ 3 mod 4; explicit NOT-claimed fence incl. the word-descent sieve branch). Large single-statement lift with heavy integer constants but elementary mechanism (invariant `Y_i`, adjacent-swap tail minimum). helm/ledger.md Position section still names only the original four targets — the ruling is radio-borne. No dossier read, no pricing. PLAN sequences it against the L683 promotion. |

## Live blockers

- **`staged/l393/` FROZEN** (root radio `A7353AE3`, 70.5): two root
  fidelity stewards in flight (`verify_l582_fidelity`,
  `verify_l393_fidelity`); no writes to `staged/l393/` until the
  steward's verdict lands; the `lean/` landing lane is explicitly not
  frozen (the directive's own words). If either steward flags a
  disclosed L393 rendering, the repair is already landed
  (`L393ActualOrbits.lean`). The 70.5 connector notes live at
  `staged/odd_point_connector/`; cross-link into `staged/l393/` only
  after the freeze lifts.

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

Forced kernel lifts keep running ~0.4–0.55× priced ATTACK — five
consecutive points (L581-PI 0.41×, L582 0.32×, L393 0.42×, L326-cap
0.45×, connector 0.55×). New joint-line law confirmed at 70.5: when
CONVERGE invents beyond the pose, RESOLVE's verify-at-depth scales
with the invention, not the pose — price CONVERGE+RESOLVE jointly by
expected product size (joint $36 actual vs $20 priced at 70.5; the
overrun carried four extra modules, attack-charge, not padding). See
calibration.md.
