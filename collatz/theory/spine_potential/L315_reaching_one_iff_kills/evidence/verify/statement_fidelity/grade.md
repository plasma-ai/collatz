---
name: theory/spine_potential/L315_reaching_one_iff_kills/evidence/verify/statement_fidelity/grade
title: "Grade: whole-statement fidelity audit of `Collatz.L315.claim` (claim L315)"
desc: "Grade of the L315 whole-statement fidelity audit by a separately spawned fresh-context session (Claude Fable 5.1): contract and independence checks and the grader's own re-mapping and elaboration check; grade PASS, tier 2 asserted for L315 as of 2026-09-17T18:18:48Z on the clean-gate and filing conditions it lists."
tags: []
sources: []
created: 2026-09-17T20:45:00Z
updated: 2026-09-17T20:45:00Z
---

# Grade: whole-statement fidelity audit of `Collatz.L315.claim` (claim L315)

***

Grader: separately spawned fresh-context session, Claude Fable 5.1.

- Report graded:
  `collatz/theory/spine_potential/L315_reaching_one_iff_kills/evidence/verify/statement_fidelity/report.md`
  (reviewer: fresh-context session, Claude Fable 5.1; verdict
  refutation-failed).
- Subject: the paths named in the report as of 2026-09-17T18:18:48Z, read at a
  clean read-only worktree of the repository as it stood at that time. Lean
  identity confirmed: the `lean/` subtree and the folder
  `lean/Collatz/SpinePotential/L315_ReachingOneIffKills` as they stood at that
  time; toolchain `leanprover/lean4:v4.32.0-rc1`; Mathlib pin
  `79aee35d9696d759b73eed71d7dde666750bc35e`. The Lean identities the report
  cites were recomputed and agree.

## Grade

**PASS.** The report meets the whole-statement contract, its independence
record holds, and its verdict of **refutation-failed** is warranted by my own
re-mapping and elaboration checks below. The claim survives as a faithful
kernel rendering of the L315 card statement.

## Contract check

Every required part is present and identifiable:

- Subject block: reviewer role and independence facts; frozen commit (short
  and full) and repository-relative paths with reading depth and an explicit
  not-read list; Lean subject identity (subtree object, folder object,
  toolchain, Mathlib pin, manifest declaration names); exact claim scope (the
  L315 `statement:` field with `[map: C/T]` plus the L526, L527, L528
  `statement:` fields, each `[map: T]`); the independent reasoning location
  and the scratch code with rerun instructions.
- Independence section: separation from authorship, allowed material actually
  read, two disclosed expansions, subject-unchanged facts, no excluded
  communication or search exposure.
- Attacks: four attacks (forward/backward clause mapping, strengthening or
  weakening, axiom set and declaration type, shared-definition shadowing).
- Numbered findings: four, each with severity and load-bearing status.
- (a) Restatement in the reviewer's words with quantifiers, scope and
  convention preserved. (b) Item-by-item verdicts on all seven canonical
  failure modes, all twelve named patterns, the Collatz-specific 2-adic
  conjugacy item, and the two neighboring disciplines. (c) Three weakest steps
  re-derived. (d) Strongest attack and why it failed. (e) Dependency standing
  with the reading used.
- Verdict, written in full. Limitations. Independence facts.

