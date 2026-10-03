---
name: theory/spine_potential/L315_reaching_one_iff_kills/evidence/verify/statement_fidelity/report
title: "Whole-statement fidelity audit: `Collatz.L315.claim` against claim L315"
desc: "Whole-statement fidelity audit of `Collatz.L315.claim` against the L315 statement field as of 2026-09-17T18:18:48Z, by a fresh-context session (Claude Fable 5.1): clause-by-clause mapping in both directions, strengthening and weakening attacks, the axiom set and declaration type, shared-definition narrowing; verdict refutation-failed."
tags: []
sources: []
created: 2026-09-17T20:45:00Z
updated: 2026-09-17T20:45:00Z
---

# Whole-statement fidelity audit: `Collatz.L315.claim` against claim L315

***

Verdict: **refutation-failed** (verdict word written in full; see the Verdict
section). The Lean statement renders the whole card statement faithfully.

## Subject

- Reviewer: fresh-context session, Claude Fable 5.1. Independence facts: fresh
  context; not the author of L315 or of any file read; read only the allowed set
  listed below (with the disclosed exceptions); no messages received or sent;
  no delegation.
- Frozen subject: the paths named below as of 2026-09-17T18:18:48Z, checked
  out read-only at a worktree of the repository as it stood at that time,
  whose `git status` was clean before and after the audit. Every path below
  was read at that checkout.
- Lean subject identity at that time: the `lean/` subtree and the folder
  `lean/Collatz/SpinePotential/L315_ReachingOneIffKills` as they stood on
  2026-09-17T18:18:48Z; toolchain `lean/lean-toolchain` =
  `leanprover/lean4:v4.32.0-rc1`; Mathlib pin in `lean/lake-manifest.json` =
  `79aee35d9696d759b73eed71d7dde666750bc35e`.
  Declaration names in `lean/Manifest.json`: `Collatz.L315.statement` (role
  statement), `Collatz.L315.claim` (role claim); components
  `Collatz.L526.statement`, `Collatz.L527.statement`,
  `Collatz.L528.statement`, `Collatz.L529.statement`.
- Exact claim scope: the `statement:` field of
  `collatz/theory/spine_potential/L315_reaching_one_iff_kills/_index.md`
  (front matter lines 12-19) with its convention marker `[map: C/T]`, and the
  `statement:` fields of the L526, L527 and L528 cards that the L315 statement
  names as its three kills (each `[map: T]`). Map convention as the corpus
  states it (L25 ledger row): C(n) = n/2 for even n, 3n+1 for odd n;
  T(n) = n/2 for even n, (3n+1)/2 for odd n.
- Independent reasoning: sections (a)-(e) and Attacks below. Code used: one
  scratch Lean file (contents reproduced under Attack 3) run with
  `lake env lean <file>` from `lean/` at the frozen checkout against the
  prebuilt `.lake/build`; it writes nothing. It is scratch, not a durable
  evidence leg; the audit is a reading of types and needs no computation.

### Paths read, with depth

- `wiki/verification.md` -- whole page.
- `wiki/anatomy.md` -- section headings; lines 280-323 (Tiers); lines 397-end
  (Collatz-specific); grep hits for "map" (lines 64, 92, 107, 113, 116, 134,
  matched lines only).
- `collatz/theory/spine_potential/L315_reaching_one_iff_kills/_index.md` --
  front matter (lines 1-27), lines 28-33 (title and separator), section heading
  list. Its folder holds only `_index.md` (no `_proof.md`).
- `collatz/theory/spine_potential/L526_no_nontrivial_t_cycles/_index.md`,
  `.../L527_g1_tower_kill/_index.md`,
  `.../L528_g2_prime_top_density_kill/_index.md` -- front matter only.
- `collatz/theory/spine_potential/L529_no_divergent_orbit/_index.md` -- the
  `statement:` field only (disclosed expansion, see Independence).
