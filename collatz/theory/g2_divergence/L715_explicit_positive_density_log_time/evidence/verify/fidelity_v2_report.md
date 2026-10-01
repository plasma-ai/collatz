---
name: theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_report
title: L715 independent whole-statement fidelity examination
desc: |
  Edited publication of the independent L715 fidelity reviewer's mathematical
  report, preserving its findings and limitations. The sibling graded
  assessment controls accepted coverage and standing.
tags: []
sources: []
created: 2026-09-07T16:38:27Z
updated: 2026-09-07T16:38:27Z
---

# L715 independent whole-statement fidelity examination

***

## Editorial note and controlling assessment

This is an **edited publication**, not a verbatim copy or a new independent examination.
Its source is the reviewer report submitted at the review revision named under Subject below.
The [graded assessment](fidelity_v2_graded.md) controls the accepted findings, keeper coverage,
reproduction instructions, and any resulting standing. Assertions below that a check compiled,
was kernel-checked, or established a correspondence are preserved historical reviewer claims;
publication here neither repairs nor endorses an unsupported assertion.

The publication edits are limited to:

- Adding wiki metadata, this note, portable asset links, and explicit historical labels on
  check descriptions and rerun instructions.
- Describing the reviewer by model and examination role, and reducing its operating
  configuration to the relevant independence facts; removing the subscription command and
  timestamp while retaining the reported isolation facts.
- Reducing extraction and environment-check commands to their reported identity results; removing
  the process-table item from the excluded-reading list and the redundant workspace-alias list.
  The subject-drift and boundary-event assertions remain, qualified by the graded assessment.
- Removing the private raw-log, input-administration, and mutation-harness hash inventory while
  retaining the three submitted Lean sources by path. The absent mutation scripts are identified
  as historical private files; their proposed mutations and the lack of executed results remain.
- Distinguishing private historical log references from retained source evidence, linking the
  reconstructed earlier source, and pointing historical rerun instructions to the controlling
  retained reproduction procedure.
- Identifying the frozen subject, the submitted report and the examined inputs by revision and
  repository path in place of the file digests the submitted report carried; the retained assets
  under `../assets/fidelity_v2/` are the preserved reviewed bytes. In the same edition the
  inventory `subject.json` and the assets `native/manifest-L715.json`, `paper-identity.json` and
  `source/excerpt-index.json` were edited to remove digest members, and the reproduction helpers
  `independent/source-manifest.json`, `independent/README.md` and `independent/reproduce.py` were
  edited to drop their per-file digests and the digest check that read them; every other
  preserved asset is byte-identical to the filed file, except that the nine governing-policy
  pages, byte-identical to the committed files at the native source revision, are cited by
  revision and path in `subject.json` instead of being kept as copies, and two comment spellings
  in `independent/Fidelity.lean` and `independent/FidelitySpec.lean` are written in American
  English under convention 9 with no declaration changed; the mathematical fields of the four
  edited subject files (byte ranges, statement digests, identity fields) are unchanged.
  `native/manifest-L715.json` is the L715 row of `lean/Manifest.json` as `lake exe audit --emit`
  wrote it at the native source revision
  `f5da34aad648e87bf63875d61a35beeaa56bf428`; its `statement.sha256` and
  `statement.sha256Unfolded` fingerprints are that tool's own output for the audited statement
  and are kept as part of the reviewed subject.

The mathematical restatement, checklist findings, correspondence calculations, attacks,
consequence analysis, verdict, keeper-check descriptions, and limitations are retained.
No mathematical finding or suspected overclaim has been silently corrected. Raw logs remain
private and provide no corpus warrant. Paths in the examined-input list are relative to the
[frozen subject assets](../assets/fidelity_v2/subject.json); historical code and log names below
are interpreted through the publication notes and do not promise absent files in this directory.

## Subject

- **Claim.** L715, "explicit positive-density Collatz convergence in ordinary logarithmic time".
  Native surface `Collatz.L715.statement` (Prop) with `Collatz.L715.claim : Collatz.L715.statement`;
  module `Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Statement`.
  Map convention: the ordinary (charter) map `Collatz.collatzC`, `C(n) = n/2` (n even), `3n+1` (n odd).
- **Assignment type.** Independent kernel/prose/source whole-statement fidelity examination
  (commission "L715 independent fidelity commission"). Not a tier-1 proof audit; not a focused
  decision review; no tier is asserted here and this report is not self-graded.
- **Frozen subject.** Review revision `f1f9195dffcd7b88641c4eb84eb7f0cfb2247aa6` (external
  validation commit), parent = native source revision `f5da34aad648e87bf63875d61a35beeaa56bf428`,
  source tree `6ecaf96bddf8da2efa1067fbdeaaf3a63e29087b` (identities confirmed by the reviewer).
  The review revision is not in this repository's history; the native source revision is. The
  exact reviewed pages are preserved as plain files under `../assets/fidelity_v2/`, listed by
  asset path and original path in the [subject inventory](../assets/fidelity_v2/subject.json);
  the governing-policy pages it lists are the committed files at the native source revision,
  cited by revision and path. The four digest-member edits are disclosed in the publication
  notes above.
  The reviewer reported extracting 32 explicit paths from that revision; every one of the 31
  allowed inventory entries was byte-identical to the frozen asset. The excluded `record/`
  entry was absent from the reviewer's extraction, and the supplied mathematical inputs were
  byte-identical to it. The private input-verification record is not retained as a public warrant;
  the inventory and frozen assets identify the subject retained here.
