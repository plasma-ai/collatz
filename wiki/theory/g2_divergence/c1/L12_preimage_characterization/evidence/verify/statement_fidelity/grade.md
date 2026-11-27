---
name: theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/statement_fidelity/grade
title: "Grade: whole-statement fidelity audit of `Collatz.L12.claim` (claim L12)"
desc: "Grade of the L12 whole-statement fidelity audit by a separately spawned fresh-context grader (Claude Opus 5.5): assignment, contract and independence checks, the proof-term and tactic-line displays ruled immaterial, and the grader's own re-mapping and elaboration check; grade PASS, tier 2 asserted for L12 as of 2026-11-04T22:23:03Z on the conditions it lists."
tags: []
sources: []
created: 2026-11-04T23:07:08Z
updated: 2026-11-04T23:07:08Z
---

# Grade: whole-statement fidelity audit of `Collatz.L12.claim` (claim L12)

***

## Grade

**PASS** for claim L12. The reviewer's verdict is **refutation-failed**.

Reasons:

- **Assignment.** It meets the exclusions and supplies the items the audit needs:
  - a refutation charge;
  - the exact statement field, with the fact that the card has no Conventions or Scope paragraph;
  - the convention (`[map: C]`, Z_{>=1});
  - the consumed rows (none, derived from the frozen bytes: no `depends_on`, manifest `depends: []`, the statement module imports only `Mathlib.Data.Set.Card` and `Collatz.Core`);
  - a frozen extraction named by repository-relative paths and the freeze date 2026-11-04T22:23:03Z;
  - the whole of `docs/verification.md`, so the full Report contract and Audit checklist, with no shortened substitute.

  It supplies no author advocacy, plans, sibling verdicts or narrative. The rendering notes in `Statement.lean` and the proof-route header in `Proof.lean` are subject bytes, not excluded material.

  Two minor points, neither a defect:

  - The pinned revision is named by its UTC date and a checkout whose HEAD is that commit, not by a commit id. That satisfies "names the pinned revision" for this private commission and agrees with convention 9.
  - The assignment does not name a durable verification home (contract item 5). For a fidelity audit whose findings are mathematical, filing is the filer's step (see the conditions below). It does not affect the report's validity.
- **Report.** Every contract part is present and substantive (see the contract check).
- **Independence.** The only exposures disclosed are subject material and are immaterial.
- **My spot-check.** It independently confirms the clause mapping of the riskiest clauses, the declaration type and the axiom set.

## Contract check

| Part | Present | Substantive? |
| --- | --- | --- |
| Subject block | Yes | Role "fresh-context reviewer", model Claude Opus 5.5, non-authorship stated. Frozen paths are repository-relative, with depth. Date 2026-11-04 (UTC), with the freeze instant stated. Scope and convention given (C as `collatzC`, Z_{>=1} as `{n : ℕ \| 1 ≤ n}`). Lean identity: toolchain v4.34.1, Mathlib pin, module, both declaration names and the manifest row. Probe locations and rerun instructions given. |
| Paths read / Not read | Yes | Read depth per file. Proof.lean was read as header plus theorem types; a grep window also showed the first tactic lines, and the report discloses this. |
| Independence | Yes | Separation from authorship, the read set, the subject unchanged, and no excluded material or search exposure. The `#print` proof-term display is disclosed. |
| (a) Restatement | Yes | In the reviewer's own words, with every quantifier (∀ m ≥ 1), both case splits, all five properties of (m−1)/3, (A1)–(A4) and the (B) table. The interpretive choice for "backward C-tree" is stated. |
| Attacks | Yes | All six required kinds are run: clause mapping in both directions, strengthening and weakening, junk-value and vacuity probes (ℕ subtraction and division, `collatzC 0`, `ncard` on infinite sets, inhabited antecedents), declaration type and axioms, and auxiliary-definition narrowing, including a ℤ-image equivalence probe. |
| (b) Checklist | Yes | All 7 shared canonical modes, the Collatz-specific 2-adic conjugacy mode, and all 12 named patterns each carry an explicit verdict. Every "not applicable" gives a reason. The two referenced disciplines are addressed. "Verifier quotations" is correctly deferred to the grader or integrator, since the standing text is outside the reviewer's subject. |
| (c) Weakest steps | Yes | Three steps, each re-derived: the "branching" reading, exactness and range of ℕ division, and the totality of the mod-18 table. |
| (d) Strongest attack | Yes | The pruned-tree reading of the "backward C-tree", where m = 4 has only the child 8. The report gives three reasons it fails as a fidelity defect. |
| (e) Dependencies | Yes | The reading used is stated: no consumed claims. Core `collatzC` is confirmed well-defined without any claim. |
| Verdict | Yes | **refutation-failed**, written in full. |

