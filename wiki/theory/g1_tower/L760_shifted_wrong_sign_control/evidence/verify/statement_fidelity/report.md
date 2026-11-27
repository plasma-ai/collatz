---
name: theory/g1_tower/L760_shifted_wrong_sign_control/evidence/verify/statement_fidelity/report
title: "Fidelity audit of `Collatz.L760.claim` against claim L760"
desc: "Whole-statement fidelity audit of `Collatz.L760.claim` against the L760 statement field as of 2026-11-04T22:23:03Z, by a fresh-context reviewer (Claude Opus 5.5): clause-by-clause mapping of the eleven conjuncts in both directions, the divisibility, coprimality and 3-adic conventions, junk values of xi and `padicValRat`, the declaration type and axiom set, with the closing disclaimer read as unrendered; verdict refutation-failed."
tags: []
sources: []
created: 2026-11-04T23:07:08Z
updated: 2026-11-04T23:07:08Z
---

# Fidelity audit of `Collatz.L760.claim` against claim L760

***

## Subject

- **Reviewer:** fresh-context reviewer, model Claude Opus 5.5, charged to refute. It did not author claim L760, its Lean files or any file it read, and it received only the assignment.
- **Frozen subject:** the paths below, read from the supplied extraction. They stand as at the commit of 2026-11-04T22:23:03Z.
  - The `statement:` field of `wiki/theory/g1_tower/L760_shifted_wrong_sign_control/_index.md`.
  - `lean/Collatz/G1Tower/L760_ShiftedWrongSignControl/Statement.lean`.
  - `lean/Collatz/G1Tower/L760_ShiftedWrongSignControl/Proof.lean`: header, declaration names and the type of `claim`.
  - `lean/Collatz/Core.lean` and `lean/Collatz/Core/*.lean`.
  - The L760 row of `lean/Manifest.json`, plus `lean/lean-toolchain` and `lean/lake-manifest.json`.
  - `docs/verification.md` and `docs/anatomy.md` "Tiers".
- **Lean identity:**
  - Toolchain `leanprover/lean4:v4.34.1`; Mathlib as pinned in `lean/lake-manifest.json`.
  - Declarations: `Collatz.L760.statement` (statement) and `Collatz.L760.claim` (claim).
  - Manifest row: axioms [propext, Classical.choice, Quot.sound], `compiler: []`, `depends: []`.
- **Scope:** whole-statement fidelity only; proof bodies are not the subject.
- **Probes:** scratch file `scratch/probe.lean`, run with `lake env lean` against the built checkout. These are scratch probes only and nothing needs to be kept as evidence.

## Paths read, with depth

- `statement_field.txt`: whole.
- `Statement.lean`: whole.
- `Proof.lean`:
  - header comment (lines 1–31);
  - the definitions `negp`, `j`, `Np`, `congNum`;
  - the theorem-name list;
  - the `claim` declaration and its opening lines.
  - Proof bodies were not studied.
- `Core.lean`: whole. `Core/*.lean`: definition names only.
- `Manifest_excerpt.json` and `lean-toolchain`: whole. `lake-manifest.json`: the Mathlib entry.
- `verification.md` and `anatomy_Tiers.md`: whole.

## Not read

- The card body (Significance, Proof, Standing, Roadmap, How to verify).
- `_proof.md` and `evidence/` (including `evidence/verify/`).
- Research pages, ledger and standing views, other reviews and grades.
- Git history, the other fidelity folders, the web.
- No language-server tools were used.

## Independence

- Fresh context; only the assignment was received.
- Only the frozen extraction and scratch `lake env lean` runs were used. The extraction stayed unchanged.
- No excluded material, communication or search exposure reached the reviewer.
- The "Rendering notes" in the `Statement.lean` header are part of the subject. Each one was checked against the Lean text rather than accepted.

## (a) Restatement

**Setup.** Everything is concrete:

- d = 1990028 and a = 3154117, as naturals.
- D = 3^d, x = 2^a, and q = x/D as a rational.
- g = a − d and N = D − 2^d, both naturals. Neither subtraction truncates, since a > d and 2^d < 3^d.
- P, Q and H are the stated integer polynomials, of degrees 4, 5 and 8.

**The claim asserts all of the following:**

1. a = ⌊d·log₂3⌋ − 2, as integers, with log₂3 the real logarithm.
2. 1/8 < q < 1/4 in ℚ.
3. z^9 divides QH − P.
4. P and Q have no common nonconstant factor, i.e. they are coprime over ℚ.
5. P(q) < 0 < Q(q).
6. xi := −(N/D)·P(q)/Q(q) satisfies:
   - xi > 0;
   - v₃(xi) = 0;
   - 2^g·xi + 1 ∈ 3^d·Z_(3), meaning it is 0 or has v₃ ≥ d.
7. The lowest-terms denominator of xi is greater than 1.

**The two closing sentences** are a consequence and a disclaimer:

- "Wrong sign need not be accompanied by failure of the congruence" is an existential consequence, witnessed by items 5 and 6.
- "Not an integer realizer" is item 7.
- "Or a counterexample at the required logarithmic-window contact scale" has no definition in the field.

## Attacks run

**Mapping from field to Lean.**

| Field clause | Lean rendering |
|---|---|
| Constants d, a, D, x, q, g, N | `def`s with the stated values; `q : ℚ := (x : ℚ) / D` |
| P, Q, H | `ℤ[X]` polynomials with the same coefficients term by term (read from source; `simp` probes confirmed Q and H) |
| a = ⌊d log₂3⌋ − 2 | `(a : ℤ) = ⌊(d : ℝ) * Real.logb 2 3⌋ - 2`; `#print Real.logb` gives `Real.log x / Real.log b` |
| 1/8 < q < 1/4 | `(1 / 8 : ℚ) < q ∧ q < 1 / 4` |
| z^9 divides QH − P | `X ^ 9 ∣ Q * H - P` in `ℤ[X]` |
| P, Q coprime | `IsCoprime (P.map (Int.castRingHom ℚ)) (Q.map (Int.castRingHom ℚ))` |
| P(q) < 0 < Q(q) | `aeval q P < 0 ∧ 0 < aeval q Q`; a probe confirmed `aeval q p = eval q (p.map (Int.castRingHom ℚ))` |
| Definition of xi | `xi := -((N : ℚ) / D) * (aeval q P / aeval q Q)` |
| xi > 0, unit at 3 | `0 < xi`, `padicValRat 3 xi = 0` |
| 2^g·xi + 1 ≡ 0 mod 3^d in Z_(3) | `ZeroModThreePow d ((2 : ℚ) ^ g * xi + 1)`, where `ZeroModThreePow k r := r = 0 ∨ (k : ℤ) ≤ padicValRat 3 r` |
| Reduced denominator > 1 | `1 < xi.den` |

**Mapping from Lean to field.**

- `#print statement` shows exactly eleven conjuncts. There are no hypotheses or binders, and no conjunct lacks a field clause.
- The manifest's `pretty` form fully qualifies every constant, so no name is shadowed.

**Strengthening and weakening.**

- **Divisibility:** `X^9` is monic, so divisibility in ℤ[X] is the same as divisibility in ℚ[X]. The field says "divisible by", not "of exact order 9".
- **Coprimality:**
  - Over a field, `IsCoprime` is equivalent to having a unit gcd. A probe showing `¬ IsCoprime X X` confirms the predicate is not trivial.
  - P(0) = Q(0) = 1, so both are primitive and the ℤ[X] gcd sense coincides with the ℚ sense.
  - The stronger integral-Bezout reading is not the standard meaning of "coprime polynomials".
- **xi:** −(N/D)·P(q)/Q(q) is equal in a field to −(N/D)·(P(q)/Q(q)).
- **Unit at 3:** v₃ = 0 together with xi ≠ 0 means a 3-adic unit, and xi ≠ 0 comes from `0 < xi`.
- **Congruence:** r ∈ 3^d·Z_(3) is equivalent to r = 0 or v₃(r) ≥ d. Probes on both sides elaborated:
  - `ZeroModThreePow 2 9` holds; `¬ ZeroModThreePow 3 9` holds.
  - `ZeroModThreePow 2 (9/2)` holds, so a 2-power denominator is allowed.
  - `¬ ZeroModThreePow 1 (1/3)` and `¬ ZeroModThreePow 1 1` hold, so a 3-power denominator is excluded.
- **Exponent:** `(2 : ℚ) ^ g` with `g + d = a` checked by `decide`.
- **Denominator:** `Rat.den` is the lowest-terms denominator; the probe `(6/4 : ℚ).den = 2` passed.

**Junk-value and vacuity probes.**

- **Natural subtraction:** `d < a` and `g + d = a` checked; 2^d < 3^d is immediate.
- **Division in xi:** if Q(q) were 0, xi would be the junk value 0. The statement excludes this itself, because it asserts `0 < aeval q Q` and `0 < xi`.
- **p-adic valuation:** `padicValRat 3 0 = 0` (probe passed), which would make "unit at 3" vacuous at xi = 0. That case is excluded by `0 < xi`.
- **The `r = 0` disjunct** of `ZeroModThreePow` is genuine, since 0 lies in 3^d·Z_(3).
- **No antecedent,** so nothing can be vacuous or unsatisfiable.

**Declaration type and axioms.**

- `#check @Collatz.L760.claim` returns `claim : statement`.
- A metaprogram confirmed the stored type is the constant `Collatz.L760.statement` (`isConst statement: true`).
- `#print axioms Collatz.L760.claim` returns [propext, Classical.choice, Quot.sound]. The proof uses `decide +kernel`, not `native_decide`.

**Auxiliary definitions.**

