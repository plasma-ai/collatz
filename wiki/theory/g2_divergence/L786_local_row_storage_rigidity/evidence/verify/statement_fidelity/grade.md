---
name: theory/g2_divergence/L786_local_row_storage_rigidity/evidence/verify/statement_fidelity/grade
title: "Grade: whole-statement fidelity audit of `Collatz.L786.claim` (claim L786)"
desc: "Grade of the L786 whole-statement fidelity audit by a separately spawned fresh-context grader (Claude Opus 5.5): assignment, contract and independence checks, the omitted definition section of the proof ruled resolved and immaterial, the disclosed exposure ruled immaterial, and the grader's own re-mapping and elaboration check; grade PASS, tier 2 asserted for L786 as of 2026-11-04T22:23:03Z on the conditions it lists."
tags: []
sources: []
created: 2026-11-04T23:07:08Z
updated: 2026-11-04T23:07:08Z
---

# Grade: whole-statement fidelity audit of `Collatz.L786.claim` (claim L786)

***

## Grade

**PASS** for claim L786. The reviewer's verdict is **refutation-failed**.

Reasons:

- The assignment meets the exclusions. It supplies the exact frozen subject, the convention (`[map: shortcut T]`), the consumed-row list (none) and the complete contract.
- It had one defect: it left out the definition section of `_proof.md`, which the statement field brings in with the words "as defined in the proof". The report disclosed the omission as unresolved. I have resolved it below; it is **not a material defect** and does not void the report.
- Every contract part is present and substantive.
- The only disclosed exposure is to supplied subject text (the `Proof.lean` header comment and a few lines past the allowed reading depth). It is immaterial under the content test.
- My own spot-check confirms the declaration type, the axiom set, and the clause-by-clause rendering, including every convention the omitted section fixes.

### Ruling on the assignment defect ("as defined in the proof")

The section I read is `subject/proof_exact_class_section.md`: "The exact class" of `wiki/theory/g2_divergence/L786_local_row_storage_rigidity/_proof.md` at the frozen commit, up to the next heading. I read no other part of `_proof.md`. Each convention it fixes, checked against `Statement.lean`:

- **Binary length.** `h(x)=floor(log_2 x)+1` is `def h (z : ℕ) : ℕ := Nat.log 2 z + 1`. Match.
- **Second row.** `y = T(x)` is `collatzT x`, with `collatzT n = if n % 2 = 0 then n / 2 else (3 * n + 1) / 2`. Match.
- **Bits.** The section sets bits to zero at negative indices and above the support. Lean has `bit z j = if 0 ≤ j then z.testBit j.toNat else false`, and `testBit` is false above the support. Match.
- **Carries of odd z (the carry definition and index).**
  - The section defines the carries of `z+2z+1` with `c_0=1` and `c_{i+1}=floor((b_i+b_{i-1}+c_i)/2)`.
  - Lean has `carryNat z 0 = 1` and `carryNat z (i+1) = ((bit z i).toNat + (bit z (i-1)).toNat + carryNat z i) / 2`. This is the same recurrence with the same index, and `b_{-1}=0` through `bit`.
  - The section sets carries to zero for even `z` and at negative indices. Lean has `carry z j = if z % 2 = 1 ∧ 0 ≤ j then decide (carryNat z j.toNat = 1) else false`. Match.
  - The recurrence takes only the values 0 and 1, which I checked, so the `= 1` coding loses nothing.
- **Window.** The section's window is `i-r ≤ j ≤ i+r` with `r ≥ 0`. Lean uses `r : ℕ` and the window `fun k => cell x ((i : ℤ) + k - r)` over `k : Fin (2 * r + 1)`, which is exactly `[i-r, i+r]`. I proved both endpoints in Lean.
- **Observations.** The section's `P_i` holds the parities of `x` and `y`, and for each `j` in the window the four bits `b_j(x), b_j(y), c_j(x), c_j(y)` and the indicators `j=0`, `j=h(x)`, `j=h(y)`. It says these are the only observations. Lean's `colPattern` gives `(decide (x%2=1), decide (collatzT x%2=1), window)`. Its `cell` holds exactly those four bits and those three markers (`decide (j = 0)`, `decide (j = h x)`, `decide (j = h (collatzT x))`) and nothing else. Match. The top marker is at index `h`, not `h-1`, as in the section.
- **Coefficient form and column range.** The section takes `a, b` to be arbitrary real functions on the finite alphabet, with `E(x)=Σ_{i=0}^{h(x)+r+3} (a(P_i)+i·b(P_i))`. Lean has `a b : Pattern r → ℝ` and `∑ i ∈ Finset.range (h x + r + 4), (a (colPattern r x i) + (i : ℝ) * b (colPattern r x i))`, which is the same inclusive range; I confirmed it by `rfl`.
- **Remarks in the section.** The section also says the cutoff covers both rows and all observed carries, that coefficients may be negative, and that a constant can be carried by the bottom marker. These remarks are consistent with Lean, since `a` and `b` are unrestricted reals and the `j=0` marker at window offset `r` occurs only in column 0.
- **Hypothesis (2) and the lower bound.**
  - (2) is `E(T^M x)-E(x) ≤ B + C Σ_{0≤j<M, T^j x odd} 1/T^j x` for `M ≥ 1` and positive `x` with `T^j x ≥ X` for `0 ≤ j ≤ M`. `AlmostDecrease` states the same inequality rearranged: `∀ M, 1 ≤ M → ∀ x, 0 < x → (∀ j ≤ M, X ≤ T^[j] x) → E(T^[M] x) ≤ E x + B + C * ∑ j ∈ (range M).filter (odd), 1/(T^[j] x : ℝ)`.
  - The lower bound `E(x) ≥ -D` for `x ≥ X` is `LowerBounded`.
  - The sign conditions `X≥1, D,B,C≥0` come from the statement field and are present.
  - Match.