The Limitations and Independence facts sections are also present. The rerun instructions cite probes kept in the reviewer's scratch. This is acceptable because the verification is mathematical: the clause mapping stands without executable evidence, and the probes are corroboration, not the recomputation the evidence contract governs.

## Independence check

The report discloses two displays beyond the strict read instruction, both subject material:

1. **The proof term printed by `#print Collatz.L12.claim`.**
2. **The first tactic lines of some proof bodies, shown through a grep context window.** Examples are `simp only [preimages, Set.mem_ofPred_eq, collatzC]` and `split_ifs with h <;> omega`.

Neither is excluded material under "Exclusions". Proof bodies are frozen subject bytes; they were outside the reviewer's audit scope and are not advocacy.

**Materiality ruling (content test): immaterial.**

- The only report content that echoes either display is the tactic shape `split_ifs <;> omega` in the reviewer's own membership probe. That is a proof technique for a scratch lemma, not a fidelity judgment.
- Every fidelity conclusion in the report (the clause table, the junk-value analysis, the "branching" reading, the strongest attack) can be derived from `statement_field.txt`, `Statement.lean`, Core and elaboration output alone. I re-derived them that way below.
- Neither display bears on the direction of an attack or the strength of the refutation charge. A proof body cannot show a statement to be unfaithful.

No other exposure is disclosed, and I found no sign of one. If the filed record's index page and the card's Standing paragraph mention these displays, they should state this ruling.

## Mathematical spot-check

I read `statement_field.txt`, `Statement.lean` (whole), the `Proof.lean` header and declaration lines, `Core.lean`, `Core/Maps.lean`, the manifest excerpt, `lean-toolchain` and the Mathlib entry of `lake-manifest.json`. I then elaborated my own probe, `grade_scratch/grade_probe.lean`, with `cd lean && lake env lean <file>` at the frozen checkout. It elaborated with no errors and only `Set.mem_setOf_eq` deprecation warnings.

**Declaration type and axioms.**

- `#check @Collatz.L12.claim` gives `L12.claim : L12.statement`.
- A `CoreM` check on the environment shows that `claim` is a `thmInfo` whose type is syntactically the constant `.const Collatz.L12.statement []`, and `== .const ``Collatz.L12.statement []` returns `true`.
- `#print axioms Collatz.L12.claim` gives `[propext, Classical.choice, Quot.sound]`. There is no `sorry`, no custom axiom and no compiler axiom, which matches the manifest's `axioms` and `compiler: []`.
- `#print` of `statement`, `preimages`, `preimageSets`, `branching`, `residueTransition` and `collatzC` reproduces the extraction text exactly. This includes the parse `(m - 1) / 3 % 6 = ((m - 1) / 3) % 6`.

**Riskiest clauses, re-mapped independently.**

1. **Preimage set and the convention on Z_{>=1}.** I defined my own integer map `Cg n = if n % 2 = 0 then n/2 else 3n+1` on ℤ and `Pg m = {n : ℤ | 1 ≤ n ∧ Cg n = m}`.
   - I proved `∀ m ≥ 1, (↑) '' L12.preimages m = Pg m`.
   - I proved `(Pg m).ncard = (L12.preimages m).ncard`, using the injectivity of the cast.

   So the ℕ rendering, its set equalities and its cardinalities are exactly those of the prose's integer objects.

   I also proved that for m ≥ 1 the guard `1 ≤ n` is redundant (`preimages m = {n | collatzC n = m}`). The guard matters only at the junk value `collatzC 0 = 0`, and `0 ∉ preimages 0` holds. So no junk element enters any quantified case.
2. **"(m−1)/3 is an integer".** For m % 6 = 4 I proved `(((m-1)/3 : ℕ) : ℚ) = ((m:ℚ) - 1)/3`. The ℕ subtraction and floor division therefore denote the prose's rational quotient. The conjunct `3 * ((m - 1) / 3) + 1 = m` asserts exactness rather than assuming it. `Odd`, `1 ≤` and `≠ 2 * m` render "odd positive … distinct from 2m".
3. **Clause (A) and `ncard` junk.** `ncard = 1 ∨ ncard = 2` cannot be satisfied by the value 0 that `ncard` takes on an infinite set, so it carries finiteness, as the prose's "exactly one or exactly two" does.
   - "Branching … exactly at m ≡ 4 (mod 6)" is `ncard = 2 ↔ m % 6 = 4`.
   - "Never branch" is `ncard = 1`, which equals "not 2" given the first conjunct. It quantifies over every m ≥ 1 with m odd or 3 ∣ m, which reads "odd nodes and multiples of 3" correctly.
   - "Such nodes are even and ≡ 1 (mod 3)" is rendered directly.
