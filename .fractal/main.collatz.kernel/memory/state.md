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

## Phase-1 target board (as of 70.6 REVIEW)

| target | status | detail |
| --- | --- | --- |
| L582 | **KERNEL TRIPLE LANDED** (70.2) | `lean/Collatz/G2Divergence/L582_FiniteWordConvergentCompletion/` under root grant `51FAA0B7`, `lean: Collatz.L582.claim` pin applied. Remaining for tier 2: the root-commissioned non-author fidelity audit — auditor reads `staged/l582/`. Never say "tier 2" from this lane. |
| L581-PI | **KERNEL CONTENT LANDED + CAP DISCHARGED** (70.2 fragment; 70.4 unconditional) | Six modules at `lean/Collatz/G2Divergence/L581_SupercriticalCountEscape/` (70.2's three + 70.4's GlobalCapDischarge/GlobalCapSharp/SharpHeadroom); zero claim surface by design. 70.4 discharged the exposed L326 input in the kernel: `l581_globalCap_of_orbit` proves `L581GlobalCap` from `hpos + hT` alone (no `hinf`), and `l581_pi_supercritical_count_escape_of_orbit` states the PI core with exactly its four filed premises — no exposed mathematical hypothesis remains. Sharp constant 40/27 + kernel-certified headroom (40/27 < (10/9)e^{1/3}) landed beside it; corpus audit PASS 3985/120/27 as of 70.5. Audits SURVIVED (audits.md 70.2, 70.4). Correspondence at `staged/l581_pi/` (incl. `l326_global_cap_correspondence.md`). 70.5: `L581OrbitInstance.lean` discharges `hpos`/`hT`/`haper` from any actual divergent positive shortcut orbit (`tOrbitInt` = the ℕ→ℤ cast orbit; eventual periodicity refuted via the repeat⇒bounded pigeonhole), so the concrete face `l581_pi_supercritical_count_escape_actualOrbit` carries only the cell-local `L581TameCofinal` input. Remaining for the row: the root-commissioned fidelity audit. |
| L393(a)+(b) | **KERNEL CONTENT LANDED** (70.3, hypothesis-form fragment) | Three modules at `lean/Collatz/G2Divergence/L393_ExactFactorization/` (Definitions/Factorization/FakeDiv, 17 load-bearing decls, trio axioms, zero claim surface — clauses (c)+(d) permanently out of fragment scope, no `lean:` pin, no grant application consumed). Both (b) sentences exact (fake-DIV emptiness one-direction-only; dip cost `3 * Real.log 2 * (d − W − log₂ x₀)`); (a)'s factorization has NO fake-DIV premise in its type. Audit SURVIVED (audits.md 70.3: hand-transcription probe + three prior purged-clone reproductions). Correspondence at `staged/l393/`. g2p courtesy radio `E94A9BF8`. Remaining for the row: the root-commissioned fidelity audit. g2p's grading LANDED (70.4 parent merge): the (a)+(b) two-cycle verification record is filed on the claim page ("staged for kernel formalization"; pool4 lot 1 + root regrade at 6b3e19e1 both cited); the row's tier is held at 0 by (c)+(d) alone; statement text unchanged from pin 363fde28 — fragment fidelity unaffected. 70.5: the fragment's two disclosed prose renderings are now kernel theorems — `TOrbitDiverges n ↔ L393Divergent (oddPointValue n)` (both directions, no L325 surface imported) and the ι-family instantiated on the concrete family of all positive starts (`L393ActualOrbits.lean`); the concrete faces `l393_fakeDIV_empty_actualOrbit` / `l393_quantified_dip_cost_actualOrbit` render clause (b) on actual divergent shortcut orbits with no abstract sequence hypotheses left (`OddPointExtraction.lean`). Correspondence at `staged/odd_point_connector/` (NOT `staged/l393/` — frozen, see blockers). Audit SURVIVED (audits.md 70.5). |
| L683 | **KERNEL TRIPLE LANDED (70.6)** | Eight modules at `lean/Collatz/SpinePotential/L683_GarciaTalFloor/` (O3dFundamental/CensusCore/QualitativeTarget/CensusAssembly/Dyadic/Statement/Proof/Fidelity — the RESOLVE-adjudicated FIXED byte-set, comment-only delta machine-proven elaboration-invisible), under grant `51FAA0B7` application #2 with `lean: Collatz.L683.claim` pin applied + `tools ledger` regen. Manifest row: exactly `statement`+`claim`, trio axioms, `depends: []` (Seam B). Five gates all emitted the byte-identical manifest `9d97bf40…` (ATTACK run3, CONVERGE re-gate, RESOLVE gates #1/#2, REVIEW real-tree landing build — AUDIT PASS 4207/128/28). Statement fidelity: three blind transcriptions from the row incl. this seat's (`statement` = transcription by kernel `rfl`); seven negative controls across four seats. Audit SURVIVED (audits.md 70.6). Correspondence for the fidelity auditor at `staged/l683_triple/`. Known facts carried: `claim_from_dyadic` is a second packaging of the same census core, NOT an independent route (CONVERGE downgrade, wording repaired in sources+note); census constant ~8.2e8, bite threshold j≈8209 — qualitative claim unaffected, explicit-bound consumers get 963,229 via `finiteSum_le_floorBound cvg_gt6Dyadic`. Remaining for tier 2: the root-commissioned non-author fidelity audit — never say "tier 2" from this lane. Leaf history (leaf 89.2 filed: all three gt6 targets proved trio-clean + two independent routes to `Collatz.GarciaTalFloor` at `staged/l683o3/` — converge_promote (O3dFundamental/GT6CensusAssembly/ConvergeGT6Dyadic + two fidelity probes + `check.sh`), resolve_promote, digests, `component_correspondence.md`, `o3d_obligation_map.md`, `CVG892ScopeNote.lean`; leaf's own record: two adversarial passes + four purged-clone reproductions, audit green 3840/115/27, no tier asserted; leaf on-task throughout, charge exceeded — MANAGE decides retirement/closeout) | 70.3 PLAN disposition: SPAWN `l683o3` ($260 tranche) rather than lane-level WALL. CONVERGE 70.3 §5 (RESOLVE-adjudicated ADOPT, staged at `tmp/resolve/promote/l683o3_seed_amendment/`) amended the charter: mission = discharge ANY of **`GT6Census` (recommended)** / `GT6DyadicEventual` / `GT6Dyadic` — all three reductions to `GarciaTalFloor` are machine-proved (`L683QualitativeTarget.lean`, sha `154a5c0e…68bb`, compiles in two independent clones, trio axioms). Pre-flight facts for the seed: staged l683 drafts have NO ROT vs current HEAD; the synchronized-pigeonhole checkpoint is the leaf's FIRST checkpoint (merge-free-only pigeonholes are an architectural dead end — the reduction needs synchronized collisions on the orbit range); `GT6Dyadic`'s explicit form is vacuous for `29 ≤ j ≤ 4032` (bite threshold j = 4033) — the qualitative `GT6Census` avoids ~4000 vacuous cases and all explicit-constant analysis. After the leaf: assembly + triple conversion under a grant application is this lane's REVIEW work, from staged bytes only. 70.5 substrate landed (`OddPointExtraction.lean` + `OddPointFullOrbit.lean`): the odd-time subtype sum reindexed to the filed Syracuse odd-point sum (`ℕ ≃ OddTOrbitTime n`), and the filed row's second conjunct ("and in fact the full actual-orbit reciprocal sum converges") proved EQUIVALENT to the first — the leaf's remaining kernel burden is the odd-point estimate alone; the divergence word is pinned both ways (`OrbitDivergence.lean`: divergent ⟺ unbounded ⟺ injective orbit). Reduction-draft vocabulary collision settled on paper: pure deletion of four duplicate declarations + one rename when the leaf's product lands (`staged/odd_point_connector/integration_obligation.md`). |
| L619 | **STAGE-1 KERNEL CORE LANDED (70.7)** — stage 2 (rigid triple) is 70.8's pose | Ten modules at `lean/Collatz/G0Cycles/L619_CornerPrefixBudgetExclusion/` (Constants/CornerFloorCertificate/PrefixState/BudgetIdentity/TailSwap/TailMinimum/Cap from ATTACK + MinimalityResidue/ThresholdIrrational/RowStatement from CONVERGE), plain declarations, ZERO claim surface (28 claims unchanged), manifest regenerated, landing build AUDIT PASS 4496/138/28. Every row-461 sentence has a named kernel declaration: CERT-POS/HI/LO + strict sandwich `t₀ < T < t₀+1` + literal `⌊T⌋ = t₀` + mod-3/mod-8 residues (the corner-floor certificate, exact-rational atanh brackets, never materializing `2^A`/`3^K`); state/sum binding; Y-telescope + closure `B_A = (x+1)Δ/3^K` (the local L371(i) rendering); tail swap/minimum; k ≤ 122 cap + strict class exclusion (element form, closure-only, equality deliberately not excluded); clause-(ii) mod-4 residue (choice-free: `[propext, Quot.sound]`). Three independent gates (attack `purged_gate_03`, CONVERGE `cvg_gate_ten_final` 122-decl sweep, RESOLVE `rsv_gate_ten` digest-pinned) + REVIEW probe (eight row-transcriptions + fresh negative control at the telescope's +1). Audit SURVIVED (audits.md 70.7). Correspondence for the fidelity auditor at `staged/l619_core/` (README + correspondence.md + addendum + stage-2 design notes). Three recorded variances (tail-minimum proved by structural induction, swap mechanism rendered standalone; cap minimal-hypothesis strengthening with row-verbatim wrappers in RowStatement; demo widths ≠ kernel-certificate widths — demo remainder tighter by (2n+1)) — all disclosed, fidelity-audit briefing items, not drift. Stage 2 (70.8): rigid `Collatz.L619` Statement/Proof/Fidelity + pin under grant `51FAA0B7` app #3, manifest 28→29; design notes at `staged/l619_core/l619_stage2_statement_design.md`; pre-priced ~$45–60. Row 461 tier cell untouched (tier 0); the mod-4 clause and `BudgetKilled` def-minting are covered in the design notes. |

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