- `ZeroModThreePow` is the only auxiliary predicate, and it was audited above.
- P's coefficients were read from source. A combined `simp`/`natDegree` probe for P failed only on its own `natDegree` subgoal tactic.
- `Statement.lean` imports only `Mathlib`, not `Collatz.Core` as the assignment states. This is harmless, since no Core vocabulary is used.

**Consequence sentences.**

- The "Thus …" sentence is an existential that the rendered conjuncts (P(q) < 0 < Q(q) and the congruence) already entail.
- "Not an integer realizer" is the conjunct `1 < xi.den`.

## Findings

There is no fidelity defect. Three points are disclosed:

1. **Unrendered disclaimer.** The clause "or a counterexample at the required logarithmic-window contact scale" is not rendered. The field defines neither the scale nor "counterexample" for this setting, so there is no proposition to formalize. The clause limits the claim rather than asserting anything. Reading it as mathematical content would need the card body's definition, which is excluded.
2. **Which polynomials are coprime.** "The polynomials are coprime" is read as P and Q, which is natural in context: P/Q is the approximant fixed by the contact condition. Whether H is coprime to P or Q was not checked, because the disk filled before that check could run.
3. **Import discrepancy.** The assignment says the statement imports `Collatz.Core`; it imports only Mathlib.

## (b) Checklist verdicts

- **"Almost all" upgraded to "all":** not applicable; the subject is a single instance.
- **Induction that presupposes termination:** not applicable; there is no induction.
- **Probabilistic or averaging heuristics:** not applicable; every clause is exact.
- **Circular use:** pass; there are no hypotheses and no consumed claims.
- **Exceptional sets dropped from density arguments:** not applicable; there is no density argument.
- **Finite verification overreach:** pass; this is one instance, and the statement disclaims more.
- **Relaxed or averaged system standing in for actual objects:** not applicable.
- **2-adic conjugacy misuse (Collatz-specific):** not applicable; there is no 2-adic or shift-map transport.
- **Model-class transport:** not applicable.
- **Uniformity from finitely many instances:** pass; no uniformity is claimed.
- **Extremal claims in the claim's own units:** not applicable; there is no extremal sentence, and the bracket on q is stated in ℚ.
- **Consequence sentences are claim surfaces:** pass; both closing sentences were attacked separately.
- **Carry hypotheses used by a quantified argument:** not applicable.
- **A composition inherits its unproved premises:** pass; there are no premises.
- **Reproducibility notes are claims:** not applicable; the field has no rerun line, and How to verify is excluded.
- **Verifier quotations are claims:** not applicable for the reviewer, since standing text is outside the subject.
- **Verdict words spelled in full:** pass.
- **Certified-bracket functions fail loudly:** not applicable; the floor and bracket rest on exact `decide +kernel` comparisons.
- **A harness leg with no failing input:** not applicable to the statement; the reviewer's own probes were run on both sides.
- **A gate that reads caches:** pass; the axiom set and declaration type were re-elaborated fresh rather than read from the manifest.

## (c) Weakest steps

1. **The disclaimer is unrendered by necessity.** The only scale the field fixes is contact order 9. "The required logarithmic-window contact scale" is never defined in the field. A non-achievement disclaimer cannot strengthen or weaken the rendered positive content.
2. **Coprimality convention.** Over ℚ, (P, Q) = (1) holds exactly when gcd(P, Q) = 1. Primitivity, from P(0) = Q(0) = 1, makes the ℤ gcd sense equal to the ℚ sense.
3. **The Z_(3) congruence.** r ∈ 3^d·Z_(3) holds exactly when r = 0 or v₃(r) ≥ d, and v₃(r) ≥ d already forces 3-integrality. This is exactly the `ZeroModThreePow` disjunction.

## (d) Strongest attack

The strongest attack used junk values in xi:

- Q(q) = 0 would make xi = 0.
- Then `padicValRat 3 xi = 0` would hold vacuously.
- Without a positivity clause, "unit at 3" would be satisfied by junk.

It fails because the statement asserts `0 < aeval q Q` and `0 < xi`. The second-strongest attack, on the dropped disclaimer, fails for the reason in (c) 1.

## (e) Dependencies

The reading is that no claims are consumed:

- the field names no other claim;
- the manifest has `depends: []`;
- the statement imports only Mathlib.

## Verdict

**refutation-failed**

## Limitations

- Proof bodies were not audited; the kernel check and the axiom print are relied on.
- The coprimality of H with P or Q was not checked, because the scratch volume ran out of space.
- The disclaimer was judged from the field alone.
- The Mathlib revision was taken from `lake-manifest.json` and not cross-checked against the built checkout.

## Independence facts

- Fresh-context reviewer, model Claude Opus 5.5, isolated from authorship and given only the assignment.
- Read only the frozen extraction and ran scratch elaborations without changing the checkout.
- No excluded material or communication reached it.
- Examination date 2026-11-04 (UTC); subject frozen at 2026-11-04T22:23:03Z.