Consumed ledger rows: the card's `depends_on` is `[L526, L527, L528, L529,
L25]`, `lean/Manifest.json` records `depends` `[L25, L526, L527, L528, L529]`,
and the frozen `Proof.lean` imports only the L315 Statement, the L527 Proof,
the L25 Proof and Mathlib. The report's (e) table covers exactly this set; no
consumed row was omitted.

Assignment defect resolved: the assignment named a `Fidelity.lean` that does
not exist in the L315 folder (the folder holds `Statement.lean` and
`Proof.lean` only). Immaterial: the audited object is `def statement` in
`Statement.lean` together with `theorem claim : L315.statement` in
`Proof.lean`, which is the whole fidelity surface for this claim.

## Independence check

- The report discloses its full read set with depth and an explicit not-read
  list; the read set is the card statement fields, the ledger and standing
  rows, the Statement modules of L315 and its four components, Core, the
  manifest entries, and the two policy pages. Proof bodies, card bodies,
  research, roadmap, reviews and `evidence/verify/` were not read.
- Two disclosed expansions, weighed here: (1) the L529 `statement:` field,
  whose text also appears in the L529 ledger row already in the set, so it
  added nothing; (2) one-line grep fragments of card bodies (a Standing
  paragraph opener naming tier 2, which the front matter and ledger already
  state; and a half-sentence from the L527 body about the "divergent"
  qualifier). Neither fragment carries a verdict, a review, or content the
  report relies on: the report's mapping table, vacuity argument, pigeonhole
  remark on "divergent" versus "unbounded", and attainment derivation are all
  derivable from the Statement modules and the card statement fields, and the
  L527 fragment's point (H1 forcing divergence) is not used anywhere in the
  report. Not a contamination.
- No delegation, no messages, nothing received: stated in the report and
  consistent with its content. Nothing in the report could only have come from
  excluded material.
- The frozen subject stayed unchanged: the commit resolves, the worktree was
  clean before and after the audit and is clean now.

## Mathematical spot-check

I re-mapped the hypotheses and conclusion of `Collatz.L315.claim` against the
card from the frozen source myself, not from the report's table.

- `theorem claim : L315.statement` inside `namespace Collatz.L315` resolves to
  `Collatz.L315.statement` (no `Collatz.L315.L315` namespace exists; the
  namespace is opened only in this folder's two files). `def statement : Prop
  := CollatzConjectureC ↔ (L526.statement ∧ L527.statement ∧ L528.statement)`.
- Left side. `CollatzConjectureC := ∀ n : ℕ, 1 ≤ n → ReachesOne collatzC n`,
  `ReachesOne f n := ∃ k, f^[k] n = 1`, `collatzC n := if n % 2 = 0 then n / 2
  else 3 * n + 1`. Card: "Every positive C-orbit reaches 1". Match, including
  the C formula against the L25 convention row. `k = 0` is allowed; the card's
  "orbit reaches 1" follows Core's documented "orbit contains 1" convention,
  and the two readings coincide under C anyway (1 -> 4 -> 2 -> 1).
- (G0) `L526.statement := ∀ n, 1 ≤ n → (∃ p, 1 ≤ p ∧ collatzT^[p] n = n) →
  n = 1 ∨ n = 2`, `collatzT n := if n % 2 = 0 then n / 2 else (3 * n + 1) / 2`.
  Card L526: "for every n >= 1, if T^p(n) = n for some p >= 1, then n = 1 or
  n = 2". Match; T formula matches the L25 convention row.
- (G1) `L527.statement := ∀ n, 1 ≤ n → L529.DivergentOrbit n →
  ¬ PdDepthsTendToInfinity n`, with `PdDepthsTendToInfinity n := ∀ V, ∃ K,
  ∀ k, K ≤ k → IsPd (collatzT^[k] n) → V < padicValNat 2 (collatzT^[k] n + 1)`,
  `IsPd x := d3 x = pdVal x`, `d3 x := sSup (Set.range (d3Term x))`,
  `d3Term x k : ℤ := 3 * ↑(padicValNat 2 (collatzT^[k] x + 1)) - 2 * ↑k`,
  `pdVal x := 3 * ↑(padicValNat 2 (x + 1))`. Card L527: D3(x) =
  max_{k>=0}(3 v2(T^k(x)+1) - 2k) (attained), pd iff D3(x) = 3 v2(x+1), depth
  v2(x+1), and "for no divergent orbit does every depth bound V admit an index
  K past which every pd time k >= K has v2(T^k(n)+1) > V". Match: quantifier
  order ∀V ∃K ∀k>=K, strict inequality, subtraction in ℤ with casts at the
  leaves, `padicValNat 2 m = v2(m)` on the arguments `m >= 1` that occur.
  Attainment is kernel-proved in the Statement module (`d3_isGreatest`, axioms
  `propext`, `Classical.choice`, `Quot.sound`), so `IsPd` is well-defined
  without relying on any open claim.
- (G2') `L528.statement := ∀ n, 1 ≤ n → L529.DivergentOrbit n →
  ¬ BoundedDepthSubsequence n`, `BoundedDepthSubsequence n := ∃ V, ∀ K, ∃ k,
  K ≤ k ∧ L527.IsPd (collatzT^[k] n) ∧ padicValNat 2 (collatzT^[k] n + 1) ≤ V`.
  Card L528: "for no divergent orbit is there a depth bound V such that beyond
  every index K some pd time k >= K has v2(T^k(n)+1) <= V". Match.
- "Divergent": `DivergentOrbit n := Filter.Tendsto (fun k => collatzT^[k] n)
  atTop atTop`, i.e. T^k(n) -> infinity, the L529 statement wording. Match.
- `[map: C/T]`: the left side mentions only `collatzC`; the right side only
  `collatzT`. Grep over `lean/` finds exactly one definition of each name in
  the chain and no `notation`, `macro`, `syntax`, `export`, `open` or
  `set_option` line in Core or the five Statement modules. Nothing narrows or
  widens the statement.
- Elaboration, twice. (i) With the bare `lean` binary and an explicit
  `LEAN_PATH` against the worktree's prebuilt oleans (writing nothing under the
  worktree): `Collatz.L315.claim : Collatz.L315.statement`; axioms exactly
  `[propext, Classical.choice, Quot.sound]`; every `#print` body matched the
  frozen source; the `rfl` example unfolding `statement` to the displayed
  equivalence elaborated. (ii) Because the prebuilt oleans predate the last
  source change (report Finding 4; `lake build --no-build` reports
  `L527_G1TowerKill.Statement` out of date, and the Sep 17 changes to that
  file are header-comment only while `L527/Proof.lean` bodies changed), I
  extracted `lean/` as it stood on 2026-09-17T18:18:48Z with `git archive`
  into scratch, pointed it at the already-built packages, and built
  `Collatz.SpinePotential.L315_ReachingOneIffKills.Proof` and its chain from
  the frozen bytes (16 Collatz modules, build completed successfully). The
  same check against that fresh build produced byte-identical output. Finding
  4 is therefore closed for the L315 chain; the report's mitigation was sound.