- **Exact bytes examined (asset-relative).**
  `native/claim-statement.txt`; `native/claim-consequences.txt`;
  `native/manifest-L715.json`; `native/public-types.txt`;
  `native/lean/Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/Statement.lean.txt`;
  `…/Constants.lean.txt`; `native/lean/Collatz/Core.lean.txt`;
  `Core/Maps.lean.txt`; `Core/Orbits.lean.txt`; `Core/ParityVec.lean.txt`;
  `Core/CycleEquation.lean.txt`; `source/public-expressions.txt`;
  `source/arithmetic-expressions.txt`; `source/excerpt-index.json`;
  `mathematical-specification.md.txt`; `paper-identity.json`;
  `environment/lean/{lean-toolchain, lakefile.toml, lake-manifest.json}`;
  license notices `source/{LICENSE, NOTICE, RIGHTS.md}`.
- **Keeper code.** [FidelitySpec.lean](../assets/fidelity_v2/independent/FidelitySpec.lean)
  (transcribed recipe), [Fidelity.lean](../assets/fidelity_v2/independent/Fidelity.lean)
  (kernel-checked statement-side checks) and
  [FidelityBridge.lean](../assets/fidelity_v2/independent/FidelityBridge.lean) (constant
  equalities; elaboration-level only on this toolchain, see "Keeper checks") are retained as
  submitted source. The preceding coverage descriptions are the reviewer's historical claims;
  the [graded assessment](fidelity_v2_graded.md) controls their accepted scope. The original
  instructions and claimed coverage appear under "Keeper checks" below.

## Independence

- **Reviewer.** The independent L715 fidelity reviewer used `claude-fable-5-1` in a fresh
  isolated context. The reviewer reported no prior role in L715 authorship, adaptation,
  planning, or review collaboration; prior work was limited to preparing this examination. The
  review was blind and isolated from synchronization and other agents.
- **Communication and reading isolation.** The reviewer reported an initially empty subscription
  list and no inbound message, ruling, or steering. No web access, other worktree, sibling verdict,
  author plan, or author narrative was read.
- **Allowed material actually read.** Governing policy pages at revision `f5da34aa`:
  `README.md`, `campaign/AGENTS.md`, `wiki/verification.md` (full), `wiki/anatomy.md` (full),
  `campaign/guides/verification.md` (full), `lean/README.md` (full), `wiki/lean_authoring.md`
  section "Statement fidelity and data discipline" only (plus its heading list),
  `wiki/approach_vetting.md` heading list and the sections "Countermodels for statistical and
  storage arguments" and "Record the useful mathematics faithfully". Root `AGENTS.md` at the same
  revision was loaded as operating instructions. Mathematical inputs: every file listed under
  "Exact bytes examined". Mathlib definitional sources read textually, all inside the commission's
  item-6 list: `Data/Nat/Count.lean` (`Nat.count`, `count_eq_card_filter_range`, `count_mono_left`),
  `Logic/Function/Iterate.lean` (`Nat.iterate`), `Data/Nat/Log.lean` (`Nat.clog`),
  `Data/Nat/NthRoot/Defs.lean` (`Nat.nthRoot` header and doc), `Analysis/SpecialFunctions/Log/Basic.lean`
  (`Real.log` definition; names `log_nonneg`, `log_pow`, `log_le_sub_one_of_pos`,
  `one_sub_inv_le_log_of_pos`). No other mathlib file was opened; other lemmas used by the keeper are
  compiler-loaded by name only (`Nat.find_min'`, `Nat.find_spec`, `Nat.even_iff`,
  `mul_le_mul_of_nonneg_right/left`).
- **Not read.** `record/claim-index.md.txt`; any `Proof.lean`, `Correspondence.lean`,
  `Section8/ConstantsBridge.lean`, `_proof.md`, bridge or porting notes; the live wiki/README files;
  the other sections of `lean_authoring` and `approach_vetting`; skill bodies; git history beyond the
  identity of the pin and its parent.
- **Paper.** The version-2 PDF (identified on the
  [[library/mazur_2026_positive_density_log_time/_index|source card]]) was not supplied by the
  operator and was not fetched. Paper clauses were therefore not directly inspected; the transcript
  `mathematical-specification.md.txt` is the only paper-side input, and the licensed source
  expressions are the primary expressions compared.
- **Subject drift.** None. The worktree HEAD equals the pin throughout; the extraction was read from
  private scratch, never from a live checkout; no merge, overlay, or refresh occurred.
- **Boundary or exposure events.** None. No excluded material reached this context.
  These are the reviewer's historical assertions; see the controlling
  [graded assessment](fidelity_v2_graded.md).
- **Keeper environment.** Private definition-only workspace: the seven native files
  (`Collatz/Core.lean`, `Core/{Maps,Orbits,ParityVec,CycleEquation}.lean`, L715 `Constants.lean`,
  `Statement.lean`) and three pins (`lean-toolchain` = `leanprover/lean4:v4.32.0-rc1`,
  `lakefile.toml`, `lake-manifest.json` with mathlib `79aee35d9696d759b73eed71d7dde666750bc35e`) were
  each reported byte-identical to the frozen snapshots. The reviewer reported that, with a warm
  mathlib cache, `lake build Collatz` (definitions only) compiled the seven modules with no
  dependency rebuild. Building those definitions proves nothing about the claim; it only fixes
  the environment. This is a historical check description, not a new execution record.

## (a) Independent restatement

