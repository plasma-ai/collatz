---
name: theory/g1_tower/L760_shifted_wrong_sign_control/evidence/verify/statement_fidelity/grade
title: "Grade of the whole-statement fidelity audit of `Collatz.L760.claim` (claim L760)"
desc: "Grade of the L760 whole-statement fidelity audit by a separately spawned fresh-context grader (Claude Opus 5.5): assignment, contract and independence checks (no exposure), the readings of the coprime polynomials as P and Q and of the closing disclaimer as unrendered, and the grader's own re-mapping and elaboration check; grade PASS, tier 2 asserted for L760 as of 2026-11-04T22:23:03Z on the conditions it lists."
tags: []
sources: []
created: 2026-11-04T23:07:08Z
updated: 2026-11-04T23:07:08Z
---

# Grade of the whole-statement fidelity audit of `Collatz.L760.claim` (claim L760)

***

## Grade

**PASS** for L760. The reviewer's verdict is **refutation-failed**.

Reasons:

- **Assignment.** It meets the exclusions. It supplies the exact subject, the convention, the consumed rows and the full contract (details under Contract check).
- **Report.** Every part of the Report contract is present and substantive.
- **Independence.** No exposure is disclosed, and I found nothing in the report that points to one.
- **Spot-check.** I re-mapped the riskiest clauses myself and confirmed the declaration type and the axiom set. Neither turned up a fidelity defect.

**Assignment check.** I checked the reviewer's assignment against `subject/docs/verification.md` "Independence and the assignment".

- **Charge (item 1):** present. It is a refutation charge naming the fidelity failure classes: weakening, strengthening, dropped or added clauses, junk values, vacuity, a declaration type other than `statement`, and axioms outside the three allowed.
- **Statement and convention (item 2):**
  - It supplies `subject/statement_field.txt` verbatim and states that the card has no Conventions or Scope paragraph.
  - It lists consumed rows as "none". That is correct when derived from the frozen bytes:
    - the field names no other claim;
    - the manifest row has `depends: []`;
    - `Statement.lean` imports only `Mathlib`;
    - `Proof.lean` imports only `...L760_ShiftedWrongSignControl.Statement`.
  - **Factual slip, immaterial:** the assignment says the statement module imports `Collatz.Core` and Mathlib, but it imports only Mathlib. This does not change the consumed-row list (still none). The reviewer caught and disclosed it.
- **Exact subject (item 3):** repository-relative paths, frozen at the commit of 2026-11-04T22:23:03Z (identified by date, per convention 9). It points to a frozen extraction and a checkout pinned at that commit. The card body, `_proof.md`, `evidence/`, standing and tier are cut out as required.
- **Checklist and contract (item 4):** the whole of `docs/verification.md` is supplied, with no shortened substitute.
- **Verification home (item 5):** the assignment does not name `evidence/verify/`, and the report is written to scratch. This does not void the review: the filer files the report, and the verdict rests on reading the statement and definitions, not on retained computation. The filer should place the report and this grade in the claim's verification home.
- **Dependency standing (item 6):** not applicable, since no claims are consumed.
- **Exclusions:** no private plans, motivation, sibling verdicts or advocacy are supplied. The "Rendering notes" in `Statement.lean` and the header comment of `Proof.lean` are frozen subject text, not excluded material.

## Contract check

Each part was checked against "Report contract — void if any part is missing".

- **Subject block:** present.
  - Role and model: "fresh-context reviewer, model Claude Opus 5.5". Non-authorship and assignment-only input are stated.
  - Frozen repository-relative paths with the date 2026-11-04T22:23:03Z.
  - Lean identity: toolchain `v4.34.1`, Mathlib pinned via `lake-manifest.json`, and both declaration names.
  - Scope: whole-statement fidelity only.
  - Probe location and rerun method: scratch `probe.lean`, run with `lake env lean`.
