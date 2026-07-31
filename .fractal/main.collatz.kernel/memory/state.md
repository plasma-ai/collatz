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

## Phase-1 target board (as of 70.9 REVIEW)

| target | status | detail |
| --- | --- | --- |
| L582 | **TIER 2 — HOME** (regraded at root 1.19) | Kernel triple landed 70.2 (`lean/Collatz/G2Divergence/L582_FiniteWordConvergentCompletion/`, pin applied); root's non-author fidelity audit confirmed; ledger row now `proved | 2 | Collatz.L582.claim` — the fleet's first tier-2 on divergence ground. No lane action remains. |
| L581-PI | **KERNEL CONTENT LANDED + CAP DISCHARGED** (70.2 fragment; 70.4 unconditional) | Six modules at `lean/Collatz/G2Divergence/L581_SupercriticalCountEscape/` (70.2's three + 70.4's GlobalCapDischarge/GlobalCapSharp/SharpHeadroom); zero claim surface by design. 70.4 discharged the exposed L326 input in the kernel: `l581_globalCap_of_orbit` proves `L581GlobalCap` from `hpos + hT` alone (no `hinf`), and `l581_pi_supercritical_count_escape_of_orbit` states the PI core with exactly its four filed premises — no exposed mathematical hypothesis remains. Sharp constant 40/27 + kernel-certified headroom (40/27 < (10/9)e^{1/3}) landed beside it; corpus audit PASS 3985/120/27 as of 70.5. Audits SURVIVED (audits.md 70.2, 70.4). Correspondence at `staged/l581_pi/` (incl. `l326_global_cap_correspondence.md`). 70.5: `L581OrbitInstance.lean` discharges `hpos`/`hT`/`haper` from any actual divergent positive shortcut orbit (`tOrbitInt` = the ℕ→ℤ cast orbit; eventual periodicity refuted via the repeat⇒bounded pigeonhole), so the concrete face `l581_pi_supercritical_count_escape_actualOrbit` carries only the cell-local `L581TameCofinal` input. Remaining for the row: the root-commissioned fidelity audit. |
| L393(a)+(b) | **KERNEL CONTENT LANDED** (70.3, hypothesis-form fragment) | Three modules at `lean/Collatz/G2Divergence/L393_ExactFactorization/` (Definitions/Factorization/FakeDiv, 17 load-bearing decls, trio axioms, zero claim surface — clauses (c)+(d) permanently out of fragment scope, no `lean:` pin, no grant application consumed). Both (b) sentences exact (fake-DIV emptiness one-direction-only; dip cost `3 * Real.log 2 * (d − W − log₂ x₀)`); (a)'s factorization has NO fake-DIV premise in its type. Audit SURVIVED (audits.md 70.3: hand-transcription probe + three prior purged-clone reproductions). Correspondence at `staged/l393/`. g2p courtesy radio `E94A9BF8`. Remaining for the row: the root-commissioned fidelity audit. g2p's grading LANDED (70.4 parent merge): the (a)+(b) two-cycle verification record is filed on the claim page ("staged for kernel formalization"; pool4 lot 1 + root regrade at 6b3e19e1 both cited); the row's tier is held at 0 by (c)+(d) alone; statement text unchanged from pin 363fde28 — fragment fidelity unaffected. 70.5: the fragment's two disclosed prose renderings are now kernel theorems — `TOrbitDiverges n ↔ L393Divergent (oddPointValue n)` (both directions, no L325 surface imported) and the ι-family instantiated on the concrete family of all positive starts (`L393ActualOrbits.lean`); the concrete faces `l393_fakeDIV_empty_actualOrbit` / `l393_quantified_dip_cost_actualOrbit` render clause (b) on actual divergent shortcut orbits with no abstract sequence hypotheses left (`OddPointExtraction.lean`). Correspondence at `staged/odd_point_connector/` (NOT `staged/l393/` — frozen, see blockers). Audit SURVIVED (audits.md 70.5). |
| L683 | **KERNEL TRIPLE LANDED (70.6)** | Eight modules at `lean/Collatz/SpinePotential/L683_GarciaTalFloor/` (O3dFundamental/CensusCore/QualitativeTarget/CensusAssembly/Dyadic/Statement/Proof/Fidelity — the RESOLVE-adjudicated FIXED byte-set, comment-only delta machine-proven elaboration-invisible), under grant `51FAA0B7` application #2 with `lean: Collatz.L683.claim` pin applied + `tools ledger` regen. Manifest row: exactly `statement`+`claim`, trio axioms, `depends: []` (Seam B). Five gates all emitted the byte-identical manifest `9d97bf40…` (ATTACK run3, CONVERGE re-gate, RESOLVE gates #1/#2, REVIEW real-tree landing build — AUDIT PASS 4207/128/28). Statement fidelity: three blind transcriptions from the row incl. this seat's (`statement` = transcription by kernel `rfl`); seven negative controls across four seats. Audit SURVIVED (audits.md 70.6). Correspondence for the fidelity auditor at `staged/l683_triple/`. Known facts carried: `claim_from_dyadic` is a second packaging of the same census core, NOT an independent route (CONVERGE downgrade, wording repaired in sources+note); census constant ~8.2e8, bite threshold j≈8209 — qualitative claim unaffected, explicit-bound consumers get 963,229 via `finiteSum_le_floorBound cvg_gt6Dyadic`. Remaining for tier 2: the root-commissioned non-author fidelity audit — never say "tier 2" from this lane. Leaf history (leaf 89.2 filed: all three gt6 targets proved trio-clean + two independent routes to `Collatz.GarciaTalFloor` at `staged/l683o3/` — converge_promote (O3dFundamental/GT6CensusAssembly/ConvergeGT6Dyadic + two fidelity probes + `check.sh`), resolve_promote, digests, `component_correspondence.md`, `o3d_obligation_map.md`, `CVG892ScopeNote.lean`; leaf's own record: two adversarial passes + four purged-clone reproductions, audit green 3840/115/27, no tier asserted; leaf on-task throughout, charge exceeded — MANAGE decides retirement/closeout) | 70.3 PLAN disposition: SPAWN `l683o3` ($260 tranche) rather than lane-level WALL. CONVERGE 70.3 §5 (RESOLVE-adjudicated ADOPT, staged at `tmp/resolve/promote/l683o3_seed_amendment/`) amended the charter: mission = discharge ANY of **`GT6Census` (recommended)** / `GT6DyadicEventual` / `GT6Dyadic` — all three reductions to `GarciaTalFloor` are machine-proved (`L683QualitativeTarget.lean`, sha `154a5c0e…68bb`, compiles in two independent clones, trio axioms). Pre-flight facts for the seed: staged l683 drafts have NO ROT vs current HEAD; the synchronized-pigeonhole checkpoint is the leaf's FIRST checkpoint (merge-free-only pigeonholes are an architectural dead end — the reduction needs synchronized collisions on the orbit range); `GT6Dyadic`'s explicit form is vacuous for `29 ≤ j ≤ 4032` (bite threshold j = 4033) — the qualitative `GT6Census` avoids ~4000 vacuous cases and all explicit-constant analysis. After the leaf: assembly + triple conversion under a grant application is this lane's REVIEW work, from staged bytes only. 70.5 substrate landed (`OddPointExtraction.lean` + `OddPointFullOrbit.lean`): the odd-time subtype sum reindexed to the filed Syracuse odd-point sum (`ℕ ≃ OddTOrbitTime n`), and the filed row's second conjunct ("and in fact the full actual-orbit reciprocal sum converges") proved EQUIVALENT to the first — the leaf's remaining kernel burden is the odd-point estimate alone; the divergence word is pinned both ways (`OrbitDivergence.lean`: divergent ⟺ unbounded ⟺ injective orbit). Reduction-draft vocabulary collision settled on paper: pure deletion of four duplicate declarations + one rename when the leaf's product lands (`staged/odd_point_connector/integration_obligation.md`). |
| L619 | **KERNEL TRIPLE LANDED (70.8)** — stage 1 core 70.7 + stage-2 rigid triple 70.8 | Thirteen modules at `lean/Collatz/G0Cycles/L619_CornerPrefixBudgetExclusion/`: the ten stage-1 core modules (70.7) plus the stage-2 rigid triple Statement/Proof/Fidelity (70.8, digests `67070632…`/`14534c48…`/`40365b75…`) under grant `51FAA0B7` application #3, `lean: Collatz.L619.claim` pin applied + `tools ledger` regen. Manifest row: exactly `statement`+`claim`, trio axioms, `depends: []` (Seam B); claims 28→29; landing build AUDIT PASS 4508/141/29, tracked `Manifest.json` byte-identical to all three gate manifests (`6ee7e0bf…` — NOT fidelity evidence: the manifest statement fingerprint is blind to part-body edits, see conventions). `statement = partA ∧ partB ∧ partC ∧ partD`: telescope + closure identity both denominator forms + state/sum binding (a); clause (i)'s FULL four-relation chain under the row's own hypothesis set (b) — the chain-middle `E < (D+1)/t₀` was missing from ATTACK's byte-set, caught by CONVERGE, repaired (discharger `corner_envelope_lt_cap`, already in the stage-1 core), RESOLVE adjudicated ADOPT-repaired; class exclusion in the row's stronger element form, strict `BudgetKilled` only, equality fence a scope note (c); mod-4 minimality residue (d). Three independent clean-clone gates on the landed bytes (CONVERGE `regate_repaired2`, RESOLVE `regate_70_8_resolve`, ATTACK's original on its pre-repair set) + seven distinct negative controls across four seats + REVIEW probe (seven primitive-unfolded row transcriptions via term-mode projections, fresh negative control at `2 ≤ k`→`1 ≤ k`). Audit SURVIVED (audits.md 70.8). Correspondence for the fidelity auditor at `staged/l619_core/` (`l619_stage2_correspondence.md` first section = entry note: RowStatement.lean, then Statement.lean). Courtesy radio `A686DE35` to main.collatz.g0 (p5) incl. the offered Tier-0 `conv_corner_window_three_mod_four` (minimality-free mod-4 at the cell — scratch, not landed, novelty unchecked). Remaining for tier 2: the root-commissioned non-author fidelity audit — never say "tier 2" from this lane. Row 461 tier cell untouched (tier 0). |