**Why the defect does not void the report.**

- The report disclosed the omission and named exactly the three conventions that hung on it: the window shape, the carry index and the top-marker index.
- For each of them, the reviewer's own attacks pinned the Lean convention down:
  - an `rfl` check of the window `[i-r, i+r]`;
  - an exhaustive check over odd `x < 4096` that the carries are those of `x+2x+1`, carried into position `j`;
  - an `#eval` check that the top marker sits at `h`.
- Each pinned convention is exactly the one the section fixes. The section adds no observation, hypothesis or range beyond what the reviewer mapped.
- So no fidelity question the reviewer could have raised from the section remains open, and no attack the section would have prompted is missing.
- This is a grader's resolution of a disclosed assignment defect, the same mechanism the contract prescribes for an omitted consumed row. It is not a cure by agreement with the author: the comparison is against frozen text, and I made it independently.
- The defect is resolved and not material.

## Contract check

### Assignment check

- **Exclusions.**
  - The assignment withholds the card body, `_proof.md`, `evidence/`, research pages, the ledger, other reviews and the history.
  - It supplies no author advocacy beyond the code subject itself. The `Proof.lean` header comment, a proof-route sketch, travels inside the supplied Lean file. For a fidelity charge, proof bodies are not the subject, and the header does not bear on how the statement is rendered.
  - It names the refutation charge and the fidelity failure classes in full.
- **Exact subject.**
  - It lists repository-relative paths frozen at the commit of 2026-11-04T22:23:03Z, supplied as a frozen extraction.
  - It names the pinned revision by its date, together with a checkout whose HEAD is that commit.
  - I confirmed that the extracted `Statement.lean` and `Proof.lean` are byte-identical to that checkout's files.
- **Convention.** The shortcut map `T`, `[map: shortcut T]`.
- **Consumed rows.** None. I confirmed this: the manifest row has `depends: []`, and `Statement.lean` imports only `Collatz.Core` and Mathlib modules.
- **Contract.** `docs/verification.md` is supplied whole, with the Report contract, the Audit checklist including the Collatz-specific 2-adic item, and the Independence rules. `docs/anatomy.md` "Tiers" is supplied too.
- **Defect.** The definition section of `_proof.md`, incorporated by reference, was omitted. It is resolved above.
- **Minor point, not a defect for this charge.** The assignment names no durable verification home for the reviewer's probes, and the report keeps them as scratch only. Nothing in the verdict rests on a recomputation that the evidence contract would require be kept, because the verdict rests on reading the definitions. The definitional checks the verdict relies on are reproduced in this grade.

### Report parts

All parts are present and substantive:

- **Subject block.** Present. It has the reviewer's role and model, the independence facts, the frozen paths and the date 2026-11-04T22:23:03Z, the Lean identity (toolchain `leanprover/lean4:v4.34.1`, Mathlib pinned by `lake-manifest.json`, the declarations `Collatz.L786.statement` and `Collatz.L786.claim`, the module), the scope and convention, and the location of the scratch probe with a rerun command.
- **Paths read with depth, and Not read.** Present and specific.
- **Independence.** Present. It records the separation from authorship, the material allowed and actually read, that the frozen text was unchanged, and no excluded communication or search. It discloses the four proof-body lines.
- **(a) Restatement.** Present. It states every quantifier, gives the quantifier order with the constants existential before `x` and `M`, and includes the pd disclaimer.
- **Attacks run.** Present and serious:
  - the declaration type and axioms;
  - a mapping from prose to Lean and one from Lean to prose;
  - strengthening and weakening;
  - junk values (`h 0`, `T 0`, `1/x_j`, `toNat`, ℤ window arithmetic);
  - vacuity (the antecedent can be met, the orbit condition can be met, the conclusion is not trivial);
  - narrowing by auxiliary definitions.