- `collatz/lemmas.md` -- header row and the rows for L25, L315, L526, L527,
  L528, L529 (the L25 row supplies the C/T formulas).
- `collatz/standing.md` -- header and the rows for L25, L315, L526-L529.
- `collatz/theory/spine_potential/_index.md` -- grep-matched lines 52-53 and
  284 only (they name the charter map C and shortcut map T without formulas).
- `lean/Collatz/SpinePotential/L315_ReachingOneIffKills/Statement.lean` -- whole.
- `lean/Collatz/SpinePotential/L315_ReachingOneIffKills/Proof.lean` -- lines
  1-40 (header, imports, namespace) and 206-228 (the `claim` declaration and its
  type), plus a declaration-name listing of the file. Proof bodies not audited.
  No `Fidelity.lean` exists in this folder.
- `lean/Collatz/SpinePotential/L526_NoNontrivialTCycles/Statement.lean`,
  `.../L527_G1TowerKill/Statement.lean`,
  `.../L528_G2PrimeTopDensityKill/Statement.lean`,
  `.../L529_NoDivergentOrbit/Statement.lean` -- whole (L529 is imported by
  L527's Statement and supplies `DivergentOrbit`).
- `lean/Collatz/Core.lean`, `lean/Collatz/Core/Maps.lean`,
  `lean/Collatz/Core/Orbits.lean` -- whole. `lean/Collatz/Core/ParityVec.lean`
  and `lean/Collatz/Core/CycleEquation.lean` -- declaration-name listing only
  (shadowing check).
- `lean/Manifest.json` -- `ppOptions`; the `claims` entries for L315, L526,
  L527, L528, L529; the `declarations` and `modules` name lists filtered to
  these claims and Core.
- `lean/lean-toolchain`; `lean/lake-manifest.json` (package names and revs).
- Targeted greps over `lean/` restricted to declaration and namespace names
  (`namespace Collatz.L315|L526|L527|L528|L529`, `def collatzT`, `def collatzC`,
  `def CollatzConjectureC`, `def ReachesOne`, `def DivergentOrbit`, `def IsPd`,
  `def BoundedDepthSubsequence`, `def PdDepthsTendToInfinity`, `def d3`,
  `def pdVal`, `def d3Term`, `def d3TermSet`) and to `notation|macro|syntax|
  export|set_option|open` lines in the Statement and Core modules.

### Not read

The L315 card body beyond the statement (Significance, Route to a proof,
Standing, Area frame, Roadmap, Research paragraphs); the L526-L528 card bodies;
`L527_G1TowerKill/Proof.lean`; anything under `L25_ReachingOneEquivalence/`;
any research page, roadmap, review, grade or `evidence/verify/` folder; the
bodies of `ParityVec.lean` and `CycleEquation.lean`; proof bodies in
`L315 .../Proof.lean`.

## Independence

- Fresh context, given only the assignment text. No communication with any
  agent or person during the audit; no delegation.
- Allowed material read as listed above. Two disclosed expansions: (1) the
  `statement:` field of the L529 card, read because the L527 and L528
  statements use "divergent" without defining it and their Lean forms consume
  `Collatz.L529.DivergentOrbit`; the same text also appears in the L529 ledger
  row and in the L529 Statement.lean header, so this added no information not
  already in the set. (2) Locating grep runs for the words "convention",
  "[map", "charter" and "divergen" returned one-line fragments of the L315,
  L526, L527 and L528 card bodies (paragraph openers such as
  "**Standing.** Proved, holding at tier 2: the declaration named in the" and,
  from the L527 body, "'divergent' qualifier is free -- H1 alone forces
  x_N -> infinity, so L527 is"). I did not read those paragraphs beyond the
  matched lines. The fragments contain no verdicts, reviews, or content
  affecting a fidelity judgement; I record them so the grader can weigh them.
- The frozen subject stayed unchanged: `git status --short` was empty before
  and after the audit; `lake env lean` on a scratch file outside the worktree
  writes nothing; no file under the worktree or the main checkout was
  created, edited or deleted.
- No excluded search exposure: greps over `lean/` were restricted to
  declaration-name patterns and returned only file:line:declaration-header
  hits.

## (a) Restatement

Card statement L315, in my words, with quantifiers and scope preserved:

For every integer n >= 1, the orbit of n under the charter map C
(C(n) = n/2 for even n, 3n+1 for odd n) contains 1 -- if and only if -- all
three of the following hold, each on the shortcut map T (T(n) = n/2 for even
n, (3n+1)/2 for odd n):

- (G0, the L526 statement) for every n >= 1, if T^p(n) = n for some p >= 1,
  then n = 1 or n = 2;
- (G1, the L527 statement) with D3(x) = max_{k>=0} (3 v2(T^k(x)+1) - 2k)
  (a maximum that is attained), x "pd" iff D3(x) = 3 v2(x+1), and depth of x
  meaning v2(x+1): there is no n >= 1 whose T-orbit tends to infinity and for
  which every V admits a K such that every k >= K with T^k(n) pd has
  v2(T^k(n)+1) > V;
- (G2', the L528 statement) with the same pd and depth notions: there is no
  n >= 1 whose T-orbit tends to infinity and for which some V has, for every
  K, some k >= K with T^k(n) pd and v2(T^k(n)+1) <= V.

Convention: `[map: C/T]` -- left side on C, right side on T. "Divergent"
means T^k(n) -> infinity as k -> infinity (L529 statement wording).

## Attacks run

### Attack 1 -- forward and backward mapping of every clause

Card -> Lean and Lean -> card, clause by clause (Lean text from the frozen
sources, confirmed by `#print` output that matched them):

| Card clause | Lean rendering | Match |
| --- | --- | --- |
| "Every positive C-orbit reaches 1" | `CollatzConjectureC := ∀ n : ℕ, 1 ≤ n → ReachesOne collatzC n`; `ReachesOne f n := ∃ k : ℕ, f^[k] n = 1`; `collatzC n := if n % 2 = 0 then n / 2 else 3 * n + 1` | yes; "positive" = `1 ≤ n` on ℕ = Z_{>=1}; C formula equals the L25 convention; "reaches 1" = some iterate equals 1 |
| "if and only if" | `↔` | yes |
| "all three kills hold" | `L526.statement ∧ L527.statement ∧ L528.statement` | yes; conjunction of exactly the three named statements |
| (G0) "every positive T-periodic point is 1 or 2 (the L526 statement)": for every n >= 1, if T^p(n) = n for some p >= 1 then n = 1 or n = 2 | `∀ n : ℕ, 1 ≤ n → (∃ p : ℕ, 1 ≤ p ∧ collatzT^[p] n = n) → n = 1 ∨ n = 2`; `collatzT n := if n % 2 = 0 then n / 2 else (3 * n + 1) / 2` | yes; p >= 1 rendered `1 ≤ p`; T formula equals the L25 convention (odd branch exact since 3n+1 is even) |
| (G1) D3(x) = max_{k>=0}(3 v2(T^k(x)+1) - 2k), attained | `d3Term x k : ℤ := 3 * ↑(padicValNat 2 (collatzT^[k] x + 1)) - 2 * ↑k`; `d3 x := sSup (Set.range (d3Term x))`; `d3_isGreatest : IsGreatest (d3TermSet x) (d3 x)` proved in the Statement module | yes; subtraction is in ℤ with the cast at the leaves (no truncation); `padicValNat 2 m = v2(m)` for m >= 1 and every argument here is >= 1; attainment is kernel-proved, not assumed |
| pd iff D3(x) = 3 v2(x+1) | `IsPd x := d3 x = pdVal x`, `pdVal x := 3 * ↑(padicValNat 2 (x + 1))` | yes |
| depth of x = v2(x+1); pd time k = index with T^k(n) pd | `padicValNat 2 (collatzT^[k] n + 1)`; `IsPd (collatzT^[k] n)` | yes |
| "no divergent positive T-orbit has ... -- for no divergent orbit does every V admit K past which every pd time k >= K has v2(T^k(n)+1) > V" | `∀ n, 1 ≤ n → DivergentOrbit n → ¬ PdDepthsTendToInfinity n`, `PdDepthsTendToInfinity n := ∀ V, ∃ K, ∀ k, K ≤ k → IsPd (T^[k] n) → V < v2(T^[k] n + 1)` | yes; quantifier order ∀V ∃K ∀k>=K, strict `>` rendered `V <` |
| "divergent" | `DivergentOrbit n := Filter.Tendsto (fun k => collatzT^[k] n) atTop atTop` | yes; on ℕ this is: for every bound B, eventually T^k(n) >= B, i.e. T^k(n) -> infinity, the L529 wording |
| (G2') "for no divergent orbit is there V such that beyond every K some pd time k >= K has v2(T^k(n)+1) <= V" | `∀ n, 1 ≤ n → DivergentOrbit n → ¬ BoundedDepthSubsequence n`, `BoundedDepthSubsequence n := ∃ V, ∀ K, ∃ k, K ≤ k ∧ IsPd (T^[k] n) ∧ v2(T^[k] n + 1) ≤ V` | yes; ∃V ∀K ∃k>=K, `≤` |
| `[map: C/T]` | left side uses `collatzC` only; right side uses `collatzT` only | yes |

Reverse direction: every symbol in the Lean statement (`CollatzConjectureC`,
`ReachesOne`, `collatzC`, `collatzT`, `L526.statement`, `L527.statement`,
`L528.statement`, `DivergentOrbit`, `IsPd`, `d3`, `pdVal`, `d3Term`,
`d3TermSet`, `PdDepthsTendToInfinity`, `BoundedDepthSubsequence`,
`padicValNat`, `Function.iterate`, `Filter.Tendsto`) traces to a card clause;
there is no Lean clause without a card counterpart. Outcome: no mismatch.

### Attack 2 -- strengthening or weakening

Checked, each with outcome:

- Extra Lean hypothesis absent from the card: none. The only hypotheses are
  `1 ≤ n` (the card's "positive") and, in L527/L528, `DivergentOrbit n` (the
  card's "divergent"). The card's "positive T-periodic point" carries the same
  `1 ≤ n`.
- Card clause omitted from Lean: none; the three kills, the iff, the
  positivity and the divergence hypothesis all appear.
- Map convention: `collatzC` and `collatzT` equal the C and T of the corpus
  convention (L25 ledger row); the left side is on C and the right side on T
  exactly as `[map: C/T]` requires. `CollatzConjectureC` is the C-map
  conjecture, not the T or Syracuse form (`CollatzConjectureT`,
  `CollatzConjectureSyr` exist in Core and are not used).
- Domain and range: all maps are `ℕ → ℕ`; values at 0 are junk (`C 0 = T 0 =
  0`) but every quantifier carries `1 ≤ n`, and T preserves positivity, so the
  orbit points `T^[k] n` at which `IsPd` and depths are evaluated lie in
  Z_{>=1}. `padicValNat 2 (m + 1)` is evaluated only at `m + 1 >= 1`, where it
  is v2. No statement ranges over 0.
- Off-by-one: `∃ k` in `ReachesOne` allows k = 0 (n = 1 reaches 1 at time 0);
  the card's "orbit reaches 1" (Core: "orbit contains 1", L25's convention) is
  the same reading, and the two readings coincide anyway because 1 -> 4 -> 2 ->
  1 under C. `1 ≤ p` matches "p >= 1"; `K ≤ k` matches "k >= K"; `V <`
  matches "> V"; `≤ V` matches "<= V". Divergence uses `atTop` (eventually
  >= every bound), matching "T^k(n) -> infinity".
- Core definitions versus card wording: `collatzC`, `collatzT`, `ReachesOne`,
  `CollatzConjectureC` read exactly as the card and the L25 convention state
  them. No Nat subtraction appears anywhere in the statement chain; the only
  subtraction (`d3Term`) is in ℤ with casts at the leaves, confirmed by
  `#print` (`3 * ↑(...) - 2 * ↑k`).
- Vacuity probe on the G1 horn: `PdDepthsTendToInfinity n` is vacuously true
  for an orbit with finitely many pd times. The card's own formal gloss ("every
  depth bound V admit an index K past which every pd time k >= K has ...") has
  the identical vacuity, so the two agree; this is fidelity, not a defect.
  (Mathematically the case is empty: if k* attains the max defining D3(x) then
  x_{k*} is pd, and repeating from x_{k*+1} gives infinitely many pd times.)
- Attainment of the D3 maximum: the card asserts "(an attained max)"; Lean
  proves it (`d3_isGreatest`) inside the Statement module from
  `d3Term_le_bound`, so the definition does not rely on any tier-0 assertion.

Outcome: no strengthening and no weakening found.

### Attack 3 -- axiom set and declaration type

- `lean/Manifest.json` `claims` entry for L315: `axioms` =
  `["propext", "Classical.choice", "Quot.sound"]`; `module` =
  `Collatz.SpinePotential.L315_ReachingOneIffKills.Statement`; `pretty` =
  `Collatz.CollatzConjectureC ↔ Collatz.L526.statement ∧ Collatz.L527.statement ∧ Collatz.L528.statement`.
  This is exactly the allowed set of the tier law; no `sorryAx`, no
  `Lean.ofReduceBool` (`native_decide`).
- Declaration type: `theorem claim : L315.statement` inside
  `namespace Collatz.L315`; `L315.statement` resolves to
  `Collatz.L315.statement` (no `Collatz.L315.L315` namespace exists; grep over
  `lean/` finds `namespace Collatz.L315` only in this folder's two files).
  `def statement : Prop := CollatzConjectureC ↔ (L526.statement ∧
  L527.statement ∧ L528.statement)`.
- Independent elaboration check (scratch, run from `lean/` with
  `lake env lean <file>`; writes nothing):

  ```lean
  import Collatz.SpinePotential.L315_ReachingOneIffKills.Proof
  set_option pp.coercions true
  set_option pp.funBinderTypes true
  #print Collatz.L315.statement
  #check @Collatz.L315.claim
  #print axioms Collatz.L315.claim
  #print Collatz.CollatzConjectureC
  #print Collatz.ReachesOne
  #print Collatz.collatzC
  #print Collatz.collatzT
  #print Collatz.L526.statement
  #print Collatz.L527.statement
  #print Collatz.L527.PdDepthsTendToInfinity
  #print Collatz.L527.IsPd
  #print Collatz.L527.d3
  #print Collatz.L527.d3TermSet
  #print Collatz.L527.d3Term
  #print Collatz.L527.pdVal
  #print Collatz.L528.statement
  #print Collatz.L528.BoundedDepthSubsequence
  #print Collatz.L529.DivergentOrbit
  #print axioms Collatz.L527.d3_isGreatest
  example : Collatz.L315.statement =
      (Collatz.CollatzConjectureC ↔
        (Collatz.L526.statement ∧ Collatz.L527.statement ∧ Collatz.L528.statement)) := rfl
  ```

  Output: `Collatz.L315.claim : Collatz.L315.statement`;
  `'Collatz.L315.claim' depends on axioms: [propext, Classical.choice,
  Quot.sound]`; every `#print` body matched the frozen source text (the
  `d3Term` body printed as `3 * ↑(padicValNat 2 (Collatz.collatzT^[k] x + 1))
  - 2 * ↑k`, cast at the leaves); the `rfl` example elaborated without error.
  Outcome: the declaration proves exactly the statement, under exactly the
  allowed axioms.

### Attack 4 -- shared or auxiliary definitions that could narrow the statement

- Core facade imports `Core.Maps`, `Core.Orbits`, `Core.ParityVec`,
  `Core.CycleEquation`. The last two declare only `parityVec`, `oddSteps`,
  `stoppingTimeSet`, `stoppingTime`, `totalStoppingTime`, `cycleRho`,
  `AdmissiblePositions`, `CycleEquation` -- none of the names used by the L315
  chain, so no shadowing.
- Grep over all of `lean/` finds exactly one definition each of `collatzC`,
  `collatzT`, `ReachesOne`, `CollatzConjectureC`, `DivergentOrbit`, `IsPd`,
  `d3`, `pdVal`, `d3Term`, `d3TermSet`, `PdDepthsTendToInfinity`,
  `BoundedDepthSubsequence`, all in the modules read. The namespaces
  `Collatz.L526`, `L528`, `L529` are opened only in their Statement modules;
  `Collatz.L527` also in its Proof.lean (not imported by the L315 Statement);
  `Collatz.L315` only in this folder.
- No `notation`, `macro`, `syntax`, `export`, `open`, or `set_option` lines in
  any Statement module or in `Core/Maps.lean`, `Core/Orbits.lean`; name
  resolution is by explicit namespace prefixes only.
- `L527.IsPd` and depths are applied to `collatzT^[k] n`, the same orbit
  points the card's "pd time k" refers to; no auxiliary predicate restricts
  the index set, the depth range, or the class of orbits beyond `1 ≤ n` and
  `DivergentOrbit n`.
- The manifest's `sha256Unfolded` for L315 equals its `sha256` and its
  `pretty` is the folded conjunction of the three named statements, which is
  what the card asks for ("the L526 statement", etc.); the components were
  audited individually above.

Outcome: nothing narrows the statement.

## Findings

1. **No fidelity defect found.** Severity: none. Not load-bearing. Every card
   clause, quantifier, bound, index convention and map convention has an
   exact Lean counterpart and vice versa; the axiom set is the allowed one.
2. **Comment paraphrase in `Statement.lean` header** (lines 6-10 of
   `lean/Collatz/SpinePotential/L315_ReachingOneIffKills/Statement.lean`):
   the header's "Statement field:" text paraphrases the card ("there is no
   nontrivial T-cycle ... realizes the tower horn ... realizes the top-density
   horn") rather than quoting it. Severity: informational. Not load-bearing:
   the `def statement` is the audited object and is faithful; the paraphrase
   is accurate in content.
3. **Assignment named a `Fidelity.lean` that does not exist** in the L315
   folder (only `Statement.lean` and `Proof.lean`). Severity: informational
   (assignment text, not the subject). Not load-bearing.
4. **Prebuilt oleans predate the checkout.** The `.lake/build` oleans in the
   review worktree carry an earlier build time than the worktree files, so the
   `#print` run may have read an earlier build. Severity: informational. Not
   load-bearing: every printed body was compared with the frozen source and
   matched, and the frozen `lean/Manifest.json` independently records the same
   statement and axioms as of 2026-09-17T18:18:48Z. I did not rebuild, because
   a build writes under the read-only worktree.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": not present; every quantifier is a plain
  universal over `1 ≤ n`. Inapplicable.
- induction that presupposes termination: not present in the statement; the
  statement is an equivalence and the proof is kernel-checked. Inapplicable
  to a fidelity audit.
- probabilistic or averaging heuristics presented as proofs: none.
  Inapplicable.
- circular use of a statement equivalent to the claim: the statement is an
  equivalence and asserts none of its four components (the card says so and
  the Lean type `CollatzConjectureC ↔ ...` says so). Not present.
- exceptional sets dropped from density arguments: none; L528 is qualitative
  (a bounded-depth subsequence), no density appears. Inapplicable.
- finite verification cited as more than base-case coverage: none in the
  statement. The `decide` sanity theorem in L526's Statement module checks
  only the trivial cycle and is not part of any statement. Not present.
- convergence of a relaxed or averaged system standing in for the actual
  objects: none; every object is the integer T- or C-orbit itself. Not
  present.

Named patterns:

- Model-class transport instead of entailment: inapplicable (no axiom-system
  or certificate-class extension).
- Uniformity over an infinite family asserted from finitely many instances:
  inapplicable (no constants, no family parameter).
- Extremal claims audited in the claim's own units: the only extremum is D3's
  "attained max"; audited in its own units (ℤ-valued terms, `IsGreatest`),
  kernel-proved. Passes.
- Consequence sentences are claim surfaces: the statement field carries no
  "hence" sentence; the `desc:` line "all four component targets stay open"
  is consistent with the type (an iff asserts neither side). Passes.
- Carry hypotheses actually used by a quantified argument: the only
  hypotheses are positivity and divergence, both present on both sides.
  Passes.
- A composition inherits its unproved premises: the statement composes the
  three open shells as named components of an equivalence, not as premises;
  the Lean type makes that explicit. Passes.
- Reproducibility notes are claims: the card statement carries none; the Lean
  axioms line in the manifest was re-derived with `#print axioms` and matched.
  Passes.
- Verifier quotations are claims: outside this audit's read set (Standing
  prose excluded); not checked here. Marked inapplicable to the fidelity
  question.
- Verdict words spelled in full: this report writes refutation-failed in
  full. Passes.
- Certified-bracket functions fail loudly: inapplicable (no numerics).
- A harness leg with no failing input is decoration: inapplicable (no
  harness); the `rfl` example in Attack 3 would fail if `statement` were
  defined as anything else.
- A gate that reads caches instead of re-running is defective: the manifest is
  a generated view; I re-derived its axioms and statement by elaboration
  rather than trusting it. Passes (with Finding 4 noted).

Collatz-specific:

- 2-adic conjugacy misuse (true-for-the-shift is not true-for-the-integers):
  not present; `padicValNat 2` is used only as v2 of positive integers, and
  every orbit is an integer orbit. Inapplicable.

Neighboring disciplines (correlated samples; coverage of computational
checks): no statistics and no computational evidence are part of this
statement. Not applicable.

## (c) Weakest steps

1. **"Divergent" is not defined on the L527/L528 cards.** Re-derived: the
   term is L529's ("T^k(n) -> infinity as k -> infinity"), rendered as
   `Filter.Tendsto (fun k => T^[k] n) atTop atTop`, which on ℕ unfolds to
   "for every B there is K with T^k(n) >= B for all k >= K". This is the
   stated meaning. Even under the alternative reading "unbounded", the two
   coincide for a deterministic ℕ-orbit (an orbit that returns below a fixed
   bound infinitely often repeats a value and is then periodic, hence
   bounded), so no reading of the card separates them.
2. **The D3 maximum must exist for pd to be well-defined.** Re-derived from
   `d3Term_le_bound`: 2^{v2(T^k x+1)} <= T^k x + 1 and 2^k (T^k x + 1) <= 3^k
   (x+1), so 3 v2(T^k x+1) - 2k <= 3 log2(3^k(x+1)) - 5k <= 3 log2(x+1) since
   27 < 32; the term set is bounded above and nonempty, and a nonempty
   bounded-above set of integers has a greatest element. Kernel-proved in the
   Statement module; the card's "(an attained max)" is honored.
3. **"Reaches 1" with k = 0.** `ReachesOne` allows the start itself. The card
   phrase and Core's documented convention ("orbit contains 1", L25's base
   case) agree, and under C the k >= 1 reading is equivalent (1 -> 4 -> 2 ->
   1), so the choice cannot change the truth value of either side.

## (d) Strongest attack

The strongest attack was on the G1 rendering: looking for a quantifier
inversion or an off-by-one between "depths tending to infinity along pd
times" and `∀ V, ∃ K, ∀ k, K ≤ k → IsPd (T^[k] n) → V < depth`, combined with
a possible vacuity (an orbit with finitely many pd times would satisfy the
horn trivially and so be excluded by L527 for a reason unrelated to towers).
It failed because (i) the card's own formal gloss uses the same ∀V ∃K ∀k>=K
shape with the same strict inequality and the same vacuity, so the Lean and
the card agree clause for clause, and (ii) the vacuous case is empty: the
argmax of D3(x) is a pd time and the argument repeats from the next point, so
every orbit has infinitely many pd times. A fidelity defect would have needed
the Lean to quantify differently from the card, and it does not.

## (e) Dependencies -- standing reading as of 2026-09-17T18:18:48Z

From `collatz/standing.md` (and the matching `collatz/lemmas.md` rows):

| Claim | Role here | Status | Tier | Stale mark |
| --- | --- | --- | --- | --- |
| L315 | subject | proved | 2 | none (no `standing:` field) |
| L25 | consumed by the proof (C/T bridges) | proved | 2 | none |
| L526 | named component of the equivalence (G0) | open | none | none |
| L527 | named component (G1); supplies pd/depth definitions | open | none | none |
| L528 | named component (G2') | open | none | none |
| L529 | supplies `DivergentOrbit` (definitional) | open | none | none |

Reading: L526, L527, L528 and L529 enter the statement as identification
targets and definitional material, not as premises; the equivalence asserts
none of them, and the Lean type exposes this. The definitional material
(`DivergentOrbit`, `IsPd`, `d3`) is well-defined without relying on any
open claim's assertion: `d3`'s attainment is kernel-proved in the L527
Statement module. The only claim consumed as a premise of the proof's
validity is L25, at tier 2 with no stale mark; the proof itself is
kernel-checked under the allowed axioms, so no tier-0 load-bearing citation
exists. No dependency grade is pending in the ledger read.

## Verdict

**refutation-failed.** `Collatz.L315.claim` has type `Collatz.L315.statement`,
which is `CollatzConjectureC ↔ (L526.statement ∧ L527.statement ∧
L528.statement)`, and each of those four Lean statements renders its card
statement faithfully under the `[map: C/T]` and `[map: T]` conventions with
the corpus's C and T. Axioms are exactly `propext`, `Classical.choice`,
`Quot.sound`. No strengthening, weakening, convention change, domain change or
off-by-one was found.

## Limitations

- This is a fidelity audit of types. Proof bodies in `Proof.lean` and
  `L527_G1TowerKill/Proof.lean` were not read; their correctness rests on the
  kernel and the axiom audit, not on this report.
- The elaboration check ran against prebuilt oleans whose build time predates
  the checkout (Finding 4); I did not rebuild because a build writes under the
  read-only worktree. Every printed body matched the frozen source, and the
  frozen manifest agrees.
- The scratch Lean file is not a durable evidence leg; its contents are
  reproduced in Attack 3 so the check can be rerun from `lean/` as it stood on
  2026-09-17T18:18:48Z with `lake env lean <file>` after `lake exe cache get
  && lake build`.
- The card's Standing prose, Roadmap and Research were excluded and not
  checked; "verifier quotations" on the card are therefore outside this
  report.
- The assignment listed a `Fidelity.lean` that does not exist in the folder;
  nothing was audited under that name.
- The clean-checkout Lean gate (`lake build && lake exe audit --check` by a
  non-author at promotion) was not run here; the tier law requires it
  separately.

## Independence facts

Fresh context; role and model only (fresh-context session, Claude Fable 5.1);
read only the allowed set, with the two disclosed expansions under
Independence (the L529 `statement:` field; one-line grep fragments of card
bodies); no messages exchanged with any agent or person; no delegation; the
frozen subject of 2026-09-17T18:18:48Z was unchanged throughout (clean `git
status` before and after); nothing under the review worktree or the main
checkout was created, edited or deleted.