- **Paths read with depth, and Not read:** present and specific. This includes partial reading of `Proof.lean` (header, auxiliary definitions, theorem names, the `claim` type) and of `Core/*.lean` (names only, which is enough because the statement does not import Core).
- **Independence section:** present. It covers separation from authorship, material allowed and actually read, that the extraction was unchanged, that no exposure occurred, and that the Rendering notes were checked against the Lean rather than accepted.
- **(a) Restatement:** present and complete. It covers all eleven conjuncts, the ℕ/ℚ/ℝ types, the non-truncation of `a − d` and `D − 2^d`, the definition of xi, and the two closing sentences, classified as consequence and disclaimer.
- **Attacks:** substantive.
  - Clause-by-clause mapping in both directions; the conjunct count of 11 is correct.
  - Strengthening and weakening: divisibility over ℤ[X] versus ℚ[X], the coprimality convention, xi's bracketing, and the 3-adic unit and congruence readings, probed on both sides.
  - Junk values: Q(q) = 0 making xi = 0, `padicValRat 3 0 = 0`, and natural-number subtraction.
  - The declaration type, checked by a metaprogram, and the axiom print.
  - The only auxiliary predicate, `ZeroModThreePow`.
- **(b) Checklist verdicts:** all 20 items have an explicit verdict or an explicit "not applicable" with a reason. That is the 7 canonical modes, the 12 named patterns and the Collatz-specific 2-adic conjugacy mode.
- **(c) Weakest steps:** three, re-derived in the reviewer's own words: the unrendered disclaimer, the coprimality convention, and the Z_(3) congruence.
- **(d) Strongest attack:** junk value of xi through division by Q(q) = 0. The reviewer explains why it fails: the statement itself asserts `0 < aeval q Q` and `0 < xi`.
- **(e) Dependencies:** the reading is stated (no consumed claims) with its basis.
- **Verdict:** **refutation-failed**, written in full.
- **Limitations and Independence facts:** present.
  - **Open limitation:** the H coprimality check was not run. I closed it under Mathematical spot-check, and it does not bear on the verdict.
  - **Minor:** the Mathlib revision was not cross-checked against the built checkout. This is immaterial, because I re-elaborated against that checkout.

## Independence check

- **Disclosed exposure:** none.
- **Filer's redactions:** machine-local scratch paths and a tool-harness name were replaced with neutral descriptions. This is not an exposure.
- **Content test:**
  - Every substantive element of the report traces to allowed material: the statement field, the `Statement.lean` source and notes, the `Proof.lean` header and declaration names, the manifest row, `verification.md` and `anatomy_Tiers.md`. The reviewer's own probes account for the rest.
  - Nothing in the report could only have come from the card body, `_proof.md`, `evidence/` or other reviews.
  - The direction of the attacks follows the charge and the Audit checklist, not any author narrative.
  - The reviewer's reading of the disclaimer clause is argued from the field alone, and the report says that reading it as mathematical content would need excluded material. That is the correct handling.
- **Ambient context:** the report does not mention ambient repository instructions loaded into the session context. Such instructions, if present, carry no L760 content, so they are immaterial by the content test.
- **Ruling:** no exposure; independence holds.

## Mathematical spot-check

I wrote a probe file in the grader's scratch folder that imports `Collatz.G1Tower.L760_ShiftedWrongSignControl.Proof`, run with `cd lean && lake env lean <file>` against the frozen checkout. Every probe elaborated without error. I also did one exact-rational computation in Python.

**Declaration type and axioms.**

- `#check @Collatz.L760.claim` prints `claim : statement`.
- A `run_cmd` on the environment confirms the stored type of `Collatz.L760.claim` is syntactically `.const Collatz.L760.statement []` (`isConst statement: true`).
- `statement` is a definition with no universe parameters.
- `#print axioms Collatz.L760.claim` gives `[propext, Classical.choice, Quot.sound]`. There is no `Lean.ofReduceBool` and no custom axiom.
- `Proof.lean` contains no `native_decide`, `sorry`, `axiom`, `opaque` or `implemented_by`. Its large-number facts use `decide +kernel`. This matches the manifest's `compiler: []`.

**Elaborated statement against the extraction.** `#print Collatz.L760.statement` from the built environment matches `Statement.lean` lines 103–111 and the manifest's `pretty` form:

```lean
↑a = ⌊↑d * Real.logb 2 3⌋ - 2 ∧ 1 / 8 < q ∧ q < 1 / 4 ∧ X ^ 9 ∣ Q * H - P ∧
  IsCoprime (map (Int.castRingHom ℚ) P) (map (Int.castRingHom ℚ) Q) ∧
  (aeval q) P < 0 ∧ 0 < (aeval q) Q ∧ 0 < xi ∧ padicValRat 3 xi = 0 ∧
  ZeroModThreePow d (2 ^ g * xi + 1) ∧ 1 < xi.den
```

`#print` also confirmed:

- `xi := -(↑N / ↑D) * ((aeval q) P / (aeval q) Q)`
- `q := ↑x / ↑D`
- `N := D - 2 ^ d`
- `g := a - d`
- `ZeroModThreePow k r := r = 0 ∨ ↑k ≤ padicValRat 3 r`
- `Real.logb b x = Real.log x / Real.log b`

**Clauses I judged riskiest, re-mapped independently.**

1. **"is a unit at 3" and the junk value v₃(0) = 0.**
   - I confirmed `padicValRat 3 0 = 0`. Alone, `padicValRat 3 xi = 0` would therefore be vacuous at xi = 0.
   - The conjunct `0 < xi` excludes that case.
   - The division junk (Q(q) = 0 giving xi = 0) is likewise excluded by `0 < aeval q Q` and `0 < xi`.
   - So "positive and a 3-adic unit" is rendered exactly.
2. **"2^g xi + 1 = 0 modulo 3^d in Z_(3)".**
   - r ∈ 3^d·Z_(3) holds exactly when r = 0 or v₃(r) ≥ d. This is the `ZeroModThreePow` disjunction, with no truncation, because `padicValRat` is ℤ-valued and `(k : ℤ)` is compared directly.
   - I proved `padicValRat 3 (9/2) = 2`: a 2-power denominator is allowed and the 3-power numerator counts.
   - I proved `padicValRat 3 (1/3) = -1`: a 3-power denominator is not 3-integral and fails any k ≥ 0.
   - So the predicate is neither trivial nor too strong.
   - The exponent `(2 : ℚ) ^ g` uses `g = a − d`. I checked `d < a`, `g + d = a` and `g = 1164089` by `decide`, so there is no truncation.
3. **Coprimality, "The polynomials are coprime".**
   - `aeval r p = eval r (p.map (Int.castRingHom ℚ))` holds for every `p : ℤ[X]`, so the ℚ[X] images are the right objects.
   - `¬ IsCoprime (X : ℚ[X]) X` holds, so the predicate is not trivial.
   - Over a field, `IsCoprime` means the gcd is a unit, i.e. no common nonconstant factor.
   - The field does not say which polynomials. The reviewer did not check H. By exact-rational Euclid in Python, gcd(P, Q) = gcd(H, P) = gcd(H, Q) = 1 over ℚ, so every reading is true.
   - I rule P and Q the faithful reading. In context P/Q is the approximant whose order-9 contact with H the field has just stated, and coprimality of the pair makes P/Q reduced. Coprimality involving H has no role in the claim. The rendering note at `Statement.lean` lines 31–36 states this reading openly.
   - A stronger pairwise reading is true but unrendered, and I do not count that as a fidelity defect.
4. **Contact.** The Python product gives QH − P with coefficients z^0…z^8 equal to 0 and z^9…z^13 equal to (256, 384, −256, 0, −512). This matches the `Proof.lean` header. "Divisible by z^9" asserts divisibility, not exact order, and `X ^ 9` is monic, so divisibility in ℤ[X] and ℚ[X] coincide.
5. **Reduced denominator.** I checked that `6/4 = 3/2` and `(3/2 : ℚ).den = 2`, so `Rat.den` is the lowest-terms denominator.
   - "Its" refers to xi, the subject of the preceding sentence. The closing "not an integer realizer" is the same fact.
