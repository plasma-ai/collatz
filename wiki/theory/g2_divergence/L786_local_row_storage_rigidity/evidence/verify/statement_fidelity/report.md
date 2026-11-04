---
name: theory/g2_divergence/L786_local_row_storage_rigidity/evidence/verify/statement_fidelity/report
title: "Fidelity audit: `Collatz.L786.claim` against claim L786"
desc: "Whole-statement fidelity audit of `Collatz.L786.claim` against the L786 statement field as of 2026-11-04T22:23:03Z, by a fresh-context reviewer (Claude Opus 5.5): clause-by-clause mapping in both directions, strengthening and weakening, junk-value and vacuity probes, the declaration type and axiom set, auxiliary-definition narrowing, with the definition section the field cites disclosed as unread; verdict refutation-failed."
tags: []
sources: []
created: 2026-11-04T23:07:08Z
updated: 2026-11-04T23:07:08Z
---

# Fidelity audit: `Collatz.L786.claim` against claim L786

***

## Subject

- **Reviewer:** fresh-context reviewer, model Claude Opus 5.5, charged to refute.
  - I did not write claim L786, its Lean statement, its proof or any file I read.
  - I received only the assignment.
- **Frozen subject:** the repository paths below as they stood at the commit of 2026-11-04T22:23:03Z, read from the frozen extraction the commissioner supplied:
  - `wiki/theory/g2_divergence/L786_local_row_storage_rigidity/_index.md`, `statement:` field only (extraction `subject/statement_field.txt`)
  - `lean/Collatz/G2Divergence/L786_LocalRowStorageRigidity/Statement.lean` (whole)
  - `lean/Collatz/G2Divergence/L786_LocalRowStorageRigidity/Proof.lean` (header comment, declaration names and signatures, and the `claim` declaration)
  - `lean/Collatz/Core.lean` and `lean/Collatz/Core/{Maps,Orbits,ParityVec,CycleEquation}.lean`
  - `lean/Manifest.json` (the claim's row, as an excerpt), `lean/lean-toolchain`, `lean/lake-manifest.json`
  - `docs/verification.md` (whole) and `docs/anatomy.md` "Tiers"
- **Examination date:** 2026-11-04 (UTC).
- **Lean identity:**
  - Toolchain `leanprover/lean4:v4.34.1`.
  - Mathlib is pinned by `lean/lake-manifest.json`; the revision is not copied here.
  - Declarations: `Collatz.L786.statement` (role statement) and `Collatz.L786.claim` (role claim).
  - Module `Collatz.G2Divergence.L786_LocalRowStorageRigidity.Statement`; manifest `depends: []`, `compiler: []`.
- **Scope and convention:** the shortcut map `T` (`collatzT`), as the tag `[map: shortcut T]` states.
- **Independent checks:**
  - Scratch file `scratch/Probe.lean`, elaborated with `cd lean && lake env lean <path>/scratch/Probe.lean` at the frozen checkout.
  - It is scratch only and claims no durable evidence.

## Paths read, with depth

- `statement_field.txt`: whole.
- `Statement.lean`: whole.
- `Proof.lean`:
  - lines 1-60 (header and the first definitions);
  - a grep of top-level declarations and of `sorry|axiom|notation|macro|syntax|elab|implemented_by|extern|unsafe|opaque|set_option|@[|attribute|instance`;
  - the `RowData` structure (about lines 784-794);
  - lines 1580-1590: the `claim` declaration and the first four lines of its proof body, which came with the declaration.
- `Core.lean` and `Core/*.lean`: whole.
- `Manifest_excerpt.json` and `lean-toolchain`: whole. `lake-manifest.json`: package names and revisions.
- `verification.md` and `anatomy_Tiers.md`: whole.

## Not read

- The card body (Significance, Proof, Standing, Roadmap, How to verify).
- `_proof.md`.
- `evidence/`, including `evidence/verify/`.
- Research pages, the ledger and standing views, other reviews and grades.
- Git history.
- Other folders of the commission.
- The web.

No language-server tool was used. I did not run `lake build` and edited nothing in the Lean checkout.

## Independence

- I had a fresh context and only the assignment.
- What I read is the frozen text of the paths listed above.
- No excluded material reached me. The only proof-body text I saw is the four opening lines of `claim`'s proof, disclosed here for completeness.
- There was no excluded communication or search exposure.

## (a) Restatement

**Map.** `T(n) = n/2` for even `n` and `(3n+1)/2` for odd `n`.

**Row data.**

- `b_j(z)` is the binary digit of `z` at integer index `j`, and is 0 for `j < 0`.
- `h(z) = floor(log2 z) + 1`.
- For odd `z`, `c_j(z)` is the carry into position `j` of `z + 2z + 1`: `c_0 = 1` and `c_{j+1} = floor((b_j + b_{j-1} + c_j)/2)`.
- Carries are 0 for even `z` and for `j < 0`.

**Cells and patterns.**

- Take `y = T x`. The cell at column `j` records `b_j(x)`, `b_j(y)`, `c_j(x)` and `c_j(y)`. It also records whether `j = 0`, `j = h(x)` and `j = h(y)`.
- For a radius `r`, the pattern `P_i(x)` is the pair of parities of `x` and `y` together with the cells `j = i-r, …, i+r`.
- `a` and `b` are arbitrary real functions on the finite pattern alphabet.
- `E(x) = Σ_{i=0}^{h(x)+r+3} (a(P_i(x)) + i·b(P_i(x)))`.

**Claim.** For every `r`, `a` and `b`, suppose there exist `X ≥ 1` and real `D, B, C ≥ 0` such that:

- (i) `E(x) ≥ -D` for all integers `x ≥ X`; and
- (ii) for every `M ≥ 1` and every positive `x` with `T^j(x) ≥ X` for `0 ≤ j ≤ M`, `E(T^M x) ≤ E(x) + B + C·Σ_{0≤j<M, T^j x odd} 1/T^j(x)`.

Then there is a `K` with `|E(x)| ≤ K` for all positive integers `x`.

**Quantifier order.** The radius and the coefficients come first. The constants are existential in the hypothesis, so they are fixed before `x` and `M`. `K` may depend on `r`, `a`, `b` and the constants. Nothing is asserted about pd events or about divergence-only or history-dependent energies.

## Attacks run

### 1. Declaration type and axioms

- `#check @Collatz.L786.claim` prints `claim : statement`, and `example : Collatz.L786.statement := Collatz.L786.claim` elaborates.
- The source line is `theorem claim : statement := by`, inside the file's single `namespace Collatz.L786`.
- The grep found no nested namespace and no notation, macro, `set_option`, attribute or instance that could rebind `statement`.
- `#print axioms Collatz.L786.claim` gives `[propext, Classical.choice, Quot.sound]`, which matches the manifest.
- `#print Collatz.L786.statement` matches the manifest's `pretty` text.

### 2. Clause by clause, prose to Lean

- **Shortcut map:** `collatzT` is `if n % 2 = 0 then n / 2 else (3 * n + 1) / 2`.
- **Bits:** `bit z j = if 0 ≤ j then z.testBit j.toNat else false`, applied to `x` and to `collatzT x`.
- **Addition carries, even row zero:** `carry z j = if z % 2 = 1 ∧ 0 ≤ j then decide (carryNat z j.toNat = 1) else false`, applied to both rows. An `#eval` over every odd `x < 4096` at every `i < h x + 4` shows:
  - `b_i ⊕ b_{i-1} ⊕ c_i` equals bit `i` of `3x+1`, so these are the carries of `x + 2x + 1`;
  - `carryNat` only takes the values 0 and 1, so the `= 1` cast loses nothing;
  - carries vanish from index `h x + 2` on;
  - even rows have all carries false.

  The alternative split `x + (2x+1)` differs only in `c_0`. That value is constant on odd rows either way, so the class of energies is the same.

- **Two parities:** `decide (x % 2 = 1)` and `decide (collatzT x % 2 = 1)`.
- **Genuine bottom/top markers:** `decide (j = 0)`, `decide (j = ↑(h x))` and `decide (j = ↑(h (collatzT x)))`. An `#eval` for `0 < x < 200` confirms that bit `h x - 1` is the top 1 and bit `h x` is 0.
- **Finite-radius window:** the window is `fun k => cell x (↑i + ↑↑k - ↑r)` with `k : Fin (2 * r + 1)`. An `rfl` check confirms the cast goes `Fin → ℕ → ℤ`, so the window is exactly `[i-r, i+r]`; the endpoints `k = 0` and `k = 2r` were spot-checked.
- **Coefficients and column range:** `∑ i ∈ Finset.range (h x + r + 4), (a (colPattern r x i) + (i : ℝ) * b (colPattern r x i))`, which is the inclusive range `0..h(x)+r+3` (confirmed by `rfl`).
- **Binary length:** `h z = Nat.log 2 z + 1`; `#eval` gives `h 1..9 = 1,2,2,3,3,3,3,4,4`.
- **No history or globally computed labels:** `colPattern` reads only `x` and `collatzT x`.
- **Constants:**
  - `LowerBounded` has `1 ≤ X ∧ 0 ≤ D ∧ ∀ x : ℕ, X ≤ x → -D ≤ energy r a b x`.
  - `AlmostDecrease` has `0 ≤ B ∧ 0 ≤ C ∧ ∀ M, 1 ≤ M → ∀ x, 0 < x → (∀ j, j ≤ M → X ≤ collatzT^[j] x) → energy (collatzT^[M] x) ≤ energy x + B + C * ∑ j ∈ (range M).filter (fun j => collatzT^[j] x % 2 = 1), 1 / (collatzT^[j] x : ℝ)`.
- **Conclusion:** `∃ K : ℝ, ∀ x : ℕ, 0 < x → |energy r a b x| ≤ K`.
- **Quantifier order:** `∀ r a b, (∃ X D B C, …) → ∃ K, ∀ x, …`, so every constant is bound outside `x` and `M`.
- **pd disclaimer:** it asserts nothing, and Lean asserts nothing more.

### 3. Lean to prose

Every conjunct of `bit`, `h`, `carryNat`, `carry`, `cell`, `colPattern`, `energy`, `LowerBounded` and `AlmostDecrease` traces back to a phrase in the field. The extra `0 < x` in `AlmostDecrease` is implied by `X ≤ x_0` together with `1 ≤ X`.

### 4. Strengthening and weakening

- The coefficients range over arbitrary real functions on `Pattern r`. Patterns that never occur never enter `E`, so this neither enlarges nor shrinks the class of energies.
- The conclusion covers all positive `x`, as the prose does.
- `K` comes after the constants, which is what "uniformly bounded" means here.
- No clause is weakened or strengthened.

### 5. Junk values

- `h 0` and `T 0` would be junk values, but `x = 0` is excluded everywhere: by `0 < x` in the conclusion, and by `X ≤ x` with `X ≥ 1` in the hypotheses.
- `1/x_j` is only applied when `x_j ≥ 1`.
- `j.toNat` is only applied under `0 ≤ j`.
- The window arithmetic is in ℤ, so there is no truncated natural subtraction.
- No `sInf`, `sSup` or `ncard` appears.

### 6. Vacuity

- **The hypothesis can be met:** `a = b = 0` with `X = 1` and `D = B = C = 0`. This is proved in the scratch file.
- **The orbit condition can be met for every `X` and `M`:** take `x = 2^M X`, whose orbit is `2^{M-j} X ≥ X`. The scratch Lean example for this failed only because I used a wrong lemma name; the arithmetic is immediate.
- **The conclusion is not trivial:** `a ≡ 1, b ≡ 0` gives `E = h(x) + r + 4`, which is unbounded. The theorem therefore has to exclude it, and its almost-decrease condition does fail along the orbit of `2^k - 1`.

### 7. Auxiliary definitions

- `carry` is not constant: `cell 7 2 = (true, false, true, true, false, false, false)`.
- The second row's carries use that row's own parity.
- The markers come from `h` of the actual rows.
- The window is exact, with no wrap-around or truncation.

## Findings

I found no defect.

The only point the subject cannot decide is the field's phrase "as defined in the proof". It leaves three conventions to `_proof.md`, which I did not read:

- the window shape;
- the carry index convention;
- the top-marker index (`h` or `h-1`).

Every convention the field itself states is rendered exactly. Lean's choices are the field's literal reading: bits and carries of both rows, markers at `0`, `h(x)` and `h(y)`, and a symmetric radius-`r` window.

## (b) Checklist verdicts

### Canonical failure modes

- **"Almost all" upgraded to "all":** not present. Both prose and Lean quantify over all positive integers, and no density notion occurs.
- **Induction that presupposes termination:** not present. The only recursion, `carryNat`, is structural on the index.
- **Probabilistic or averaging heuristics presented as proofs:** not applicable. The subject is a kernel-checked statement with no probabilistic content.
- **Circular use of a statement equivalent to the claim:** not present. The only imports are Core and Mathlib, and the hypotheses (a lower bound and an almost-decrease law) do not restate the conclusion (a two-sided bound).
- **Exceptional sets dropped from density arguments:** not applicable, since there is no density argument. The finite set `x < X` is covered by the conclusion.
- **Finite verification cited as more than base-case coverage:** not present. The statement is general and warranted by the kernel. My `#eval` checks test definitions only.
- **Relaxed or averaged system standing in for the actual objects:** not present. `E` is evaluated on actual integers along actual `collatzT` orbits.
- **2-adic conjugacy misuse (Collatz-specific):** not present. Everything is natural numbers and `collatzT` orbits.

### Named patterns

- **Model-class transport instead of entailment:** not applicable; nothing is classified.
- **Uniformity over an infinite family from finitely many instances:** not present. The statement is universal in `r`, `a` and `b`, with the constants fixed before `x` and `M`, as the prose says.
- **Extremal claims audited in the claim's own units:** not applicable; there is no extremal or sharpness sentence.
- **Consequence sentences are claim surfaces:** "Then E is uniformly bounded…" and "fixed independently of x and M" were each mapped on their own (Attacks 2 and 4). The pd sentence is a non-assertion.
- **Carry hypotheses actually used by a quantified argument:** every prose hypothesis is present in Lean; none is dropped.
- **A composition inherits its unproved premises:** not applicable. `depends: []` and the axiom set is the standard three.
- **Reproducibility notes are claims:** not applicable; the field has no rerun line. My own rerun instruction is under Subject.
- **Verifier quotations are claims:** not applicable; card standing text is outside the reviewer's subject.
- **Verdict words spelled in full:** complied with.
- **Certified-bracket functions fail loudly:** not applicable; there is no numeric bracketing routine.
- **A harness leg with no failing input is decoration:** not applicable to the subject. My carry check (`sumOK`) would fail under an off-by-one carry convention, so it can fail.
- **A gate that reads caches instead of re-running:** not applicable. The type and axioms were elaborated afresh against the built tree.

## (c) Weakest steps

1. **The pattern definition is delegated to the proof.**
   - The field itself fixes the observation types, the even-row carry rule, the coefficient form `a(P) + i·b(P)`, the column range and `h`.
   - Lean renders all of these exactly.
   - The window shape and the carry and marker indices follow the literal reading, but I could not check them against `_proof.md`.
2. **Second-row carries.** `c_j(T x)` belongs to the step `T x → T(T x)`, so it is not local to the two rows.
   - "Addition carries of x and T(x)" grammatically covers both rows, and the Lean rendering notes say so.
   - If the intended reading were only the carries of `x → T x`, Lean's alphabet would be finer and its hypothesis class larger. Lean would then be strictly stronger than the prose, so it would still imply the prose rather than weaken it.
3. **The top columns.** `range (h x + r + 4)` is exactly the stated inclusive range.
   - Since carries vanish from `h(x) + 2` and `h(y) ≤ h(x) + 1`, the top windows read genuine zero cells.
   - No junk enters there.

## (d) Strongest attack

**Target:** the carry and window conventions. Any of these would change the class of energies by terms affine in `h(x)`, and with it the claim's truth:

- an off-by-one in the carry index (carry into versus out of position `j`);
- the wrong row or the wrong parity for a carry;
- a `Fin`-to-`ℤ` cast that does not go through `ℕ`;
- a truncated sum range.

**Why it failed:**

- `rfl` fixes the window to `[i-r, i+r]` through `Fin → ℕ → ℤ`.
- The exhaustive check over odd `x < 4096` confirms the carries of `x + 2x + 1` at every column the energy reads.
- Even rows have zero carries, and each row uses its own parity.
- The sum range is exact.

**Secondary attack:** I also looked for vacuity — an antecedent or orbit condition that cannot be met. It failed, as Attack 6 shows.

## (e) Dependencies

There are no consumed claims:

- The manifest has `depends: []`, and the assignment lists none.
- The module imports only `Collatz.Core` and Mathlib.

The Core vocabulary it uses is well defined. The axioms are propext, Classical.choice and Quot.sound, with no compiler axioms.

## Verdict

**refutation-failed**

## Limitations

- **The delegation to the proof is unresolved.** A grader who wants it settled needs a reader of `_proof.md`.
- **Proof bodies were not audited**, as charged. The kernel and `#print axioms` stand for them.
- **The `#eval` checks are finite sanity checks of the definitions**, not of the theorem.
- **One scratch example failed** because I used a wrong lemma name; the fact is argued directly in Attack 6.
- **I could not rerun the corrected file**, because the scratch volume ran out of space.

## Independence facts

- Fresh-context reviewer, model Claude Opus 5.5.
- Not an author or collaborator of the subject.
- Read only the frozen extraction listed under "Paths read".
- No excluded material, communication or search exposure.
- The subject was read exactly as extracted.