- **(b) Checklist verdicts.** Present for all eight canonical failure modes, the seven shared ones plus the Collatz-specific 2-adic conjugacy item. Present also for all twelve named patterns, each with a verdict or "not applicable" and a reason.
- **(c) Weakest steps.** Three, each re-derived: the delegated definition, the carries of the second row, and the top columns.
- **(d) Strongest attack.** Present. The target was the carry and window conventions, and the report explains why the attack failed.
- **(e) Dependencies.** Present. Its reading is that there are no consumed claims.
- **Verdict.** **refutation-failed**, written in full.

The report's statement that the subject could not settle the delegation was a disclosed open point. It was not a missing part, and it is now resolved.

## Independence check

The report discloses three things:

- It read the `Proof.lean` header comment, which the assignment permits and which includes a proof-route sketch.
- It read the first definitions after the header and the `RowData` structure near lines 784-794, slightly past the allowed depth of "header and declaration names".
- It saw the four opening lines of `claim`'s proof body.

None of this is excluded material. It is all text of the supplied frozen subject, and the assignment's limit concerned reading depth within a supplied file.

**Materiality ruling, by the content test: immaterial.**

- Nothing in the report could only have come from this text. Every finding and attack rests on `Statement.lean`, the Core files, the manifest and Lean elaboration.
- The one remark that resembles the header — that `a ≡ 1, b ≡ 0` violates the almost-decrease law along `2^k - 1` — is an elementary fact. It is not load-bearing for the verdict; it only illustrates that the conclusion is not vacuous.
- Neither the direction of the attacks nor the strength of the refutation charge followed the proof text. The attacks target the statement's conventions, and the proof bodies are kernel-checked and outside the fidelity subject.

No excluded communication or search exposure is reported or apparent.

## Mathematical spot-check

I wrote two scratch files (`Grade.lean` and `Grade2.lean`) in the grader's scratch folder. Each was elaborated with `cd lean && lake env lean <file>` at the frozen checkout, and each elaborated without errors.

- **Declaration type.**
  - `#check @Collatz.L786.claim` gives `claim : statement`, and `example : Collatz.L786.statement := Collatz.L786.claim` elaborates.
  - The source has `theorem claim : statement := by` inside the file's single `namespace Collatz.L786`, which runs from line 49 to line 1683.
  - A grep of `Proof.lean` for `sorry`, `axiom`, `notation`, `macro`, `syntax`, `elab`, `implemented_by`, `extern`, `unsafe`, `opaque`, `set_option`, attributes and instances found nothing that could rebind `statement`.
- **Axioms.** `#print axioms Collatz.L786.claim` gives `[propext, Classical.choice, Quot.sound]`. This matches the manifest, whose `compiler` list is empty.
- **Statement.** `#print Collatz.L786.statement` agrees with the manifest's `pretty` text: `∀ r (a b : Pattern r → ℝ), (∃ X D B C, LowerBounded r a b X D ∧ AlmostDecrease r a b X B C) → ∃ K, ∀ x, 0 < x → |energy r a b x| ≤ K`.
- **Window.** I proved `(colPattern r x i).2.2 ⟨0,_⟩ = cell x (i - r)` and `(colPattern r x i).2.2 ⟨2r,_⟩ = cell x (i + r)`.
- **Sum range.** `energy` equals the sum over `Finset.range (h x + r + 4)` by `rfl`.
- **Cells against a from-scratch implementation.**
  - I wrote my own bit function (`(z / 2^j) % 2`, zero at negative `j`) and my own carry recurrence, transcribed from the proof section.
  - For every `x` in `1..3000` and every column `j` in `-5..34`, Lean's `cell x j` equals the 7-tuple built from them for both rows: the bits, the parity-gated carries, and the three markers using `Nat.log 2 _ + 1`.
  - The check covers negative indices, the columns above the top of the support, and both parities. Result: `true`.
- **Carry convention.**
  - For odd `z = 2n+1` with `n < 3000` and `i < 30`, `myCarry z i ≤ 1`, and bit `i` of `3z+1` equals `(b_i + b_{i-1} + c_i) mod 2`. These are the carries into position `i` of `z + 2z + 1`. Result: `true`.
  - For `1 ≤ x ≤ 3000`, bit `h x - 1` is 1 and bit `h x` is 0, so the top marker is the index just above the top bit. Result: `true`.