Let `C : ℕ → ℕ` be the ordinary map, `C(n) = n/2` if `n` is even and `3n+1` if `n` is odd
(`Collatz.collatzC`, parity tested by `n % 2 = 0`). Write `C^k` for the `k`-fold iterate
(`Nat.iterate`, `C^0 = id`), so every application, including each halving, is one step.

For a real clock `K` and a natural `n`, say `n` *qualifies for `K`* when

    n ≥ 1  and  ∃ k ∈ ℕ,  k ≤ K · ln n  and  C^k(n) = 1,

with `ln` the natural logarithm (`Real.log`; `ln 1 = 0`, and `k = 0` is permitted, so `n = 1`
qualifies for every `K`). For a natural `X` let

    A(K, X) = #{ n ∈ ℕ : n < X and n qualifies for K } = #{ n : 1 ≤ n < X, n qualifies for K }.

Let `c ∈ ℚ` and `X0 ∈ ℕ` be the two closed terms defined by the Section 8 recipe transcribed in
`Spec` inside `Fidelity.lean` (`c = 3 / (256 · M · 2^m)`, `X0 = 32 · (2^B · M + 1)`, with `M`, `m`,
`B` and every auxiliary natural fixed by that recipe; no argument, hypothesis, seed, or witness is
supplied by a caller). The native statement `Collatz.L715.statement` is the conjunction of three
named propositions:

1. `coefficientPositive`: `0 < c` (in ℚ);
2. `cutoffPositive`: `0 < X0` (in ℕ);
3. `sharpCountingBound`: for every natural `X` with `X0 ≤ X`,
   `(c : ℝ) · (X : ℝ) ≤ (A(523/50, X) : ℝ)`, where `523/50` is the real number `10.46`.

Quantifier order: `c` and `X0` are closed constants; then `X` is universally quantified; the
existential over `k` lives inside the predicate, per `n`. The public corollary type
`positive_density_ten48` asserts the same inequality with clock `262/25 = 10.48` for the same
`c` and `X0`, for every `X ≥ X0`.

What the statement does not say: nothing about the existence or value of a density limit, nothing
about density one, nothing about every start converging, and nothing excluding a divergent orbit.

## (b) Checklist verdicts (canonical failure modes, applied to statement fidelity)

Scope note: this is a fidelity examination. Items that concern the analytic proof are marked
"proof-level, outside this scope: not examined" rather than passed.

- **"Almost all" upgraded to "all".** Not present. The statement is a uniform positive lower count
  bound; the consequence extract explicitly disclaims density one and universal convergence.
- **Induction presupposing termination.** Statement level: not present. The time clause is a bounded
  existential witness `∃ k, k ≤ K ln n ∧ C^k n = 1`, not a stopping-time function; the Core
  `totalStoppingTime` (junk `sInf ∅ = 0`) is *not* used, so a non-convergent orbit cannot qualify
  vacuously. Proof level: outside this scope, not examined.
- **Probabilistic or averaging heuristics presented as proof.** Proof level, outside this scope.
  Statement level: inapplicable (the statement is a counting inequality on actual orbits).
- **Circular use of a Collatz-equivalent statement.** Not present: the statement carries no
  hypothesis; manifest `depends: []`; axioms are exactly `propext`, `Classical.choice`, `Quot.sound`.
- **Exceptional sets dropped from density arguments.** Statement level: not present; the bound is an
  explicit lower count with an explicit threshold. The consequence "lower natural density at least c"
  is the correct reading (liminf of `A/X` over `X → ∞` is at least `c`). Proof level: outside scope.
- **2-adic conjugacy misuse.** Inapplicable: the statement is about the integer map `collatzC`.
- **Finite verification cited as more than base-case coverage.** Not present in the statement or
  extracts. The keeper's small-value probes (starts 1, 2, 27) are labeled non-proofs.
- **Relaxed or averaged system standing in for the actual orbit.** Not present: `collatzC^[k] n = 1`
  is the actual orbit.

Named patterns:

- **Model-class transport instead of entailment.** Inapplicable.
- **Uniformity asserted from finitely many instances.** Not present: `c` and `X0` are closed,
  parameter-free terms (`densityConstant`, `cutoff` take no arguments and no hypotheses), and the
  bound is stated for every `X ≥ X0`. Verified by hand against the source excerpts and, at
  elaboration level, by the syntactic identity of the unfolded native constants with the
  transcription (see "Keeper checks"; kernel certification of that identity was not achieved).
- **Extremal claims audited in the claim's own units.** Applicable to one word: the card calls
  `523/50` the "sharp" bound. In the extracts "sharp" contrasts with the "weaker" clock `262/25`; no
  optimality or non-attainment sentence is made, so there is no extremal claim to audit. Recorded as a
  wording note (see Findings), not a mismatch.
- **Consequence sentences are claim surfaces.** Each sentence of `claim-consequences.txt` was
  attacked separately; see "Consequence sentences" below. None failed.
- **Carry hypotheses actually used.** Not present: the only hypothesis anywhere is `cutoff ≤ X`; no
  mixing, seed, convergence, boundedness, or realizability hypothesis is left to the caller. The
  changed card wording ("`M_bound` is a fixed auxiliary natural in that closed arithmetic recipe") is
  accurate: `M = seedRootBound densityFloor (seedGeneration densityFloor mixingCoefficient)` is closed.
- **A composition inherits its unproved premises.** Not present at the interface: `depends: []`, so
  no corpus claim is consumed; the licensed source definitions are expression provenance, not premises.
  Proof-internal composition is outside this scope.
