---
name: theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/statement_fidelity/report
title: "Whole-statement fidelity audit: `Collatz.L12.claim` against claim L12"
desc: "Whole-statement fidelity audit of `Collatz.L12.claim` against the L12 statement field as of 2026-11-04T22:23:03Z, by a fresh-context reviewer (Claude Opus 5.5): clause-by-clause mapping in both directions, the two-preimage reading of the backward C-tree, junk values of natural subtraction, division and `ncard`, the declaration type and axiom set, an integer-image probe; verdict refutation-failed."
tags: []
sources: []
created: 2026-11-04T23:07:08Z
updated: 2026-11-04T23:07:08Z
---

# Whole-statement fidelity audit: `Collatz.L12.claim` against claim L12

***

## Subject

- **Reviewer:** fresh-context reviewer (model: Claude Opus 5.5), charged to refute. I am not the author of claim L12, its Lean statement, its proof or any file I read. I received only the assignment.
- **Frozen subject:** the repository paths below as they stood at the commit of 2026-11-04T22:23:03Z, read from the supplied frozen extraction:
  - `wiki/theory/g2_divergence/c1/L12_preimage_characterization/_index.md`, `statement:` field only (`subject/statement_field.txt`). The card has no Conventions or Scope paragraph.
  - `lean/Collatz/G2Divergence/L12_PreimageCharacterization/Statement.lean`, whole.
  - `lean/Collatz/G2Divergence/L12_PreimageCharacterization/Proof.lean`: header comment, declaration names and their types.
  - `lean/Collatz/Core.lean`, `lean/Collatz/Core/{Maps,Orbits,ParityVec,CycleEquation}.lean`.
  - `lean/Manifest.json`: the L12 row and the pretty-printer options (`subject/lean/Manifest_excerpt.json`).
  - `lean/lean-toolchain`, `lean/lake-manifest.json`.
  - `docs/verification.md` (whole) and `docs/anatomy.md` "Tiers".
- **Examination date:** 2026-11-04 (UTC).
- **Lean identity:**
  - Toolchain `leanprover/lean4:v4.34.1`.
  - Mathlib rev `d13f23b723b8a846827a245b89c10fc7d3f11612`, from `lean/lake-manifest.json`.
  - Declarations: statement `Collatz.L12.statement`, claim `Collatz.L12.claim`.
  - Module `Collatz.G2Divergence.L12_PreimageCharacterization.Statement`.
  - Manifest row: `depends: []`, `compiler: []`, axioms `propext, Classical.choice, Quot.sound`.
  - Manifest `pretty`: `Collatz.L12.preimageSets ∧ Collatz.L12.branching ∧ Collatz.L12.residueTransition`.
- **Scope and convention:**
  - The map is C, the charter map, rendered as `collatzC`.
  - Z_{>=1} is rendered as `{n : ℕ | 1 ≤ n}`.