- **Vacuity.**
  - I proved that the antecedent holds for `a = b = 0` with `X = 1` and `D = B = C = 0`.
  - I proved `collatzT^[j] (2^M * X) = 2^(M-j) * X` for `j ≤ M`, so the orbit condition can be met for every `X ≥ 1` and `M`. This closes the reviewer's failed scratch example.
  - I proved `energy r (fun _ => 1) (fun _ => 0) x = h x + r + 4`, so the conclusion excludes some energies and is not trivial.
- **Remaining clauses**, checked by reading.
  - **"All integers x ≥ X" over ℕ.** This is faithful because `X ≥ 1`. The prose does not type `X`; a real `X ≥ 1` would be equivalent to its ceiling, since the conditions only compare integers `x` with `X`.
  - **The extra `0 < x` in `AlmostDecrease`.** It is implied by `X ≤ x` and `1 ≤ X`.
  - **`1/(x_j : ℝ)`.** It is applied only where `x_j ≥ 1`.
  - **"Uniformly bounded".** Rendered as a single `K` after the constants, for all positive `x`.
  - **"Fixed independently of x and M".** Rendered by binding `r, a, b` and the constants outside `x` and `M`.
  - **"No history or globally computed labels".** `colPattern` reads only `x` and `collatzT x`.
  - **The pd and divergence disclaimers.** They assert nothing, and Lean asserts nothing beyond the field.

I found no defect.

## Tier assertion and conditions

The grade is PASS and the verdict is refutation-failed. I assert **tier 2** for L786 as of 2026-11-04T22:23:03Z, bound to the Lean tree of the frozen commit at that time. The assertion is not in force unless all of the following hold:

1. A clean-checkout Lean gate of the frozen commit (`lean/scripts/gate.sh`: `lake build`, `lake exe audit --check`, and self-test stamp validation) has been run by a non-author and passes. That gate is cited on the card with its UTC date and the tree it checked.
2. The card cites, by role, model, UTC date and repository-relative path:
   - the fidelity review report (fresh-context reviewer, Claude Opus 5.5, examined 2026-11-04);
   - this grade (fresh-context grader, Claude Opus 5.5, graded 2026-11-04);
   - the frozen subject, including `subject/proof_exact_class_section.md`, which this grade relied on to resolve the assignment defect.
3. The card's standing prose was outside the review's read set. It is reconciled in the same change that records the tier:
   - it states that the whole statement is covered by `Collatz.L786.claim`;
   - it states the axiom set (no `assumes: compiler`);
   - it states that the assignment omitted the "The exact class" section and that the grader resolved the omission as immaterial;
   - it states the disclosed exposure (the `Proof.lean` header and a few lines past the allowed depth, plus four proof-body lines) and the grader's ruling that it is immaterial;
   - roadmap items are reconciled.
4. On the promoted tree, nothing that defines the statement's meaning differs from the frozen commit:
   - the card's `statement:` field;
   - the "The exact class" definition section of `_proof.md`, which the field incorporates by reference;
   - `Statement.lean` and every definition it reaches, including `collatzT`;
   - the claim's `lean/Manifest.json` row (over every field both rows carry except `module`);
   - the toolchain and Mathlib pins.

   Otherwise the carry-forward and re-grade rules of `docs/verification.md` "Exact subjects and durable evidence" govern.
5. Recommended, not a condition: keep this grade's two probe files with the filed record, or state that they were scratch only. The report's own probes were scratch only.

## Grader independence facts

- **Role and model:** fresh-context grader, model Claude Opus 5.5.
- **Distinctness:** distinct from the claim's author and from the reviewer. I did not write or help write claim L786, its Lean files, its proof or the report. I received only the grading assignment.
- **What I read:**
  - the reviewer's assignment, the reviewer's report, and the frozen subject extraction;
  - all of the extraction's Lean files and the manifest excerpt; of `Proof.lean`, the header, the namespace and declaration lines, a grep for rebinding constructs, and the passages the reviewer disclosed reading (lines 30-60, 780-796, 1580-1590), read to apply the content test;
  - in `docs/verification.md`, the Independence, Report contract, Grading, Audit checklist and Collatz-specific sections, plus the carry-forward passage;
  - `docs/anatomy_Tiers.md`;
  - `subject/proof_exact_class_section.md`.
- **What I did not read:**
  - the card body;
  - any other part of `_proof.md`;
  - `evidence/`;
  - other reviews or grades;
  - other folders of the commission;
  - git history;
  - the web.
- **Tools and checkout:** no language-server tool was used. I compared files in the frozen Lean checkout read-only and elaborated scratch files only through `lake env lean`; I edited and built nothing there and ran no git commands.
- **Exposure:** no excluded material, communication or search exposure.
- **Date of grading:** 2026-11-04 (UTC).