- **Reproducibility notes are claims.** No "N/N checks pass" or rerun line occurs in the extracts
  supplied to this blind. The corpus build/audit of the pinned tree is the grader's non-author
  clean-checkout task per `lean/README.md`; it was not run here (excluded material).
- **Verifier quotations are claims.** No verifier quotation occurs in the extracts supplied.
- **Verdict words spelled in full.** Complied with in this report.
- **Certified-bracket functions fail loudly.** Inapplicable (no numerical enclosure code).
- **A harness leg with no failing input is decoration.** Each keeper check names an input or
  mutation on which it fails; see "Keeper checks".
- **A gate that reads caches instead of re-running.** Inapplicable to this report's checks: the
  keeper module is compiled from source by `lake build <module>`; no cached summary is read.

Neighboring disciplines: overlapping orbits before statistical inference — inapplicable (no
statistical inference at statement level). Coverage of computational checks — stated per check
below; none is presented as proving the theorem.

### Consequence sentences (each attacked separately)

1. "The count is over positive starts strictly below `X`, including both odd and even starts."
   Holds: `countBelow K X = Nat.count (fastConvergent K) X`, and `Nat.count p X` counts `n < X`
   (keeper `countBelow_eq` rewrites it to a `Finset.range X` filter); `fastConvergent` requires
   `0 < n`; no parity restriction appears.
2. "The bound holds for every `X >= X0`, with `c` and `X0` fixed before `X` varies." Holds: closed
   constants, `∀ X, cutoff ≤ X → …`.
3. "The time witness counts one step for each ordinary application, including each division by two;
   it is not the shortcut-map or odd-Syracuse time." Holds: `collatzC^[k]`; `collatzT`/`syracuse`
   do not occur in the statement closure.
4. "Taking the least such witness gives the equivalent least-hitting-time bound." Holds, in the
   only sensible reading (least witness among orbits that do reach 1): keeper
   `exists_le_iff_find_le`.
5. "The start 1 qualifies at time 0." Holds for every clock, even negative ones: keeper
   `fastConvergent_one` (`ln 1 = 0`, `C^0(1) = 1`).
6. "The constants are the closed arithmetic definitions `densityConstant : ℚ` and `cutoff : ℕ`."
   Holds; both are argument-free irreducible definitions built only from naturals, `Nat.clog`,
   `Nat.nthRoot`, `Nat.iterate`, `max`, natural subtraction and division, and one rational division.
7. "The Section 8 recipe uses `c = 3/(256 M_bound 2^m)` and `X0 = 32(2^B M_bound + 1)`." Holds:
   hand comparison in (c) below, and the elaboration-level identity of `densityConstant` with
   `Spec.c` and of `cutoff` with `Spec.X0` recorded under "Keeper checks".
8. "`M_bound` is a fixed auxiliary natural … not a parameter chosen by the caller." Holds (closed).
9. "No mixing, seed, or convergence hypothesis is left to the caller." Holds.
10. "The finite recipes do not imply that their numerical values are practical to evaluate." Holds;
    `X0 ≥ 32 · 2^B` with `B ≥ 17 · J` and `J ≥ 2 · 10^10` already, and far larger through `β_J`.
11. "The qualifying set has lower natural density at least `c`." Holds as a consequence of part 3:
    for every `X ≥ X0`, `A(10.46, X)/X ≥ c`, hence `liminf ≥ c`.
12. "For `n >= 1` the natural logarithm is nonnegative, so the weaker clock `262/25 = 10.48` counts at
    least as many starts." Holds: keeper `ten48_of_sharp` derives the `262/25` inequality from
    `sharpCountingBound` alone, with the same `c` and `X0`.
13. "The declaration `positive_density_ten48` derives that corollary with the same `c` and `X0`."
    Its printed type (`public-types.txt`) is exactly that corollary; that its proof derives it from
    the sharp part is a proof-level statement outside this scope, but the derivation exists
    independently (item 12), so the interface is consistent.
14. "The claim's sharp bound is `523/50 = 10.46`." Holds: keeper `sharp_clock_value`,
    `sharpCountingBound_iff`.
15. "Neither bound asserts a density limit, density one, convergence of every start, or a
    positive-density conclusion for every target. In particular, this result alone does not exclude a
    hypothetical divergent orbit." Correct limits; nothing in the statement asserts any of these.

## (c) Weakest correspondence points, re-derived

1. **The iterated survival bound `P_star`.** The native `survivalNext base Kcut T q` flattens five
   source definitions. Composing the excerpts by hand:
   `taoSection7Case3BaseKcutNextBound base Kcut T q`
   `= taoSection7Case3LaterSearchBound (taoSection7Case3ExitGapBoundWithBase base Kcut) T q`
   `= taoSection7Case3LaterSearchStart gap q + T`
   `= (taoSection7Case3HeightExitBound gap q + 1) + T`
   `= ((q + gap q) + 1) + T` with `gap q = 10 · base^Kcut · (q+1)^3`,
   i.e. `q + 10·base^Kcut·(q+1)^3 + 1 + T`, left-associated exactly as the native
   `survivalNext`. `lemma79CanonicalSurvivalMaxTime base Kcut T R = (next)^[R-1] T` matches native
   `survivalMaxTime`; `R - 1` is natural subtraction but `R = 2^E(…)+1 ≥ 1`, so no truncation
   occurs; iteration count `R − 1`, start `T`, at `base = 8`, `Kcut = 32768`, `T = renewalPriority E`,
   `R = renewalWhiteStops E`, `E = 2^170`. The transcript's `g`, `P_star` agree.