4. **The "backward C-tree" reading (the reviewer's strongest attack).** I agree with the reviewer. The sentence opens "Consequently", deriving (A) from the preimage sets, and (A) itself counts preimages. A pruned-tree reading that drops 4's preimage 1 would make the prose's own (A) false at m = 4, since `preimages 4 = {8, 1}` is extracted from `claim`. The two-preimage reading is therefore the only one under which the prose is coherent, and `Statement.lean` discloses it. This is not a fidelity defect.
5. **Clause (B).** The three implications give the explicit table. I re-proved the coverage disjunction `m % 6 = 4 → m % 18 ∈ {4, 10, 16}` by `omega`, so it is an unconditional fact and adds no content. Together they render "determined by m mod 18", and they do so exactly as the prose's own "m ≡ 4, 10, 16 give n ≡ 1, 3, 5" spells it out.

**Non-vacuity.** I instantiated `claim` to extract `preimages 4 = {8, 1}`, `preimages 6 = {12}`, `(preimages 10).ncard = 2` and `(preimages 9).ncard = 1`. Every antecedent is inhabited, and the conclusions are the substantive ones.

**Reverse direction.** Every conjunct of the unfolded `statement` traces to a prose clause. The only non-literal conjunct is the (B) coverage disjunction, which is a theorem as shown above. There is no added hypothesis, no dropped clause and no change of quantifier.

I found no defect. The reviewer's verdict is correct.

## Tier assertion and conditions

I assert **tier 2** for claim L12, `Collatz.L12.claim`, as of the frozen commit of 2026-11-04T22:23:03Z. The assertion rests on these conditions and is in force only while all of them hold:

1. **Clean-checkout Lean gate.** A non-author clean-checkout Lean gate (`lean/scripts/gate.sh`: build, axiom audit, self-test stamp validation) of the frozen commit passes. Its run is dated and cited on the card. Its axiom report shows only `propext`, `Classical.choice` and `Quot.sound` for `Collatz.L12.claim`, with no compiler axioms, so the card records no `assumes: compiler`. If the gate fails, or reports any other axiom, this assertion is not in force.
2. **Citation.** The card cites the review report and this grade by role, model, date and path:
   - the reviewer: fresh-context reviewer, Claude Opus 5.5, 2026-11-04 (UTC);
   - the grader: fresh-context grader, Claude Opus 5.5, 2026-11-04 (UTC);
   - each record at its filed repository path, preserved together with the reviewer's assignment.

   The card spells the verdict **refutation-failed** in full.
3. **Standing prose.** The card's standing prose, which was outside the review's read set and mine, is reconciled in the same change. The integrator checks under "Verifier quotations are claims" that every sentence characterizing this review or grade matches the filed report and this grade.
4. **Statement field and binding.** The card's statement field and everything the statement's meaning reaches stay as frozen: `Statement.lean`'s definitions, `Collatz.collatzC` in Core, and the manifest row except `module`. Any change to their meaning ends coverage until the claim is re-graded. This includes rewording "branching in the backward C-tree" toward a tree-rooted reading. Later changes to the build inputs carry forward only under the carry-forward rule of `docs/verification.md` "Exact subjects and durable evidence".
5. **Exposure disclosure.** If the filed record mentions the subject-material displays disclosed in the report, its index page and the card's Standing paragraph state the materiality ruling above (immaterial).

## Grader independence facts

- Role: fresh-context grader. Model: Claude Opus 5.5. I am distinct from the claim's author and from the reviewer, and I received only the grade assignment.
- Read set:
  - the reviewer's assignment and report;
  - from the frozen extraction: `statement_field.txt`, `Statement.lean` (whole), `Proof.lean` (header, declaration lines, and the `claim` signature), `Core.lean`, `Core/Maps.lean`, `Manifest_excerpt.json`, `lean-toolchain`, the Mathlib entry of `lake-manifest.json`, `docs/verification.md` (Independence and the assignment, Report contract, Grading and claim standing, Audit checklist, Collatz-specific) and `docs/anatomy_Tiers.md`.
  - I did not read the other Core modules (`Orbits`, `ParityVec`, `CycleEquation`). The statement does not reach them, as `#print` confirmed.
- Not read: the card body, `_proof.md`, `evidence/`, the reviewer's scratch probes, other folders under the commission, other reviews or grades, git history and the web. No language-server tool was used.
- My spot-check is my own probe, kept in the grader's scratch folder and elaborated with `lake env lean` against the frozen checkout. I wrote nothing inside that checkout, ran no `lake build` and no git command, and no excluded material reached my context.
- Examination date: 2026-11-04 (UTC).