## Live blockers

- **`staged/l393/` — freeze RESOLVED into a repair, executed (70.7).**
  `verify_l393_fidelity2` returned TRANSCRIPTION-DEFECT (root radio
  `E53E3EA2`): the staging README carried false SHA-256 digests for
  Definitions.lean and FakeDiv.lean (correct-8-hex-prefix/false-tail
  transcription errors); the fragment itself fidelity-faithful on the
  other five docket points. Repair executed at 70.7 REVIEW per the
  root's explicit order (exactly the two digest strings corrected to
  the landed modules' true values; `SHA256SUMS` regenerated; none of
  the five faithful points touched); radioed `D13A01A7`. L393(a)+(b)
  fidelity standing stays blocked on the root's cheap re-audit of the
  repaired README surface — root-side, nothing further lane-side.
  Cross-linking `staged/odd_point_connector/` into `staged/l393/`
  still waits for that re-audit to close.

- **Phase-2 RULED — option (b)** (`EB00ABFE`, p7, arrived mid-70.9,
  read at RESOLVE): G2P spine FIRST (L325 lift, L683-downstream), G0
  spine SECOND (L371/L369/L372/L328 with the corner-floor certificate
  instrument); **G1 HELD** until `verify_l601_fidelity2` returns (pin
  `7840f2ce`; its verdict triggers G1 sequencing's own ruling). Cap
  RAISED 1,500 → 2,000 — read back from `config.json` at RESOLVE and
  REVIEW (`reserve_budget` 150 unchanged). **Next PLAN owes the root a
  priced Phase-2 plan by radio BEFORE any lift begins** (mission law:
  "never by drift"); the 70.9 swing deliberately started nothing.
  Rider (`236D3B62` ruled in): land the delta-unfolded statement
  fingerprint (or per-part body digests) in `lean/Audit/` as
  shared-machinery repair — a Phase-2 work item, no gate waits on it.
  Scout arming was riding the ruling — now a next-PLAN decision
  (standing exception `30254B70`).

- **`verify_l683_fidelity` is AT SEA on the L683 triple** (pin
  `7840f2ce`), reading `staged/l683_triple` read-only; root says
  nothing owed from this lane. 70.9 repaired two of the bytes it reads
  (D2: stale global-manifest checksum row removed; F4: ledger row
  anchor) — steward heads-up radioed from RESOLVE (`461F558C`, p7) and
  the full five-defect disclosure from REVIEW (`6CC9C690`, p6). The 8
  module digests were and remain valid. L601 fresh re-audit also
  commissioned (`verify_l601_fidelity2`); L581-PI and the L393
  staging-README re-audit queued behind — all root-side.

- **Completion-requirement-2 gate mode caveat (found 70.9,
  both-artifact confirmed):** `scripts/test.sh` computes
  `BASE_REF=$(git merge-base HEAD main || git rev-parse HEAD)`; in a
  clean checkout with no local `main` the fallback silently vacuates
  the two conditional legs (pytest on touched `tools/`, FULL-mode
  touched `math/*/evidence/main.py` runs) while still printing
  `gate battery: all green`. 57 evidence legs are in scope against the
  node tree's merge-base (0 tools paths). Honest reporting: "battery
  unconditional legs green at HEAD" for clean-checkout runs. Decide
  the canonical gate mode at the Phase-2 PLAN.

- **`tmp/` hygiene:** ~368 GB of accumulated seat scratch (attack 164G,
  converge 124G, resolve 73G — mostly regenerable `.lake` trees in
  per-seat clones; volume has 1.2 TiB free). Next PLAN prices a
  deliberate sweep; failure mode otherwise: a full disk presents as a
  red `lake exe cache get` leg with no code cause. CONVERGE's battery
  clone (`tmp/converge/scratch/battery/head_repo`) is the cheap
  battery-re-run vehicle (~3m vs ~10m with a fresh mathlib fetch).

- **Root grant `51FAA0B7`:** THREE applications consumed (L582 at 70.2,
  L683 at 70.6, L619 at 70.8); L393 consumed none (fragment, no
  surface). ONE application remains. Conditions per application: tier
  cell untouched; courtesy radio to the owning front same iteration;
  full battery green before COMMIT. (The 70.7 display-gate fleet
  blocker is REPAIRED upstream and verified green here at 70.8's
  PREPARE and battery — dropped from the blocker list.)

- **The dependency fence (Seam B):** unchanged — plain decls only, no
  `Collatz.L<m>.*` constants in any closure (L393 landed within it;
  import allowlist machine-checked).

## Standing notes

- **Staged-surface custody repair (70.9):** the pre-audit sweep found
  the staged fidelity-audit entry surface NOT audit-clean at HEAD
  `72a4d537` — five temporal-custody defects (D1 stale evidence-driver
  hash, D2 mutable-manifest checksum row, F3 stale negative assertion
  on `Collatz.L619`, F4 wrong ledger line anchor L647-for-L683, F5
  consumed landing preconditions), all found by the three-seat chain
  (ATTACK 2, CONVERGE 3), RESOLVE-adopted, and applied at REVIEW's pen
  to `staged/l619_dossier`, `staged/l683_triple`, `staged/l619_core`,
  `staged/l581_pi`. Post-apply sweep: 46 occurrences / 44 distinct /
  46 PASS, exit 0; `shasum -c` 8/8 OK in place; no checksum manifest
  needed regeneration. Sub-class taxonomy + prevention conventions in
  `conventions.md` (staged-surface temporal custody). Verdict SURVIVED
  (audits.md 70.9). Disclosure `6CC9C690`; audits SURVIVED chain
  unbroken.

- **L581 live-row note (70.9 reconciliation):** the ledger row L581
  reads tier 0 with no `lean:` pin and no separate L581-PI row; the
  commission pointer's "(tier 1)" described the PI core's
  two-survived-cycles standing at commissioning (the KERNEL-NEXT entry
  criterion), not the row cell. Row neither refuted nor relocated — no
  stale-pointer radio owed; lane's landed content asserts nothing.

- **L601 disclosure repairs EXECUTED (70.6, root directive `93A2EED7`
  item 1):** `G1Tower/L601_TapeInfinitudeForm/Statement.lean` header
  now discloses BOTH junk conventions (ones-tail depth `⊤` AND the
  pd-free `WordH1` implication-form vacuity — the intended reading per
  the verify_l601_fidelity report); `Fidelity.lean` carries the new
  pd-free vacuity boundary pin (eventually-no-pd ⇒ `WordH1` vacuously).
  Both compiled in the 70.6 landing build; manifest unchanged
  (comment+example only, machine-confirmed byte-identical
  `9d97bf40…`). The card-note half routes to g1 (not this lane);
  port's L601 tier-2 gate still waits on a fresh re-audit — root
  informed by reply on `93A2EED7`.

- **Plain-namespace hygiene (70.6, non-blocking):** the L683 package
  lands nine generic unprefixed names in the shared `Collatz`
  namespace (`collatzT_pos`, `collatzT_iterate_pos`,
  `binomial_upper_tail_le`, `exp_add_exp_neg_le`, `one_add_exp_eq`,
  `sum_choose_mul_exp`, `linGeom_le_tsum`, `card_le_two_pow`,
  `blockSum_le_card`); no fully-qualified collision at HEAD. Promote
  to `Collatz/Core` in a future core-refactor iteration — never as a
  side edit (would break verified-byte custody).

- **L326 sharp-constant finding (70.4, Tier-0, radioed to g2p):** the
  filed GLOBAL CAP constant `(10/9)e^{1/3}` is provably not sharp —
  `40/27` kernel-certified with the headroom itself a kernel theorem;
  true constant exactly `4/3` (computational evidence, extremal
  search); the 40/27 → 4/3 kernel-proof obstruction is recorded inline
  in `staged/l581_pi/l326_global_cap_correspondence.md` (self-contained
  — no scratch-record pointers). Owner action is the g2 front's; tier
  cells untouched.

## Calibration headline

Forced kernel lifts run ~0.4–0.55× priced ATTACK on vocabulary-resident
statements (five points: L581-PI 0.41×, L582 0.32×, L393 0.42×,
L326-cap 0.45×, connector 0.55×) — but a lift carrying a NOVEL
analytic-certificate module runs near par (L619 stage 1: 0.91×, and the
seat closed the optional stretch inside the line). Verification/assembly
ATTACKs also run at par (70.6). Joint CONVERGE+RESOLVE law holds: price
by expected product size (~$29 actual vs $34 priced at 70.7 on a
~2,900-line ten-module product). See calibration.md.