2. **The partially excerpted parameter record `explicitRenewal_fixed`.** Only its Nat fields were
   supplied (by design). The thresholds consume `fixed.P`, `fixed.Pmax`, `fixed.Aweight` and the
   structure index `A`; the excerpt fixes `Pmax := lemma79CanonicalSurvivalMaxTime 8 32768 T R`,
   `P := Pmax + 1`, `Aweight := 8192`, `A = 6409` (from the type
   `TaoSection7Case3FixedParameters explicitRenewalConstants 6409 (explicitRenewalEpsilon E)`), and
   `E = 2^170` via `numericalExponentGuard : 20 ≤ 2^170` in `explicitRenewalPrimitiveCoefficient`.
   `Amarkov := 8193`, `T`, `R` and `epsilon` are not consumed by any threshold formula. The native
   `renewalCase3 6409 8192 Pmax (Pmax+1) (2^34·(Pmax+1))` and the `max 1 …` (source
   `taoSection7Prop78LowerThreshold = 1`) reproduce `explicitRenewalCase3Threshold`;
   `renewalThreshold E L` reproduces `explicitRenewalMonotonicityThreshold fixed (2^34·(Pmax+1)) L`
   with `L = 2^80`. No needed VALUE definition was missing from the excerpts.
3. **Rounding, truncation and indexing.** `seedFloor`: `β_{j+1} = β_j + ⌊β_j/100⌋`;
   `backwardConductor`: `u + ⌊3u/5⌋ + Q(u + ⌊u/100⌋, k, j)` (source `Horizon b = b + Width b`,
   `Width b = 3b/5`); `exactSeedConductor` uses `⌊β_N/4⌋`; `unitSeedConductor` uses the integer
   sixth root `Nat.nthRoot 6` then `+1`; `roomStart m = 200·(clog₂ m ∸ 78)` with truncated
   subtraction (transcript `(…)_+`); `ternaryGrowthExponent u = 2u ∸ ⌊19u/12⌋` (truncation never
   active since `19u/12 < 2u`); accumulated exponent adds `17 + ⌊j/100⌋ + t(β_j)`; height exponent
   is `E(J) + ⌊2β_J/3⌋` (the Lean `2 * seedFloor b N / 3` parses as `(2·β)/3`). `Nat.clog 2 u` is
   `⌈log₂ u⌉` for `u > 1` and `0` for `u ≤ 1`, matching `ell` on every argument that occurs
   (all far above 1). The final `c` is a genuine rational division `3 / (256 · M · 2^m)` with `M` and
   `2^m` cast from ℕ, as in the source `explicitUnitSeedDensityConstantAt`.
4. **Real versus natural clock.** `countBelow : ℝ → ℕ → ℕ`, so `523 / 50` in `sharpCountingBound`
   elaborates in ℝ as `10.46`; keeper `sharpCountingBound_iff` is an `Iff.rfl` against the literal
   `10.46 : ℝ` and `nat_division_would_differ` records that natural division would have given `10`.
5. **Count semantics and the zero start.** `Nat.count p X = (List.range X).countP p`, i.e. the
   number of `n < X` with `p n`; `0` is in the range but excluded by `0 < n` (and would fail anyway,
   since `collatzC 0 = 0`). The prose's `1 ≤ n < X` is exactly this set (keeper `countBelow_eq`,
   `fastConvergent_iff` with `0 < n ↔ 1 ≤ n` definitional on ℕ).

## (e) Dependencies

- Manifest row (frozen `native/manifest-L715.json`): `depends: []`; axioms
  `propext`, `Classical.choice`, `Quot.sound`; declarations `statement`, `claim`; pretty statement
  `coefficientPositive ∧ cutoffPositive ∧ sharpCountingBound` with `sha256Unfolded` present.
- Statement closure (read from the frozen sources): bare-namespace `Collatz.collatzC`
  (`Core/Maps.lean`), `Collatz.L715.densityConstant` and `cutoff` (`Constants.lean`), mathlib
  `Real.log`, `Nat.count`, `Nat.iterate`, `Nat.clog`, `Nat.nthRoot`, `max`, and the ℕ→ℝ, ℚ→ℝ casts.
  No corpus claim row is consumed, so per commission item 7 no live standing read was performed and
  no `(e)` citation exists to check. The licensed source definitions are provenance for the
  expressions, not premises of the statement.
- Tooling note (from the frozen `lean_authoring` section): `collatzC` lives in the bare `Collatz`
  namespace, which no manifest digest tracks. Here the frozen `Core/Maps.lean` bytes pin it; this is
  a change-detection limitation of the corpus tooling, not a defect of this subject.

## (d) Strongest attacks attempted