- **Independent reasoning and code:**
  - The reasoning is the mathematical mapping below.
  - Two scratch Lean probes were elaborated against the built frozen checkout: `scratch/probe.lean` and `scratch/probe_int.lean` (in the reviewer's scratch folder).
  - Rerun with `cd lean && lake env lean <file>` at the frozen checkout.
  - Both elaborate with no errors. The only output is one deprecation warning for `Set.mem_setOf_eq`.

## Paths read, with depth

- `statement_field.txt`: whole.
- `Statement.lean`: whole (header, rendering notes, the four definitions).
- `Proof.lean`:
  - Lines 1–25 (header) and the `theorem` lines with their stated types: `mem_preimages_iff`, `preimages_eq`, `ncard_preimages`, `claim`.
  - A grep context window also showed the first tactic lines of some proofs, for example `simp only [preimages, Set.mem_ofPred_eq, collatzC]`, `split_ifs with h <;> omega` and `refine ⟨?_, ?_, ?_⟩`. Proof bodies were not otherwise read.
- `Core.lean` and all four `Core/*.lean` files: whole.
- `Manifest_excerpt.json` and `lean-toolchain`: whole. `lake-manifest.json`: the Mathlib entry.
- `verification.md` and `anatomy_Tiers.md`: whole.
- Elaboration output of `#check`, `#print` and `#print axioms` for the declarations named below.

## Not read

- The card body (Significance, Proof, Standing, Roadmap, How to verify), its front matter and tier, and `_proof.md`.
- `evidence/`, including `evidence/verify/`.
- Research pages, ledger and standing views, other reviews or grades, and git history.
- Other folders of the commission, the live repository and the web.
- The frozen checkout's files themselves. They were only elaborated through `lake env lean`.
- No language-server tool was used.

## Independence

- I have no authorship or collaboration relation to the subject. I worked only from the assignment and the frozen extraction.
- The frozen subject stayed unchanged; every read was of the extraction copies.
- No excluded material reached my context.
- Disclosure: `#print Collatz.L12.claim` printed the elaborated proof term of `claim`. That term belongs to the subject's own Proof module and is not excluded material. I did not rely on it.
- The probes wrote nothing inside the checkout, and I ran no `lake build` and no git command there.

## (a) Restatement

Let C : Z_{>=1} → Z_{>=1}, with C(n) = n/2 for even n and 3n+1 for odd n. For every integer m ≥ 1, let P(m) = {n ≥ 1 : C(n) = m}.

1. If m mod 6 ≠ 4, then P(m) = {2m}.
2. If m mod 6 = 4, then P(m) = {2m, (m−1)/3}. Here (m−1)/3 is an integer, odd, at least 1, and different from 2m.

For every m ≥ 1, the consequences are:

- (A1) |P(m)| is 1 or 2, so P(m) is finite.
- (A2) |P(m)| = 2 if and only if m ≡ 4 (mod 6).
- (A3) m ≡ 4 (mod 6) implies m is even and m ≡ 1 (mod 3).
- (A4) If m is odd or 3 divides m, then |P(m)| = 1.
- (B) If m ≡ 4 (mod 6) and n = (m−1)/3:
  - m mod 18 is one of 4, 10, 16;
  - m ≡ 4, 10, 16 (mod 18) give n ≡ 1, 3, 5 (mod 6) respectively;
  - so n mod 6 is a function of m mod 18.

"Branching in the backward C-tree" is read as "m has two C-preimages in Z_{>=1}".

## Attacks run

**1. Clause-by-clause mapping, prose to Lean.** Every clause matches:

| Prose clause | Lean rendering | Match |
| --- | --- | --- |
| C on Z_{>=1} | `collatzC n = if n % 2 = 0 then n / 2 else 3 * n + 1`, with `1 ≤ n` inside `preimages` | Yes. ℕ division is exact on even n. |
| "For every m in Z_{>=1}" | `∀ m : ℕ, 1 ≤ m →` in all three parts | Yes |
| The preimage set | `preimages m = {n : ℕ \| 1 ≤ n ∧ collatzC n = m}` | Yes. Probe: its image in ℤ equals the ℤ_{≥1} preimage set under the integer map `Cz`. |
| {2m} when m != 4 (mod 6) | `m % 6 ≠ 4 → preimages m = {2 * m}` | Yes |
| {2m, (m-1)/3} when m == 4 (mod 6) | `preimages m = {2 * m, (m - 1) / 3}` | Yes, given the exactness conjunct |
| "integer" | `3 * ((m - 1) / 3) + 1 = m` | Yes. Probe: the ℕ value cast to ℚ equals `((m:ℚ)-1)/3`. |
| "odd" | `Odd ((m - 1) / 3)` | Yes |
| "positive" | `1 ≤ (m - 1) / 3` | Yes |
| "distinct from 2m" | `(m - 1) / 3 ≠ 2 * m` | Yes |
| "exactly one or exactly two" | `ncard = 1 ∨ ncard = 2` | Yes. Either value forces finiteness, so the ncard-0 value on infinite sets cannot satisfy it. |
| "branching exactly at m == 4 (mod 6)" | `(preimages m).ncard = 2 ↔ m % 6 = 4` | Yes, under the two-preimage reading |
| "such nodes are even and == 1 (mod 3)" | `m % 6 = 4 → m % 2 = 0 ∧ m % 3 = 1` | Yes |
| "odd nodes and multiples of 3 never branch" | `m % 2 = 1 ∨ m % 3 = 0 → (preimages m).ncard = 1` | Yes. `= 1` is stronger than "not 2", but (A1) makes them equivalent. |
| (B) table | `m % 18 = 4 → (m - 1) / 3 % 6 = 1`, likewise 10 → 3 and 16 → 5 | Yes |
| (B) "determined by" | the coverage disjunction `m % 18 = 4 ∨ m % 18 = 10 ∨ m % 18 = 16` | Yes. It makes the table total. |

**2. Reverse mapping, Lean to prose.**

- Every conjunct of the unfolded `statement` traces to a prose clause.
- The only conjunct not literally in the prose is the (B) coverage disjunction. It is the totality that "determined by m mod 18" presupposes, and it is an unconditional fact that my own probe proves by `omega`. So it does not strengthen the meaning.
- No added hypothesis.

**3. Strengthening and weakening.**

- No clause is dropped: all five properties of (m−1)/3, all four (A) sub-clauses and the whole (B) table are present.
- The only antecedents are `1 ≤ m` and the prose's own case splits.
- Each part has one universal over m ≥ 1. The "odd preimage n" of (B) is the explicit term (m−1)/3, as in the prose.

**4. Junk-value and vacuity probes.** All failed to find a defect.

- `m - 1`: no truncation, since m ≥ 1.
- `(m - 1) / 3`: exactness is asserted and true.
- `collatzC 0 = 0`: excluded by `1 ≤ n` and by `1 ≤ m`. Probe: `0 ∉ preimages 0`.
- `ncard` junk: the asserted values are 1 and 2, never 0.
- Every antecedent is inhabited. The probes instantiate `claim` and extract concrete facts:
  - `preimages 4 = {8, 1}` and `preimages 1 = {2}`;
  - `(preimages 4).ncard = 2` and `(preimages 3).ncard = 1`;
  - `(22-1)/3 % 6 = 1`, `(10-1)/3 % 6 = 3` and `(16-1)/3 % 6 = 5`.
- No `sInf`, `sSup` or cast is reached.

**5. Declaration type and axiom set.**

```
#check @Collatz.L12.claim      -- claim : statement
#print axioms Collatz.L12.claim
-- 'Collatz.L12.claim' depends on axioms: [propext, Classical.choice, Quot.sound]
```

- The source reads `theorem claim : statement := by` inside `namespace Collatz.L12`.
- `example : (Collatz.L12.claim : Collatz.L12.statement) = Collatz.L12.claim := rfl` elaborates.
- This matches the manifest: no compiler axioms and no `sorry`.

**6. Auxiliary-definition narrowing.**

- The statement reaches `preimages`, `preimageSets`, `branching`, `residueTransition` and `collatzC`. `#print` on the built tree reproduces the extraction text of each.
- `probe_int.lean` proves, for every m ≥ 1, `(fun n : ℕ => (n : ℤ)) '' preimages m = {n : ℤ | 1 ≤ n ∧ Cz n = m}`, where `Cz` is C on ℤ.
- I also proved, by my own `split_ifs <;> omega`, that `(1 ≤ n ∧ collatzC n = m) ↔ (n = 2*m ∨ (m % 6 = 4 ∧ 3*n+1 = m))` for m ≥ 1.

## Findings

No defect found. The Lean statement is logically equivalent to the whole statement field.

It makes one interpretive choice: "branching in the backward C-tree" means "two preimages". Statement.lean's rendering notes disclose this. It is also the reading that the prose's own "Consequently", deriving (A) from the preimage sets, requires.

## (b) Checklist verdicts

**Canonical failure modes**

- "almost all" upgraded to "all": not applicable. The claim is universal, with no density clause.
- Induction that presupposes termination: not applicable. The claim is about one backward step and no orbit termination.
- Probabilistic or averaging heuristics: not applicable. There is no such content.
- Circular use of an equivalent statement: pass. `depends: []`, and the module imports only Mathlib and `Collatz.Core`.
- Exceptional sets dropped from density arguments: not applicable. There is no density argument, and 0 is excluded on both sides.
- Finite verification overreach: pass. The Lean statement is universal and kernel-checked. My finite probes are non-vacuity witnesses only.
- Relaxed or averaged system standing in for the actual objects: not applicable. The objects are the actual integer preimages.
- 2-adic conjugacy misuse (Collatz-specific): not applicable. No 2-adic or shift object appears.

**Named patterns**

- Model-class transport: not applicable. No axiom system or certificate class is classified.
- Uniformity over an infinite family from finitely many instances: pass. The family is m ≥ 1, and the kernel proves it uniformly with no m-dependent constant.
- Extremal claims audited in the claim's own units: not applicable. There is no extremal sentence; the cardinality classification is checked in `ncard`.
- Consequence sentences are claim surfaces: pass. (A) and (B) are separate conjuncts, each attacked separately, and neither is upgraded beyond the prose.
- Carry hypotheses actually used: pass. Only m ≥ 1 and the residue cases are used, and they are carried explicitly.
- A composition inherits its unproved premises: not applicable. No component claim is consumed.
- Reproducibility notes are claims: not applicable. The extraction has no rerun line; my own rerun instructions were executed.
- Verifier quotations are claims: not applicable. Standing text is outside the reviewer's subject; this is the grader's check.
- Verdict words spelled in full: pass.
- Certified-bracket functions fail loudly: not applicable. There is no numeric routine.
- A harness leg with no failing input: not applicable. The subject has no harness; my probe examples would fail on wrong sets or values.
- A gate that reads caches: pass. Axioms and types came from fresh elaboration in this session, and they agree with the manifest.
- Correlated samples and coverage matching (the two referenced disciplines): no statistics are involved. The declaration covers the whole statement, not a fragment.

## (c) Weakest steps

1. **"Branching in the backward C-tree" is undefined.**
   - Under the two-preimage reading, the clause is exactly `ncard = 2 ↔ m % 6 = 4`.
   - It follows from the preimage sets, because the 2-element set has distinct elements.
   - "Consequently" fixes this reading.
2. **ℕ division stands for the rational (m−1)/3.**
   - For m ≡ 4 (mod 6), m−1 ≡ 3 (mod 6), so 3 divides m−1 and floor division is exact. The exactness conjunct pins this.
   - The quotient is odd because (m−1)/3 ≡ 1 (mod 2).
   - It is positive because m ≥ 4.
   - It is less than 2m.
3. **(B) "determined by".**
   - The residues mod 18 of the class m ≡ 4 (mod 6) are exactly 4, 10 and 16.
   - Writing m = 18k + r gives n = 6k + (r−1)/3, so n mod 6 is 1, 3 or 5.
   - The Lean coverage disjunction plus the three implications is exactly this total table.

## (d) Strongest attack

The attack reads the "backward C-tree" as the tree rooted at 1 with the cycle edge removed.

- In that tree, node 4's only child is 8, since its other preimage, 1, is the root. Probe: `collatzC 1 = 4 ∧ collatzC 8 = 4`.
- So "branching exactly at m ≡ 4 (mod 6)" would differ from the Lean clause at m = 4.

It fails as a fidelity defect for three reasons:

- (i) "Consequently" derives (A) from the preimage sets.
- (ii) (A) opens by counting preimages ("exactly one or exactly two preimages").
- (iii) A tree reading would make the claim depend on the tree's connectivity, that is, on the Collatz conjecture, and nothing signals that.

The choice is disclosed in the rendering notes. The secondary attacks all failed: ncard junk, floor division, `collatzC 0`, vacuous antecedents, the declaration type and extra axioms.

## (e) Dependencies

Reading used: no consumed claims.

- The statement field cites no claim, and the card declares no `depends_on`.
- The manifest has `depends: []`.
- The statement module imports only `Mathlib.Data.Set.Card` and `Collatz.Core`.
- `collatzC` is Core vocabulary, a plain parity `if`, and is well-defined independently of any claim.

## Verdict

**refutation-failed**

## Limitations

- The judgment rests on the two-preimage reading of the undefined "backward C-tree". Under a pruned-tree reading, the prose itself would be false at m = 4, not the Lean.
- I took the built checkout to match the extraction by `#print` of every definition the statement reaches, not by comparing files.
- Proof bodies were not audited.
- The clean-checkout gate was not run; that is a separate promotion step.

## Independence facts

- Fresh-context reviewer (model: Claude Opus 5.5), isolated from authorship and from all other reviews and grades.
- Read only the frozen extraction listed above.
- No excluded material and no search exposure.
- One incidental display beyond the requested read set: the elaborated proof term from `#print Collatz.L12.claim`. It is subject material and was not relied on.