- Dependency reading at grading: the live ledger (the main checkout at the
  same state, that of 2026-09-17T18:18:48Z) agrees with the frozen ledger: L25
  proved, tier 2, no `standing:` mark; L526, L527, L528, L529 open. The
  report's (e) reading is correct: L526, L527, L528 enter as the named
  components of an equivalence and L529 as definitional material, none as a
  premise; the only premise consumed by the proof's validity is L25 at tier 2,
  and the kernel proof carries no tier-0 load-bearing citation. The card and
  the Lean type expose that all four component targets remain open.

## Tier assertion and conditions

Under the tier law (`wiki/anatomy.md`, Tiers), the kernel proof
`Collatz.L315.claim` (allowed axiom set, no `sorry`, no `native_decide`) plus
this graded independent whole-statement fidelity audit warrant **tier 2** for
L315 as of 2026-09-17T18:18:48Z, on the following conditions:

1. The clean-checkout Lean gate (`lake exe cache get && lake build && lake exe
   audit --check` from a clean checkout of the tree as it stood on
   2026-09-17T18:18:48Z) is run by a non-author at filing and passes. My
   targeted frozen-source build covers only the L315 chain, not the whole
   corpus or the manifest audit; it does not replace the gate.
2. The card's verification record cites this report and this grade by role
   and model (reviewer: fresh-context session, Claude Fable 5.1; grader:
   separately spawned fresh-context session, Claude Fable 5.1), the frozen
   revision, and the paths read, with no seat, session or harness names; the
   report is filed under the claim's durable verification home with its scratch
   Lean check preserved as reproduced in Attack 3.
3. The card's Standing prose, Roadmap and Research were outside the audit's
   read set; the integrator reconciles the Standing text with this record in
   the same change and checks any verifier quotation there against this report
   and grade. The frozen card already carries `tier: 2`; the record should make
   clear which audit and grade that standing cites.

## Grader independence facts

Fresh context, given only the grading assignment; distinct from the author and
from the reviewer; no messages sent or received; no delegation. Read: the
report; `wiki/verification.md` (whole) and `wiki/anatomy.md` (Tiers and
Collatz-specific sections); the L315 card front matter and the front matter of
the L526, L527, L528 cards and the L529 `statement:` field; the L25 card front
matter status lines; the ledger and standing rows for L25, L315, L526-L529 at
the frozen revision and at the live main checkout; `lean/Collatz/Core.lean`,
`Core/Maps.lean`, `Core/Orbits.lean`; the Statement modules of L315, L526,
L527, L528, L529; `Proof.lean` of L315 (header, declaration-name listing, and
the `claim` declaration); `lean/Manifest.json` claim entries; `lean-toolchain`,
`lakefile.toml`, `lake-manifest.json`; Lake trace files under the worktree's
ignored `.lake/build`; git history of the audited Lean sources up to
2026-09-17T18:18:48Z. Nothing under the review worktree or the main checkout
was created, edited or deleted; all scratch work lives under the grading
scratchpad.