1. **Wrong-constant attack (hand transcription versus native recipe).** The whole recipe was
   transcribed by hand from the specification transcript into `FidelitySpec.lean`, in the
   reviewer's own names, then compared with the native `Constants.lean` by pure syntactic
   rewriting (`Fidelity.densityConstant_eq`, `Fidelity.cutoff_eq`). Because the goal closes only
   when both sides are literally the same term after unfolding, every rounding (`/100`, `/5`,
   `/4`, `/12`, `/3`), every truncated subtraction (`∸ 78`, `2u ∸ ⌊19u/12⌋`), the iteration count
   `R − 1`, the `max` nesting and its `1`/`2` floor branches, every literal (`6409`, `8192`, `8193`
   absent, `2^170`, `2^80`, `2^34`, `2^38`, `2^467`, `2^481`, `20^6409`, `20000`, `64`, `96`,
   `21`, `88`, `256`, `32`, `17`, `20·10^9`, `78`, `200`) and the argument order of every
   application were compared. The attack failed: after unfolding, the elaborator finds the native
   constants and the transcription to be literally the same terms (both `simp only` goals close;
   see "Keeper checks" for the exact evidence and for the kernel-level limitation). Two harmless
   presentational differences were needed and are recorded (`0 + 21` versus `21`, rewritten by
   `Nat.zero_add`; `8^(4·8192)` versus `8^32768`, checked by `four_mul_Aw`).
   *Failure witnesses.* By construction the identity check leaves an unsolved goal for any single
   token change (e.g. `17` to `16` in the accumulated exponent, `3u/5` to `3u/4`, dropping the
   `max 1`, `21F` to `20F`); the prepared mutation harness could not be executed to completion in
   this review (see "Keeper checks"), so no executed mutation result is claimed.
2. **Vacuity attack on the count predicate.** If `fastConvergent 10.46` were true for every
   `n ≥ 1`, or false for every `n`, or if the clock were natural-number division (`10`), the
   statement would be a different proposition. Witnesses: `fastConvergent_one` (1 qualifies at
   time 0), `fastConvergent_two` (2 qualifies at time 1), `not_fastConvergent_27` (27 needs 111
   ordinary steps but `10.46 · ln 27 < 63`), `not_fastConvergent_zero`, `sharpCountingBound_iff`
   (the clock is the real `10.46`), `nat_division_would_differ`. The predicate is neither trivial
   nor degenerate, and the clock is the intended real.
3. **Junk-value attack.** The Core offers `totalStoppingTime` with junk value `0` on non-convergent
   orbits; a statement phrased with it would let divergent starts qualify. The native statement
   uses an explicit bounded witness, so this failure mode is absent; the consequence sentence about
   the least hitting time is equivalent only in the presence of a witness, which is exactly how the
   keeper lemma `exists_le_iff_find_le` states it.
4. **Hidden-parameter attack.** Every constant was traced to a closed term: `densityConstant =
   densityConstantAt densityFloor mixingCoefficient` and `cutoff = cutoffAt densityFloor
   mixingCoefficient`, both argument-free, both irreducible definitions whose bodies contain only
   literals and the fixed auxiliaries. The earlier card wording "explicit bound on the chosen
   convergent seed" would have suggested a proof-side choice; the frozen wording ("fixed auxiliary
   natural in that closed arithmetic recipe") is the accurate description of the statement surface.
5. **Interface attack on the corollary.** If `positive_density_ten48` had a different `c` or `X0`,
   or a clock below `523/50`, the "weaker clock" sentence would be false. Its printed type uses the
   same `densityConstant` and `cutoff`, and `ten48_of_sharp` derives it from the sharp part alone,
   so the corollary interface is consistent with the claim.
6. **Trivial-satisfaction probe (heuristic, not needed for fidelity).** For `X ≥ 2` the start 1
   always qualifies, so the bound is automatic while `c·X ≤ 1`. A crude symbolic estimate gives
   `1/c ≈ 2^m` with `m ≈ 2^(3^q/3)` and `X0 ≈ 2^B` with `B ≈ 2^(0.95·3^q)`, so `c·X0` is itself
   astronomically large and the statement is not satisfied by the single start 1 at `X0`. This
   estimate is heuristic and plays no role in the verdict.

## Findings

No formal/prose mismatch, missing quantifier, hidden assumption, wrong constant recipe, or
vacuous interpretation was found in the frozen subject. Non-blocking observations:

- **F1 (wording).** "Sharp" in "the claim's sharp bound is `523/50 = 10.46`" (consequence extract
  and `Statement.lean` docstring) means "the sharper of the two stated clocks"; no optimality is
  asserted or proved. A reader could misread it as an extremal claim. Suggested wording: "the
  sharper clock".
- **F2 (transcript-internal remark).** `mathematical-specification.md.txt` says "The fixed
  generation caps are 16 + floor(j/100)", while every recurrence in the transcript, the licensed
  source (`explicitTernaryAccumulatedExponent`) and the native `ternaryAccumulatedExponent` adds
  `17 + ⌊j/100⌋`. The formal recipe is internally consistent (source = native = transcript's
  displayed recurrence); the "caps" sentence is a paper-side gloss that this blind could not check
  against the PDF. It does not affect the native/source correspondence.
- **F3 (parts 1 and 2 are structural).** `0 < c` and `0 < X0` follow from the shape of the recipe
  alone (`3 / (positive)`, `32 · (_ + 1)`); they mirror the source's `densityConstant_pos` and
  `cutoff_pos` and carry no analytic content. They are correctly stated and named; noting this
  only clarifies that the mathematical weight of the claim is entirely in part 3.
- **F4 (tooling).** The bare-namespace `collatzC` is outside every manifest digest (frozen
  `lean_authoring` note); the subject is pinned here by the frozen `Core/Maps.lean` bytes.
- **F5 (elaboration hazard for future keepers, not a subject defect).** In a module importing the
  claim's `Statement`, `x ^ n : ℕ` elaborates through `Monoid.toNPow`, whereas `Constants.lean`
  elaborates it through `instPowNat`. Any definitional comparison (`rfl`, `decide`, `positivity`)
  across that boundary drives Lean into evaluating the astronomical powers (observed:
  "maximum recursion depth" and "(kernel) deterministic timeout"). The keeper therefore places its
  transcription in a module with `Constants.lean`'s exact imports and compares by syntactic
  rewriting only.