6. **Floor clause.** `(a : ℤ) = ⌊(d : ℝ) * Real.logb 2 3⌋ - 2`, with `Real.logb 2 3 = Real.log 3 / Real.log 2` by `rfl`. This is log₂3 with no base or argument swap, and the cast is from ℕ to ℤ. `1/8 < q < 1/4` is in ℚ.
7. **Closing sentences.**
   - The "Thus" sentence is an existential consequence ("need not be accompanied by failure"), witnessed by the rendered conjuncts for sign and congruence.
   - "Not an integer realizer" is `1 < xi.den`.
   - "Or a counterexample at the required logarithmic-window contact scale" uses a scale the field never defines, and it disclaims achievement rather than asserting a property. There is no proposition to render from the field alone, and leaving it out neither strengthens nor weakens the positive content.
   - I agree with the reviewer's ruling. This is the most interpretive point in the rendering, and it is disclosed in the `Statement.lean` notes.

**Verdict of the spot-check:** no clause is weakened, strengthened, dropped, added or mis-typed. There is no vacuous antecedent, because the statement has no hypotheses or binders. The declaration type is the constant `Collatz.L760.statement`, and the axiom set is within the allowed three.

## Tier assertion and conditions

The grade is PASS with verdict **refutation-failed**. As fresh-context grader I **assert tier 2 for L760 as of 2026-11-04T22:23:03Z**, bound to the Lean tree of the frozen commit of that date. The assertion is in force only while all of the following hold:

1. **Clean-checkout gate.** A clean-checkout Lean gate of the frozen commit (`lean/scripts/gate.sh`: `lake build`, `lake exe audit --check`, self-test stamp validation), run by someone other than the author, passes.
   - Its axiom report for `Collatz.L760.claim` must show only `propext`, `Classical.choice` and `Quot.sound`, with no compiler axioms, consistent with manifest `compiler: []`.
   - The acceptance must cite that dated gate.
   - If the gate fails, or reports any compiler axiom, this assertion is not in force.
2. **Citation on the card.** The card cites the report and this grade by:
   - role: "fresh-context reviewer" and "fresh-context grader";
   - model: Claude Opus 5.5 for both;
   - date: examination and grading on 2026-11-04 UTC, subject frozen at 2026-11-04T22:23:03Z;
   - filed repository-relative paths in the claim's verification home.

   No person, agent, session or harness is named.
3. **Standing prose reconciled in the same change.** The card's standing prose, roadmap items and tier field were outside the review's read set. They are reconciled in the same change as the promotion, and the integrator runs the verifier-quotation check against the filed report and this grade.
   - Any sentence describing what the Lean covers must agree with the readings graded here: "the polynomials" as P and Q, and the closing disclaimer about the logarithmic-window contact scale as interpretive and unrendered.
4. **No change in meaning.** The `statement:` field, `Statement.lean`, every definition the statement reaches, and the L760 manifest row (every field both rows carry except `module`) stay unchanged in meaning from the frozen subject, under the carry-forward rule. A change to any of them ends coverage until the claim is re-graded.
5. **Card `lean` field.** It names `Collatz.L760.claim` (statement `Collatz.L760.statement`) and records no `assumes: compiler`.

## Grader independence facts

- **Role:** fresh-context grader, model Claude Opus 5.5. I am distinct from the claim's author and from the reviewer (a separate fresh context), and I received only the grading assignment.
- **Read:** the grading assignment; the reviewer's assignment and report; and the frozen extraction under `subject/`:
  - the statement field, `Statement.lean` and the manifest excerpt, in full;
  - `Proof.lean`: header comment, imports and declaration names only (via grep), with no proof bodies studied;
  - `Core.lean`, in full;
  - the toolchain file and the Mathlib entry of `lake-manifest.json`;
  - `verification.md`: "Independence and the assignment", "Report contract", "Independent routes", "Grading and claim standing", "Audit checklist" and "Collatz-specific";
  - `anatomy_Tiers.md`, in full.
- **Not read:** the card body, `_proof.md`, `evidence/`, research pages, ledger or standing views, other reviews or grades, other fidelity folders, git history and the web. I used no language-server tools. I did not build, edit or run git in the frozen checkout; I ran only `lake env lean` on my own scratch file.
- **Ambient context:** standing repository instructions, generic memory notes and a git-status listing of file paths were loaded into the session context by default. None of them carries L760 content, so they are immaterial by the content test.
- **Date:** grade made 2026-11-04 UTC (completed 2026-11-04T22:37:10Z), subject frozen at 2026-11-04T22:23:03Z.