- **Phase-2 priced plan radioed** (`1592A696`, p6, 70.7): scope options
  (a) G2P-only / (b) G2P+G0 / (c) all-three-with-raise, own-thread-first
  pricing off stage-1 actuals (~$70 vs the dossier's $290–450 leaf
  band). No Phase-2 work starts before root's ruling; default posture:
  70.8 ships L619 stage 2, then holds at (a)-ready. Scout arming rides
  the ruling (standing exception `30254B70` holds meanwhile).

- **Root commissions queued post-merge** (`E53E3EA2` item 2): the L683
  non-author fidelity audit and the L601 fresh re-audit both wait on
  our `0c557eaa`+ commits reaching mainline at root's next PREPARE —
  root-side, nothing owed from this lane.

- **`tools display-gate` BROKEN FLEET-WIDE by upstream content** (found
  70.7 REVIEW): two dishonest displays in
  `math/spine_potential/L527_g1_tower_kill/leads/corridor_family_dimension/_index.md`
  lines 351 (`61/48 = 1.2708`, ROUND-DOWN, no ellipsis) and 355
  (`1/35 = 0.0286`, ROUND-UP), filed at root 1.18 (`448c4451`),
  inherited via the 1.19 merge. Every battery halts at display-gate
  until repaired; `math/` is read-only for this lane — radioed root at
  p6 (`9A43A02C`) with the exact two-character fix. Battery status
  70.7: ledger + wiki×3 + ledger --check + reflint green; display-gate
  exit 1 on exactly these two; the 44 touched evidence legs run
  separately (full mode).

- **Root grant `51FAA0B7`:** TWO applications consumed (L582 at 70.2,
  L683 at 70.6); L393 consumed none (fragment, no surface). Conditions
  per application: tier cell untouched; courtesy radio to the owning
  front same iteration; full battery green before COMMIT.

- **The dependency fence (Seam B):** unchanged — plain decls only, no
  `Collatz.L<m>.*` constants in any closure (L393 landed within it;
  import allowlist machine-checked).

## Standing notes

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