## Limitations and out-of-scope items (stated, not implied proved)

- The analytic proof of part 3 (`sharpCountingBound`) was **not** examined and is **not**
  independently proved here; the `claim` theorem's existence and type were taken from the frozen
  `public-types.txt` and manifest row. The non-author clean-checkout kernel build and axiom audit
  of the pinned tree are the grader's task under `lean/README.md`; they were not run in this blind.
- The paper PDF was not available; paper clauses were compared only through the transcript and,
  primarily, the licensed source expressions.
- Keeper equalities establish that the native constants are the transcribed recipe; they do not
  evaluate the constants and say nothing about their magnitude beyond the structural remarks above.
- Small-value probes (1, 2, 27) show the predicate and clock behave as intended on those inputs;
  they prove nothing about the universal statement.
- The consequence "lower natural density at least `c`" was checked as an immediate corollary in
  prose, not formalized.
- **Keeper coverage is partial at the kernel level.** The statement-side checks are kernel-checked
  with the constant correspondence as explicit hypotheses. The correspondence itself
  (`densityConstant = Spec.c`, `cutoff = Spec.X0`) was established by hand and confirmed at
  elaboration level (syntactic identity after unfolding), but every attempt to have the kernel
  re-check such a proof on this toolchain ended in "deep recursion detected" or a deterministic
  timeout, because the kernel's definitional-equality check attempts to normalize the astronomical
  powers. No executed mutation results are available. A grader should weigh the constant
  correspondence as a hand-and-elaborator check, not as a kernel certificate.

## Verdict

**Whole-statement fidelity: refutation-failed.** Coverage of the examination: whole statement — all three named parts
of `Collatz.L715.statement`, the consumed native arithmetic definitions in `Constants.lean`, the
consumed Core definition `collatzC`, the prose statement, every consequence sentence, and the
`262/25` public corollary type. The frozen prose, the licensed source expressions and recipe, the
specification transcript's recurrences, and the formal statement agree clause by clause; the
constants are closed arithmetic values; no formal/prose mismatch was found. Kernel-certified
keeper coverage is limited to the statement shape (see Limitations); the constant recipe
correspondence rests on the hand comparison in (c) and on elaboration-level syntactic identity.

This verdict concerns fidelity of the statement surfaces. It is **not** a verification of the
underlying theorem: proof-level failure modes were not examined, and nothing here should be read
as an independent proof of part 3. Any tier assertion belongs to the grader and to the
clean-checkout kernel audit; none is made here.

## Keeper checks

### Submitted files (historical coverage claims)

- `FidelitySpec.lean` — the reviewer's transcription of the Section 8 recipe (namespace
  `Collatz.L715.Fidelity.Spec`). Imports exactly the four modules `Constants.lean` imports, so
  identical arithmetic syntax elaborates to identical terms. Definitions only. **Compiles.**
- `Fidelity.lean` — statement-side checks (namespace `Collatz.L715.Fidelity`). Imports the claim's
  `Statement` and `FidelitySpec` only. **Compiles and is kernel-checked** (the reviewer's claim,
  citing the private historical build log `logs/fidelity-build-5.log`; see the controlling
  [graded assessment](fidelity_v2_graded.md)). Contents: `four_mul_Aw`; `Spec.qualifies`, `Spec.A`,
  `Spec.theorem11`, `Spec.corollary12`, `Spec.step`; `fastConvergent_iff`; `countBelow_eq`;
  `statement_iff_native_shape` (the native statement equals the transcribed shape with the native
  constants); `statement_iff_spec (hc : densityConstant = Spec.c) (hX : cutoff = Spec.X0)`;
  `sharp_clock_value`, `weak_clock_value`, `nat_division_would_differ`, `sharpCountingBound_iff`;
  `collatzC_eq_step`; `ten48_of_sharp`, `corollary12_of_statement`; `exists_le_iff_find_le`;
  `not_fastConvergent_zero`, `fastConvergent_one`, `fastConvergent_two`,
  `orbit27_not_one_before_63`, `not_fastConvergent_27`.
- `FidelityBridge.lean` — the layered constant equalities (`b_eq`, `renewalPriority_eq`, …,
  `densityConstant_eq`, `cutoff_eq`), imports only `Constants` and `FidelitySpec`. **Does not
  kernel-check on this toolchain**: the elaborator closes the goals by syntactic rewriting, but the
  kernel's re-check reports "(kernel) deep recursion detected" / "deterministic timeout" even for
  the first layer (`renewalPriority (2^170) = Spec.T_star`), because its definitional-equality
  procedure normalizes the astronomical powers. It is delivered as the exact statement of what was
  checked at elaboration level and as a starting point for a toolchain where the kernel guards
  such reductions.
- No file contains `axiom`, `sorry`, `native_decide`, `unsafe`, `implemented_by`, `extern`, or
  metaprogramming.

### Historical check references for the elaboration-level identity of the constants

The following account preserves the reviewer's interpretation of private historical logs;
those logs are not public evidence or a substitute for rerunning retained source. The earlier
source is retained as
[Fidelity-envlean-2.lean](../assets/fidelity_v2/independent/failed/Fidelity-envlean-2.lean).
The [graded assessment](fidelity_v2_graded.md) controls which conclusions this account supports.

`logs/fidelity-envlean-2.log` is the output of `lake env lean` on the earlier single-module
version of `Fidelity.lean` in which `densityConstant = Spec.c` and `cutoff = Spec.X0` were proved
by unfolding every non-recursive definition on both sides (`unfold …`, 28 native and 30 `Spec`
names) followed by `simp only [b_eq, seedFloor_eq, backwardConductor_eq,
ternaryAccumulatedExponent_eq, Nat.zero_add]` with `set_option simprocs false`. That log contains
**no** "unsolved goals" message for either theorem — the two sides became literally the same term
and `simp` closed them — and only the two kernel errors "(kernel) deep recursion detected" at the
two theorem heads. `logs/fidelity-build-3.log` is the run immediately before the last ordering fix
of the `unfold` list; it prints the residual goal, in which the only differences left were the two
not-yet-unfolded inner occurrences `renewalCase1 6409 (2 ^ 170)` and `renewalPriority (2 ^ 170)`,
everything else already identical (this printout is a useful human-readable witness of the
correspondence). `logs/bisect-B1.log` documents the kernel failure on the first bridge layer.

### Historical rerun instructions

These are the reviewer's original instructions and expected results, retained as claims that
were themselves assessed. They are not the accepted reproduction procedure. Use the retained
[source reproduction instructions](../assets/fidelity_v2/independent/README.md) and the
[graded assessment](fidelity_v2_graded.md) for the controlling procedure and limitations.

From an ordinary clone at the pinned source revision (seven native files and three pins
byte-identical to the frozen snapshots), copy `FidelitySpec.lean` and `Fidelity.lean` into
`lean/Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/` and run:

```sh
cd lean
lake exe cache get
lake build Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Fidelity
```

Expected: both modules build with no errors and no `sorry` warning. Adding `FidelityBridge.lean`
and building `…FidelityBridge` reproduces the kernel failure described above (it is not part of
the accepted set). Do not run an unqualified `lake build` in the definition-only workspace.
Toolchain `leanprover/lean4:v4.32.0-rc1`, mathlib `79aee35d9696d759b73eed71d7dde666750bc35e`.

### What each kernel-checked check pins, and what makes it fail

| Check | Pins | Fails on |
| --- | --- | --- |
| `fastConvergent_iff` | predicate = "`1 ≤ n` and bounded witness under `Real.log` and `collatzC^[k]`" | a strict clock `<`, `logb 2`, `n ≥ 2`, `≤ 1`, shortcut map |
| `countBelow_eq` | count = `Finset.range X` filter (strict `n < X`) | `n ≤ X`, or a count over `Finset.Icc 1 X` |
| `statement_iff_native_shape` | whole native statement = three parts, quantifier order, casts, clock `523/50`, with the native constants | any change to a part, to `cutoff ≤ X`, to the clock, to the cast types |
| `statement_iff_spec hc hX` | given the constant correspondence, native statement = transcribed Theorem 1.1 | as above, or a different transcription of the theorem |
| `sharp_clock_value`, `weak_clock_value`, `nat_division_would_differ`, `sharpCountingBound_iff` | the clocks are the reals `10.46`, `10.48` | natural division (`10`), `523/25`, etc. |
| `collatzC_eq_step` | corpus map = source `step` | `(3n+1)/2`, a swapped parity branch |
| `ten48_of_sharp`, `corollary12_of_statement` | the `262/25` corollary follows from part 3 with the same `c`, `X0` | a corollary clock below `523/50`, or different constants |
| `exists_le_iff_find_le` | bounded-witness ↔ least-witness bounded | a stopping-time phrasing with junk value |
| `not_fastConvergent_zero`, `fastConvergent_one`, `fastConvergent_two`, `orbit27_not_one_before_63`, `not_fastConvergent_27` | non-vacuity in both directions on concrete starts | a predicate that is trivially true or trivially false, or a clock that admits 27 |
| `four_mul_Aw` | `4 · 8192 = 32768` | a different `Aweight` or `Kcut` |

### Proposed mutation harness (historical description, not executed to completion)

The reviewer described `mutants/gen.sh` and `mutants/list.txt` as generating seven single-token
mutants of the transcription (`17→16` in the accumulated exponent, `3u/5→3u/4`, dropping `max 1`,
`21F→20F`, dropping the `+1` after the sixth root, `R−1→R` iterations, `78→79`) and re-running
`FidelityBridge.lean` against each. Because the bridge does not kernel-check, executed rejection results are **not** claimed
here; at elaboration level each mutant would leave an unsolved goal by construction of the
syntactic identity check. Those private harness files are not part of the retained source set;
this paragraph preserves the proposed mutations and the absence of executed rejection results.

### Historical axiom-check claim (`logs/axioms.log`)

The following is the reviewer's account of a private log, not an independently accepted axiom
report. See the [graded assessment](fidelity_v2_graded.md).

`statement_iff_native_shape`, `statement_iff_spec`, `countBelow_eq`, `ten48_of_sharp`,
`not_fastConvergent_27`, `collatzC_eq_step` each depend only on `propext`, `Classical.choice`,
`Quot.sound`. The printed type of `statement_iff_spec` is
`densityConstant = Spec.c → cutoff = Spec.X0 → (Collatz.L715.statement ↔ Spec.theorem11)`.

## The three submitted Lean sources

The originally submitted source files are retained under
[the independent-source assets](../assets/fidelity_v2/independent/README.md) as
`independent/Fidelity.lean`, `independent/FidelityBridge.lean` and `independent/FidelitySpec.lean`;
two comment spellings in the first and third are written in American English under convention 9,
and no declaration is changed.
The original report's raw-log, input-administration, and absent mutation-harness hash rows are
omitted; they are not prerequisites for the retained reproduction procedure.
