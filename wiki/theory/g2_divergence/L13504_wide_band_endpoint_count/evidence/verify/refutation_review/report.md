---
name: theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review/report
title: "Refutation review of L13504, the endpoint count in bands of width five and eight: refutation-failed"
desc: |
  Refutation-charge whole-claim review of L13504 (the endpoint count in
  bands of width five and eight), examined 2026-11-30 by a fresh-context
  reviewer (Claude Opus 5.5), not the author. Attacks: every section
  re-derived, the published Subspace theorem's use checked hypothesis by
  hypothesis against the library's statement, the finite certificate
  recomputed on every cell by a forward recursion with residues, the
  lemmas on labels and records run on true paths, endpoints counted
  exhaustively up to Y = 2^21, and the step from equal bin sums to equal
  numerators tested at Y = 3^27. Findings: the certificate holds, and
  five points of wording outside the statement. Verdict:
  refutation-failed.
tags: []
sources: []
created: 2026-11-30T04:03:31Z
updated: 2026-11-30T04:03:31Z
---

# Refutation review of L13504, the endpoint count in bands of width five and eight: refutation-failed

***

## Subject

- **Reviewer.** A fresh-context reviewer, not the author, given only this assignment; model Claude Opus 5.5. I had no part in constructing the claim, its proof or its evidence, and I had no contact with its author.
- **Claim.** L13504, `wiki/theory/g2_divergence/L13504_wide_band_endpoint_count`. This is a single claim in its first review cycle.
- **Frozen subject.** Frozen on 2026-11-30 at 02:41:32Z, the time the text reached the main branch. Repository-relative paths:
  - `wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/_index.md`, its `statement:` field and its Statement section only;
  - `wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/_proof.md`;
  - `wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/_index.md`;
  - `wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/main.py`.

  I read these through the extraction built for the review (`subject/` beside the assignment). The handing message named a checkout at the revision of 2026-11-30 at 02:41:32Z that stands at the frozen text. I used that checkout only to rerun the frozen evidence command and as the Python interpreter for my own programs.

- **Scope and convention.** The review covers clauses (a), (b) and (c) of the `statement:` field, for both widths R = 5 and R = 8. The convention is `[map: odd-point Syracuse map]`: O(z) = (3z + 1) / 2^(v2(3z + 1)) on the odd positive integers. The claim is a theorem conditional on the finite-place rational Subspace theorem, exactly as `subject/premises/subspace_theorem.md` states it. It also consumes one exact finite computation, the certificate of section 4 of the proof page.
- **Independent reasoning.** I re-derived sections 1 to 12 of the proof page (parts (c) and (d), and "Attacks by section"). I recomputed the certificate by a route that is structurally different from the frozen program's ("Independent reproduction leg"). I also ran finite-model attacks on clause (a).
- **Code location and rerun.** There are two programs, `certificate_forward.py` and `finite_model.py`. Both are given in full below and are filed beside this report. To rerun them, run these commands from the repository root with the repository environment:

  ```
  nice -n 19 .venv/bin/python -I wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review/certificate_forward.py small
  nice -n 19 .venv/bin/python -I wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review/certificate_forward.py cert 5
  nice -n 19 .venv/bin/python -I wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review/certificate_forward.py cert 8
  nice -n 19 .venv/bin/python -I wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review/finite_model.py
  ```

  The programs read no input and write no file. On the review machine they took about 10 s, 100 s, 52 s and 25 s. I ran the same bytes with the checkout's interpreter (Python 3.14.6, numpy 2.5.3) from a scratch copy.

## Independence

- **Separation from authorship.** I did not write, edit or discuss any part of the subject. The only message I received was the handing message. It gave the assignment's path, the checkout's path and revision, the frozen evidence command, a scratch folder, and operating rules: low priority, one program at a time, and no changes outside the scratch folder. It contained no claim content and no opinion on the claim.
- **Allowed material, all read in full.** `assignment.md`, `contract.md`, `subject/statement.md`, `subject/_proof.md`, `subject/evidence/_index.md`, `subject/evidence/main.py`, `subject/evidence/harness.py` and `subject/premises/subspace_theorem.md`. A directory listing of the assignment folder showed the file `handoff_reviewer.md.txt`. As instructed, I did not open it.
- **Not opened.** No file of the checkout was opened. No other repository file, no other claim (including L13503, which the proof page names), and no other part of the library page on the Subspace theorem was read. No web search was made. No other agent was started.
- **What I ran.** I ran the frozen evidence command in the checkout, with and without `--quick`, without opening its files. I ran my own two programs under `nice -n 19`, one at a time.
- **Frozen subject unchanged.** I wrote only in my scratch folder. I changed nothing in the assignment folder or in the checkout. What I read is the extraction of the frozen paths. I could not compare the extraction with the checkout's bytes without opening the checkout. However, the frozen program's printed checks (33 in full, 31 with `--quick`) match, name for name, the checks in the extracted `main.py`.
- **Exposure.** The agent harness's standing instructions were in context. They are the organization's general coding and communication guidelines and say nothing about this claim or this corpus. No excluded communication, search result or other claim reached me.

## (a) Restatement

**Definitions.**

- For an odd z ≥ 1, put e(z) = v2(3z + 1) ≥ 1 and O(z) = (3z + 1)/2^e(z). O(z) is again odd.
- A path of length n is a sequence of n + 1 odd positive integers, each the image under O of the one before.
- Fix R ∈ {5, 8}. A band system of width R is a finite list of reals L_1 < ... < L_J with L_1 ≥ 1 and L_(j+1) ≥ 2R L_j.
- Its bands are the half-open intervals [L_j, R L_j), and U is their union. The system lies below X when R L_J ≤ X.
- A step of a path, from z_i to z_(i+1), is bad unless one band contains both values.
- Put α = log2 3, d_5 = 285/(360α) ≈ 0.499486 and d_8 = 354/(360α) ≈ 0.620413.

**Clause (a).** For each R and each η > 0 there exist reals ρ > 0, ε > 0 and Y_0, depending only on R and η, with this property. Let Y ≥ Y_0 be real and let any band system of width R be given; no relation between the band system and Y is required. Put k = ⌈(4/3) log3 Y⌉. Consider all paths of length k such that:

- all k + 1 values lie in [Y^(1−ρ), Y^(1+ρ)], and
- at most εk steps are bad.

Their last values z_k that lie in [Y, 2Y) form a set with at most Y^(d_R + η) elements.

**Clause (b).** For each R, each real σ with d_R < σ ≤ 1 and each c > 0 there exist δ > 0 and X_0, depending only on R, σ and c, with this property. Let X ≥ X_0 be real and take any band system of width R below X. If N ≥ c X^σ consecutive values of one orbit of O are pairwise distinct, then strictly more than δN of them lie outside U. Since d_5 < 1/2, σ = 1/2 is allowed for R = 5.

**Clause (c).** There is z_0 with this property. Suppose O permutes a set C of K odd positive integers as a single cycle, and C ⊂ [z, 5z) for some real z ≥ z_0. Then K ≤ z^0.4998 and K(n − Kα) < z^(−0.0004), where n = Σ over x ∈ C of v2(3x + 1).

**Conditions and qualifications.**

- No threshold is claimed to be effective, and nothing is asserted at any explicit size.
- The statement says the proof uses the finite-place rational Subspace theorem as published (two variables, places ∞, 2 and 3) and one exact finite computation.
- The claim is therefore proved conditionally on that theorem as stated in the premise file.

**Comparison with the card's Statement section.** The Statement section says the same thing. The definitions of path, band system, "below X", bad step, k, d_5 and d_8 are identical, and so are the quantifiers of (a), (b) and (c): ρ, ε and Y_0 depend on R and η only; δ and X_0 depend on R, σ and c. The section adds one gloss in (c): n is the number of points of the corresponding cycle of the shortcut map. The gloss is correct. Each odd point x of the cycle contributes one shortcut step (3x + 1)/2 followed by e(x) − 1 halvings, so it contributes e(x) points of the shortcut cycle. The two sentences about what the proof uses differ only in wording.

## (b) Checklist verdicts

### Canonical failure modes

- **"Almost all" quietly upgraded to "all": pass.** No statement or step says "almost all". Clause (b) states a positive proportion, "more than δN", and proves exactly that.
- **Induction that presupposes termination: not applicable.** The inductions (identity (2.2), the carries of Lemma 4.1, the right-to-left unit count of Lemma 8.1) run over finite index ranges fixed in advance.
- **Probabilistic or averaging heuristics presented as proofs: pass.** The averaging in clause (b) is a deterministic Markov-type count: each edge lies in at most k_max windows, so few windows can carry much variation. Lemma 9.1 is an exact Fourier and Hölder inequality. No probabilistic step occurs.
- **Circular use of a statement equivalent to the claim: pass.** No claim of the corpus is used. L13503 is named only as the origin of the method and in remarks that are not part of the claim.
- **Exceptional sets dropped from density arguments: pass.**
  - In clause (a), the marked blocks and the nine remainders are counted in Lemma 5.1 (ii) and Lemma 8.1.
  - The low-value exception of Lemma 3.2 cannot occur, because Y^(1−ρ) ≥ Z_m' for large Y.
  - In clause (b), every exceptional index appears in the final inequality: the D_0 values outside U, the values below X^(σ/2), the first k_max indices of W, and the windows that are not good.
- **Finite verification cited as more than base-case coverage: pass.** The certificate is a complete check of a finite statement. The phases are reduced to finitely many cells by a proved lemma (Lemma 3.2 with the cut argument), and I recomputed the certificate independently (F1). The repository's verified range of starts (~2^71) is not used. The evidence page says explicitly that no finite computation tests the asymptotic claim.
- **Convergence of a relaxed or averaged system standing in for the actual objects: pass.** The phase records describe the integer paths exactly. Lemma 3.2 is an exact statement with the error terms c_i handled exactly, not a limit statement.
- **2-adic conjugacy misuse (repository addition): pass.** All statements concern integer orbits. Lemma 2.2 uses the integrality of v_0 explicitly, and section 12 notes that clause (a) would fail for non-integer seeds. No statement about the 2-adic shift is transported to the integers.

### Named patterns

- **Model-class transport instead of entailment: not applicable.** No axiom system or certificate class is extended.
- **Uniformity over an infinite family asserted from finitely many instances: pass.** There are three uniformity claims.
  - The certificate is computed on 242 + 121 cells and used for every phase. This is justified by the right-continuity of every record test and the cut argument, which I checked (F1, F3).
  - Y_1(C, c) in Lemma 6.1 is uniform in P, D, M and w. This is justified because the places, the forms and the exponent are fixed, and only the solution vector varies (part (c), step 1).
  - The page states its threshold dependencies in section 1: "No threshold depends on the band system or on a path." Z_m depends on m and also on R (F8). This is harmless because R is fixed throughout.
- **Extremal claims audited in the claim's own units: pass.**
  - "The largest value for R = 5 is about 0.947 * 2^285": the exact maximum is the pinned integer, with exact ratio 0.947712... (F1).
  - "this block length gives no smaller power of 2": the maximum is at least 2^284 (F1).
  - "1/2 − d_5 is about 0.00051": the exact value is 0.000514...
- **Consequence sentences are claim surfaces: pass.** I checked each consequence sentence separately (see "Attacks by section"). Examples:
  - "So Lemma 2.2 applies to every path counted in clause (a)": true for Y > 512.
  - "So the record is constant on each cell".
  - The two consequences after Lemma 3.2.
  - "So ||D'w/P|| ≤ 4/M".
  - "So 3^(t−v) divides T".
  - "Hence the count is at most Y^(d_R + η) for large Y".
  - "An orbit of O that tends to infinity has distinct values, so clause (b) applies to it".
  - The "Other widths" remark.

  All hold.

- **Carry hypotheses actually used by a quantified argument: pass.** Every hypothesis an argument uses is stated where it is used:
  - values at least Z (from Y^(1−ρ) ≥ Z);
  - z_0 ≤ Y^(1+ρ) and z_k ≥ Y^(1−ρ) in Lemma 2.3;
  - "the record of an admissible path with endpoint in [Y, 2Y)" in Lemma 7.1, carried into Lemmas 8.1 and 9.2;
  - "below X" in clause (b).

  No step assumes that the band system has a bounded number of bands.

- **A composition inherits its unproved premises: pass.** The proof composes only the published theorem, used as stated, and the certificate, which I recomputed. No component leaves a consumed clause unproved.
- **Reproducibility notes are claims: pass.** I reran the stated command verbatim, from the repository root of the checkout.
  - Full run: 33 checks, "ALL CHECKS PASS", exit 0, 70.6 s ("about a minute").
  - `--quick`: 31 checks, exit 0, 10.7 s ("about ten seconds").
  - The record counts printed (81, 75, 60, 39, 32 and 16), the path counts (1632 and 3128), and the pinned values and bit lengths agree with the evidence page.
  - One wording point is in F9.
- **Verifier quotations are claims: not applicable to this report.** The card's standing text is outside the reviewer's subject. This check falls to the grader.
- **Verdict words spelled in full: pass.** This report uses refutation-failed, written in full.
- **Certified-bracket functions fail loudly: pass.**
  - The frozen program compares in ball arithmetic. A comparison counts as true only when it is certain, so an uncertain comparison makes its check fail.
  - There are no iteration caps.
  - The cells wrap around the circle; the last cell is [last cut, 2) and the first cut is 1. Phase quantities are therefore period-safe.
  - My programs raise on a failed exactness guard (the float bound and the agreement between the residue count and the float count).
- **A harness leg with no failing input is decoration: pass with note.**
  - Every leg that bears on the verdict has a failing input; they are listed under "Attacks by section", item "Evidence".
  - Two legs cannot fail as written: "R = 8: every cap is 2", and "288 Y^(8/3 + 2 rho) ≤ Y^4 needs 8/3 + 1/10 < 4".
  - The constancy leg samples two points per cell.
  - None of these bears on the verdict (F9).
- **A gate that reads caches instead of re-running is defective: pass.** The frozen program reads no input and writes no file. Every check recomputes its quantity; the pinned constants are compared against fresh computations. The same holds for my programs.

### The two neighboring disciplines

- **Correlated samples before statistical inference: not applicable.** No statistical inference is made.
- **Evidence contract (each check matched to its actual coverage): pass.** The evidence page's paragraphs "What the checks can and cannot show" and "Limits" describe the coverage accurately.

## (c) Weakest steps, re-derived

**1. The step from equal bin sums to (8.1), through Lemma 6.1.**

Fix a record and an inner piece [s, t). Put P = 3^t and D = 2^(A_k − A_s + 2), and let D' be the inverse of D modulo P. Take four allowed strings whose bins satisfy j_1 + j_2 ≡ j_3 + j_4 (mod M), and put w = B_1 + B_2 − B_3 − B_4.

- Each M x_l − j_l lies in [0, 1). So M(x_1 + x_2 − x_3 − x_4) is within 2 of a multiple of M.
- Also x_1 + x_2 − x_3 − x_4 ≡ D'w/P (mod 1). Hence ||D'w/P|| < 2/M.

Suppose w ≠ 0.

- Let u be the residue of D'w modulo P of least absolute value. Since P is odd, |u| < P/2, and |u|/P = ||D'w/P||.
- Since Du ≡ w (mod P), there is an integer v with Du − w = Pv. Put x = Du and y = Pv, so x − y = w.
- If u = 0, then P divides w while 0 < |w| < P. If v = 0, then D divides w while 0 < |w| < D. Lemma 7.1 (ii) excludes both for large Y. So x ≠ 0 and y ≠ 0.

Now bound the product of the six absolute values:

- |x| |x − y| ≤ D|u| |w|;
- |x|_2 ≤ 1/D and |y|_3 ≤ 1/P;
- |y|_2 ≤ 1 and |x|_3 ≤ 1.

The product is at most |u| |w|/P < 2|w|/M ≤ 2 Y^(−θ/2). Also max(|x|, |y|) ≤ DP ≤ Y^4 by Lemma 7.1 (iii). With δ = θ/16, the product is at most max(|x|, |y|)^(−δ) once Y^(θ/4) ≥ 2.

Apply the theorem once, to one fixed system: S = {∞, 2, 3}; the forms X and X − Y at ∞; X and Y at 2 and at 3; and the one exponent δ. The theorem places all nonzero integer solutions on finitely many lines through 0. The list of lines is the same for every P, D, M, w and Y, because these enter only the solution vector.

- On a line y = λx with λ ≠ 1, we get |1 − λ| = |w|/|x| ≤ |w|/D ≤ Y^(−θ/2). This is impossible once Y exceeds a constant that depends only on the list of lines.
- The line λ = 1 forces w = 0.
- The axes are excluded because x ≠ 0 and y ≠ 0.

So w = 0, which is (8.1).

This is the weakest step for two reasons. It is the only place where the non-effective theorem enters, and it is where uniformity over the varying data must be argued. At computable sizes the step is false (F5).

**2. Clean blocks have the records of finitely many cells (Lemma 3.2 with the cuts).**

In a clean block of the band [L, RL), with values y_0, ..., y_m all at least Z_m, we have log2(y_i/L) = φ_0 + iα + c_i − (an integer). Here φ_0 = log2(y_0/L), and c_i = Σ over j < i of log2(1 + 1/(3y_j)). The c_i are nondecreasing, and c_m ≤ m/(3 Z_m ln 2) < γ_m.

Lemma 3.1 (i) gives a = floor(w + α + δ_i) − floor(w). With the above, each advance is a difference of floors at times i and i + 1, evaluated at the phases φ_0 + c_i and φ_0 + c_(i+1). The true cap at time i tests the fractional part at the phase φ_0 + c_i.

Each test of time i is a right-continuous step function of the phase, with jumps only at the cuts of time i. The real interval [φ_0, φ_0 + c_m] is shorter than the least gap between cuts, so it contains at most one cut κ other than φ_0; let s be its time.

- Tests of times other than s take the same value at every phase of the interval.
- The tests of time s are evaluated at φ_0 + c_s. If φ_0 + c_s < κ, the phase φ = φ_0 serves for every time. Otherwise φ = κ serves for every time.

The cuts are pairwise distinct:

- −iα ≡ −jα (mod 1) would give 3^(j−i) = 2^p;
- log2(5/4) − iα ≡ −jα would give 5 · 3^q = 2^p.

Neither is possible. Right-continuity then makes the record constant on each cell [left end, right end).

I verified the cells and the records at length 120 (F1), and I checked Lemma 3.2 on 6,426,892 windows of true clean paths (F3).

**3. Counting the quadruples that satisfy (8.1), unit by unit from the right.**

Write B = Σ over the units [u, v) of 3^(t−v) 2^(A_u − A_s + 2) C_unit, where every power of 2 is an integer by (2.1).

Consider one unit [u, v).

- The units to its left contribute multiples of 3^(t−u).
- So (8.1) gives 3^(t−v) 2^e ΔC_unit + T ≡ 0 (mod 3^(t−u)), where T is the contribution of the units to its right and e = A_u − A_s + 2.
- Hence 3^(t−v) divides T, and ΔC_unit ≡ −2^(−e) T/3^(t−v) (mod 3^(v−u)).

This residue class is fixed by the strings on the units to the right. For a sub-block, Lemma 4.2 (Cauchy–Schwarz on the pair-sum distribution) bounds the quadruples of words in any one class by E_3, and the certificate gives E_3 < 2^(120 g_R). For a single position, the bound is 81.

Choosing the four strings unit by unit from the right is a tree count, so the number of quadruples satisfying (8.1) is at most the product of these bounds. The product is at most 2^(g_R r) · 81^(m'(εk + 1)), since there are at most r/120 sub-blocks and at most m'εk + m' other positions.

## (d) Strongest attack

**The attack.** The strongest attack was on the step from equal bin sums to equal numerators: the first paragraph of Lemma 8.1, through Lemmas 7.1 and 6.1. This is where an error would let clause (a) fail. I attacked it in three ways.

1. **Uniformity.** A Subspace-theorem bound that is quietly uniform in a varying family is the named pattern "uniformity over an infinite family". It does not apply here. The theorem is applied to one fixed system (places, forms, exponent δ = θ/16), and P, D, M and w enter only the solution vector. So the finite list of lines is the same for all of them (part (c), step 1).
2. **Hypotheses.** I checked each hypothesis of the published theorem against the premise file ("Section 6" under "Attacks by section"). All hold exactly as stated: the places, the independence of each pair of forms, the absolute values, the maximum norm, vectors that need not be primitive, proper subspaces of the plane, and the weak inequality.
3. **Finite sizes.** At Y = 3^27 the implication is false on a large scale (F5).
   - Of the 5,307,598,645 bin-congruent quadruples on one inner piece, 3,141,088,678 have w ≠ 0. An explicit witness is in F5.
   - But at that size the hypothesis of Lemma 6.1 fails: |w| reaches 99,624, while Y^(−θ/2) min(P, D, M) ≈ 16,970.
   - The explicit inequality of Lemma 7.1 (ii) first holds near log2 Y = 6080 for θ = 1/100, and Y_1 is not effective.

**Why it failed.** The finite failure lies outside the range the proof covers, so it is not a counterexample. The section 12 remark "Nothing at an explicit size" anticipates it.

**The second attack.** I tried to find a phase with E_3 at or above 2^(120 g_R), which would break the certificate. On every cell E_3 is below the bound, with exact maxima 0.947712 · 2^285 and 0.783895 · 2^354 (F1).

**The finite model of clause (a).** I counted endpoints exhaustively (F6). The count stayed below Y^(d_R) with η = 0 for every Y = 2^j with 8 ≤ j ≤ 21 and every band tried. So no step had to be blamed. Had the count exceeded Y^(d_R + η) at such a size, the steps of the proof with no force there would have been:

- the bin-sum step above;
- the absorption in section 9 of the factors 39, 2^((ρ_1 + o(1))k), 3^(k−4r) and 81^(m'(εk + 1)). That needs k far above m' ≥ 120; no unmarked block even fits in an inner piece before log2 Y ≈ 3α · 120 ≈ 570.

**What a finite failure does and does not show.** A failure at a finite size shows only that Y_0 (for the given ρ and ε) exceeds that size. The statement asserts nothing at explicit sizes and has non-effective thresholds, so such a failure does not refute it. It cannot even measure the true exponent, because the sizes reachable here (log2 Y ≤ 21) lie far below where the proof's steps take effect. A sustained excess over the claimed exponent would be a signal to re-examine the proof, not a disproof. None was seen.

## (e) Dependencies

- **Ledger claims consumed: none.** My dependency reading is the frozen text itself, checked against the assignment's derived list.
  - The proof page says it uses "no claim of the corpus", and I found none used.
  - L13503 is named only as the origin of the method, and in section 12 remarks that the page states are "not part of the claim". So it is not an (e) citation.
  - Because no claim is consumed, no live-ledger standing bears on the verdict. I had no access to the live ledger.
- **Published result consumed: the finite-place rational Subspace theorem, exactly as `subject/premises/subspace_theorem.md` states it.** It is used once, in Lemma 6.1:
  - r = 2;
  - S = {∞, 2, 3};
  - rational forms that are linearly independent at each place;
  - a fixed exponent δ = c/(2C);
  - the weak inequality;
  - the maximum norm;
  - vectors not required to be primitive.

  This is within the file's stated scope: dimension, places, forms and exponent are all fixed. The claim is a theorem conditional on that statement. The `statement:` field exposes this: "The proof uses the finite-place rational Subspace theorem with two variables and the places infinity, 2 and 3, as published". Whether the card's standing text carries the same qualification is outside my subject, and the grader should check it.

- **Finite computation consumed: the certificate of section 4.** I recomputed it independently (F1, F2).
- **Nothing else.** The proof rests on nothing else outside its own deductions, apart from textbook facts:
  - unique factorization (3^q ≠ 2^p and 5 · 3^q ≠ 2^p);
  - ln(1 + x) ≤ x;
  - the entropy bound for sums of binomial coefficients;
  - the Cauchy–Schwarz and Hölder inequalities;
  - the orthogonality of the additive characters modulo M.

  These are not corpus premises. I found no other consumed premise, so there is no defect of the assignment to disclose.

## Findings

**F1. The certificate holds; recomputed by an independent route.**

At length 120, E_3 < 2^285 on all 242 cells of width 5, and E_3 < 2^354 on all 121 cells of width 8.

| | Width 5 | Width 8 |
|---|---|---|
| Cells | 242 | 121 |
| Distinct records | 241 | 121 |
| Cell with the largest E_3 | index 36 | index 120 |
| Its left end u | 65536/59049 | 38685626227668133590597632/19383245667680019896796723 |
| Largest E_3 / 2^(bound) | 0.947712 | 0.783895 |
| log2(largest E_3)/120 | 2.374354 (g_5 = 2.375) | 2.947073 (g_8 = 2.95) |
| Smallest E_3 | 2^281.120 (cell 90) | 2^351.458 (cell 0) |
| Bits of the largest E_0 | 284 | 350 |

- The largest E_3 for width 5 is 58914920097602107964115543713264593275747015111776837750801367457801046386958563496192.
- The largest E_3 for width 8 is 28765779958668464431614633014049378120807969247079182601200057413993087798932797625953048591020876494573471.
- Both maxima, their cells, their left ends and the E_0 bit lengths agree exactly with the values pinned in the frozen evidence.
- For width 5, exactly one pair of adjacent cells shares a record. This is expected: the cut log2(5/4) − 120α changes only the cap of time 120, which no record of length 120 reads.
- The largest E_3 for width 5 is at least 2^284, so "no smaller power of 2" holds.
- "About 0.947" truncates the exact ratio 0.947712...

**F2. The certificate counts congruences modulo 3^120, as the proof needs.**

- In the frozen program, `pair_moments` returns as E_3 the sum over every final carry that survives the integrality test. That is the number of quadruples whose carries are all integers, which Lemma 4.1 shows is the number of solutions of C_1 + C_2 ≡ C_3 + C_4 (mod 3^120). The certificate check uses this value.
- In my route, E_3 starts from every admissible initial carry, and E_0 starts from H_0 = 0 only (equality of integers).
- The two quantities differ. On the extremal width-5 cell, E_0 = 18614591383290576524680501558125705733562938473592479661342438762726552728194767486976, less than E_3. On the extremal width-8 cell, E_0 = 1279528188443952415172908369593985442207750093817581096400060197757499712797978426763249428556564107266155, less than E_3.
- Lemma 4.2 and Lemma 8.1 need the congruence count, because the class fixed from the right is arbitrary. That is what is bounded.
- Sanity bounds held on every cell: W^2 ≤ E_0 ≤ E_3 and W^4 ≤ 3^120 E_3, where W is the number of words.

**F3. Lemma 3.2 holds on true clean blocks.**

- I took true paths that stay in one band for k steps, at Y = 2^j for j = 8, 10, 12, 16 and 20, with 47 to 49 integer lower edges per j. From each, a sample of about 200 surviving paths was kept.
- I checked every window of length m ≤ k against the exact set of cell records of length m, and also checked that its labels form a word.
- Of 6,426,892 windows with all values at least Z_m (2,944,304 at width 5 and 3,482,588 at width 8), none failed.
- The 8,686 width-5 windows below Z_m also happened to be cell records.
- The frozen control 1, 1, 1, 1 shows that the threshold is needed at small values. Admissible paths never reach such values, since Y^(1−ρ) ≥ Z.

**F4. Lemmas 2.1, 2.2 and 3.1 and inequalities (2.1) and (2.2) hold on true paths, bad edges included.**

- I used every odd start below 2^14, with 16 steps, in two band systems: width 5 with lower edges 5/2, 26, 263 and 2700 (one edge is not an integer), and width 8 with lower edges 1, 17, 300 and 5000 (the first band contains the cycle 1).
- I checked, exactly: the identity of Lemma 2.1 on every edge; a_i ≥ −1; (2.1) for every pair of indices; (2.2) for every j; and the least residue of Lemma 2.2.
- On clean edges I also checked a = floor(log2((3z + 1)/L)) − floor(log2(z/L)), a ∈ {1, 2}, b_(i+1) < b_i + a, and (iii).
- The paths had 115,441 clean edges and 146,703 bad edges, with advance −1 on 16,169 edges. Everything holds.

**F5. The step from equal bin sums to (8.1) fails at a computable size, as the proof page warns. This is not a refutation.**

- Setup: Y = 3^27, θ = 1/100, k = 36, d = 1, r = 7. The inner piece is I_1 = [10, 17), with M = 19683, P = 3^17 and D = 2^43. The advances are those of the phase u = 1.3 at every position, which is the record of a path clean throughout. All 3^7 toll strings were used.
- 5,307,598,645 ordered quadruples satisfy j_1 + j_2 ≡ j_3 + j_4 (mod M). Of these, 2,166,509,967 have w = 0 and 3,141,088,678 have w ≠ 0.
- Witness: the strings (1,1,1,1,1,1,4), (2,4,4,2,2,2,1), (4,4,4,4,4,1,1) and (1,4,1,1,2,1,1) have bins 17980, 1706, 858 and 18828. Both pair sums are 19686, but w = −12816.
- The largest |w| is 99,624, while Y^(−θ/2) min(P, D, M) ≈ 16,969.9. So the hypothesis of Lemma 6.1 fails here.
- The explicit inequality of Lemma 7.1 (ii), 256 r Y^(−4θ/5) ≤ Y^(−θ/2), first holds near log2 Y = 6080. Y_1 is not effective.
- The remark in section 12 refers to L13503 for this phenomenon. It also holds for this proof.

**F6. Exhaustive endpoint counts show no excess.**

- The model: Y = 2^j for 8 ≤ j ≤ 21, one band of width R, and paths of length k = ⌈(4/3) log3 Y⌉ with every value in the band. These are the paths with no bad step, which covers the regime εk < 1. The value window [Y^(1−ρ), Y^(1+ρ)] is not imposed, so the count is an upper bound for the admissible count.
- Over 47 to 49 integer lower edges per j, the largest count divided by Y^(d_R) was at most 0.8148 at width 5 (13 endpoints at j = 8) and at most 0.5770 at width 8.
- The empirical exponents log(count)/log(Y) were 0.35 to 0.46 at width 5 and 0.49 to 0.56 at width 8.
- This is consistent with the claim but is not evidence for it, for the reasons in part (d).

**F7. The two-site carry example of section 4 is a width-8 example. A width-5 example exists. This does not bear on validity.**

- No width-5 record of length 2 has first advance 1 and both caps 2. With a_0 = 1, the fractional part at time 1 is frac(φ) + α − 1 ≥ 0.585, which is not below log2(5/4) ≈ 0.322.
- The width-8 record ((1, 2), (2, 2)) realizes the example.
- The remark "Carries" in section 12 still holds at width 5. Take the width-5 record with advances (1, 2, 1) and caps (2, 1, 2). The word pairs (000, 112) and (200, 200) both have chart sum 130, with toll sums (6, 6, 5) and (2, 8, 8).
- No step of the proof uses the example. The page could say "at width 8".

**F8. Z_m depends on R as well as m. This is harmless.**

γ_m is the least gap between the cuts, and the cuts differ between the widths. R is fixed throughout, and every threshold may depend on R, so nothing is affected.

**F9. Points about the evidence harness. None bears on the verdict.**

- Two legs cannot fail as written:
  - "R = 8: every cap is 2". The inequality 4u3^i < 8 · 2^(f_i) is equivalent to the definition of f_i, so the leg tests only the floor routine.
  - "8/3 + 1/10 < 4". This compares fixed rationals and stands in for the "for large Y" step of Lemma 7.1 (iii), which is trivially true.
- "Each record is constant on its cell" compares two points per cell. The proof supplies constancy on the whole cell.
- The evidence page's item 6, "on every path of 12 steps from an odd start below 2^13 in two band systems", runs only on starts that lie in the bands: 1632 and 3128 paths. The program prints these counts correctly.

**F10. Section 12 statements about L13503 and about non-integer seeds could not be checked within the read set.**

- The following could not be checked: that the step "fails at computable sizes in the proof of L13503"; L13503's clock ⌈0.7 log2 X⌉; its "closed counts 6 and 15"; that two labels force equal toll sums there; and the falsity of clause (a) "for rational starts whose denominator is a power of 3". The frozen text does not define O, paths or bands for non-integer seeds.
- All of these are in remarks that the page states are "not part of the claim". None is load-bearing.

**F11. Minor slack and wording. None affects validity.**

- Lemma 8.1 obtains ||D'w/P|| < 2/M but uses 4/M.
- "Every threshold comes through Y_1(4, θ/2)" means that Y_0 is a maximum of explicit thresholds and Y_1. The conclusion "no threshold is effective" is correct.
- The remark "Other widths" needs c replaced by c 5^(−σ) when X is replaced by 5X. Its bands inherit L_1 ≥ 1. Both points are implicit in the remark.

## Attacks by section

**The statement.**

- *Clause (a) alone.* In the proof, θ = min(η/24, 1/100), ρ = θ/20, and m' and ε are functions of η. Y_0 collects these conditions: Y^(1−ρ) ≥ Z_m' (depending on R and m'), Y > 512, k ≥ 5, r ≥ 120, the "large Y" conditions of Lemma 7.1, Y ≥ Y_1(4, θ/2), and the o(1) terms (depending on m' and ε). All are functions of R and η. The band system is arbitrary, and no threshold reads it. The attack failed.
- *Clause (b) alone.* δ = 1/(2(K + 1)), where K depends on σ, ρ and ε, so δ depends on R and σ only. X_0 depends on R, σ and c. "More than" is strict, and is obtained by contradiction. The attack failed.
- *Clause (c) alone.* The constants check out: d_5 + 1/4000 = 0.499736 < 0.4998, and 2 × 0.4998 − 1 = −0.0004. The attack failed.
- *Field against Statement section.* They are identical up to the correct gloss on n (part (a)).

**Section 2.**

- *Lemma 2.1.* 2^(a_i) v_(i+1) = 2^(e_i + 2 − b_i) z_(i+1) = t_i (3z_i + 1). The labels at i and i + 1 cancel on every edge, clean or bad, and the identity holds as an identity of rationals when a_i = −1 (an example is 23 → 35 in the band [5, 25)). Tested in F4.
- *Inequality (2.1).* A_i − A_j = S_i − S_j + b_i − b_j ≥ (i − j) − 2.
- *The factor 4 in (2.2).* It makes every 2^(A_i − A_j + 2) an integer.
- *Lemma 2.2.* Reduce (2.2) at j = 0 modulo 3^k. v_k ≤ 4 z_k < 8Y < Y^(4/3) ≤ 3^k once Y > 512.
- *Lemma 2.3.* A_k + k ≤ (3α/2)ρk + 3k + 2. With ρ ≤ 1/4, (3α/2)(1/4) = 0.594, so the sum is at most 4k once k ≥ 5.

All attacks failed.

**Section 3.**

- *Lemma 3.1 at its edges.*
  - At z_i = 1, α + δ_i = 2 exactly and a = 2; this is covered by F4's width-8 system.
  - At a fractional part of 0, the floors are right-continuous.
  - Part (iii) for b_i = 2 is the inequality z_i < RL.
- *The cuts.* They are distinct by unique factorization. There are m + 1 cells at width 8 and 2(m + 1) at width 5; the counts were verified at m = 120. Every test is right-continuous and takes at the cut the value of the arc that follows, so a record is constant on a cell with its left end; this was verified at three points per cell.
- *Lemma 3.2.* The phase choice is correct (part (c), step 2). Z_m depends on m and R (F8). Both consequences hold:
  - at most 2(m + 1) records;
  - sub-block j carries the record of the phase φ + 120jα, since frac(φ + (120j + i)α) = frac((φ + 120jα) + iα).

All attacks failed.

**Section 4.**

- *Lemma 4.1.*
  - The recurrence G_i = 3^(m−1−i) Δ_i + 2^(a_i) G_(i+1) holds, and so does H_i = −G_i/3^(m−i).
  - The equivalence holds because 3^(m−i) divides 2^(A_i) G_i.
  - The bound uses |Δ| ≤ 6 and 2^(A_l − A_i) < 2 · 3^(l−i), which holds for phase records. It gives |H_i| ≤ 4(m − i).
  - I derived my own bound independently: |H_i| ≤ 2 Σ over l ≥ i of 2^(A_l − A_i)/3^(l−i), which is less than 4(m − i).
- *The certificate.* See F1 and F2.
- *Lemma 4.2.* Σ over x of f(x) f(x − τ) ≤ Σ f(x)^2.
- *The two-site example.* The arithmetic is right: 3 · 5 + 2 · 5 = 3 · 3 + 2 · 8 = 25. On realizability, see F7.

All attacks failed.

**Section 5.**

- *The record* (marked set; all advances; true caps on unmarked blocks) determines, by Lemma 2.2, everything the endpoint count needs.
- *Lemma 5.1 (ii), term by term.*
  - At most k/m' unmarked blocks, each with at most 2(m' + 1) records, give the term log2(2(m' + 1))/m'.
  - The marked set has at most εk elements among at most k/m' blocks. The number of such sets is at most Σ over j ≤ εk of binom(k, j), which is at most 2^(H2(ε)k) for ε ≤ 1/2.
  - The other positions number at most l = m'εk + 9m'. Their values a_i + 1 are nonnegative integers with sum at most 4k (Lemma 2.3), so there are at most binom(4k + l, l) ≤ 2^((4k + l) H2(l/(4k + l))) lists. This bound increases with l, which justifies rounding l down.
  - Together these give (4 + m'ε) H2(m'ε/(4 + m'ε)) k + o(k), where the o(1) depends on m' and ε only.

All attacks failed.

**Section 6.** Hypothesis by hypothesis against the premise file:

- *Places.* S = {∞, 2, 3} is finite and contains ∞.
- *Forms.* At ∞ the forms are X and X − Y (determinant −1). At 2 and at 3 they are X and Y. All coefficients are rational, and each pair is independent.
- *Absolute values.* The real absolute value is the usual one, and |p|_p = 1/p. Since 2^a = D divides x, |x|_2 ≤ 1/D; similarly |y|_3 ≤ 1/P. For integers, |y|_2 ≤ 1 and |x|_3 ≤ 1.
- *Norm.* The norm is the maximum of the coordinates' absolute values, which is at most DP ≤ Y^C.
- *Primitivity.* Non-primitive vectors are allowed by the file's statement.
- *Subspaces.* A proper rational subspace of the plane is the origin or a line through it. The vector is nonzero.
- *Threshold.* The threshold is uniform in P, D, M and w (part (c), step 1).

The attack failed.

**Section 7.**

- *The pieces.* t_j = floor(jk/4) + floor(k/4) − d ≤ floor((j + 1)k/4) − d < s_(j+1), and t_3 ≤ k − d. So the pieces are disjoint. There are k − 4r = (k − 4 floor(k/4)) + 8d ≤ 8d + 3 positions outside the inner pieces.
- *(7.1).* (2^(A_k + 2))^(−1) · 3^(k−t) 2^(A_s) B ≡ 3^(k−t) D^(−1) B (mod 3^k). Moreover 3^(k−t) X mod 3^k depends only on X mod 3^t, so P = 3^t is the right modulus.
- *Lemma 7.1.*
  - (7.2) follows from the product of the ratios and b_i − b_s ∈ [−2, 2].
  - It holds for every string, because only the record's A_i enter.
  - The three comparisons give exponents 2ρ − 2θ ≤ −1.9θ, 2ρ − θ ≤ −0.9θ and 4ρ − θ ≤ −0.8θ.
  - (iii) follows from 9^k ≤ 9 Y^(8/3).

All attacks failed.

**Section 8.**

- Equal bin sums give ||D'w/P|| < 2/M.
- Units, the class fixed from the right, Lemma 4.2 and the certificate on each sub-block are covered in part (c), step 3.
- The other positions are at most m'εk from marked blocks plus fewer than m' from the remainder.

The attack failed. Its finite-size version is F5.

**Section 9.**

- *Lemma 9.1.* This is Fourier inversion, Hölder with four exponents 4, and (1/M) Σ over x of |F^(x)|^4 = En(F).
- *Lemma 9.2.*
  - v_k ∈ (0, 8Y), so the sum of the inner bins lies in an open interval of length 8MY/q + 4 ≤ 12 + 8Y/q < 13. That interval meets at most 13 residues.
  - 39 = 13 × 3, where 3 counts the values of b_k.
  - There are at most 3^(k−4r) outer tolls.
  - Every endpoint is counted at least once: it comes from a path whose record, b_k and tolls are among the counted data, and Lemma 2.2 returns the endpoint from them.
- *Proof of clause (a).*
  - The choices come in the order θ, then ρ, then m', then ε.
  - The limits are k/log2 Y → 4/(3α), r/log2 Y → (1/3 − 2θ)/α and (k − 4r)/log2 Y → 8θ/α.
  - The constants are (8α − 2g_5)/α = 5.003 < 6, (8α − 2g_8)/α = 4.278 < 6, 4/(3α) = 0.8412 < 1 and log2 81 = 6.34 < 7.
  - The total is at most d_R + η/4 + η/4 + η/4.

All attacks failed.

**Clause (b).**

- *The potential.* 0 ≤ log2 z − p(z) ≤ 3.
- *Its three cases.*
  - Within one band, p does not change.
  - Between bands, z' ≤ 2z < 2RL_j ≤ L_(j+1), so the step goes down by at least log2(2R) > 1.
  - Otherwise any rise is at most 4.
- *The bounds.* The rises total at most 8D_0. The falls total at most 8D_0 + log2 X, because p ∈ [0, log2 X] at both ends of W. So V ≤ 16D_0 + log2 X, and the bad edges number at most 2D_0 + 8D_0 + log2 X.
- *The windows.* Each edge lies in at most k_max windows, so a Markov count bounds the windows that are not good by K(D_0 + log2 X).
- *Good windows.* A good window keeps |log2 z_i − log2 z_t| ≤ (ρ/2) log2 Y_t + 3, which places the window in [Y_t^(1−ρ), Y_t^(1+ρ)] for large X. Clause (a) covers every band system, so the window is admissible.
- *The final inequality.* N ≤ D_0 + X^(σ/2) + k_max + K(D_0 + log2 X) + K' X^(d_R + η). Here D_0 covers both the dropped values and the values of W outside U. With δ = 1/(2(K + 1)) this contradicts N ≥ cX^σ for large X.

The attack failed.

**Clause (c).**

- A cycle supplies admissible paths by going backward around it. Wrapping is allowed, the band [z, 5z) lies inside [Y^(1−ρ), Y^(1+ρ)] for large z, and there are no bad edges.
- Every Y lies in (z/2, 5z), which contains at most four powers of 2.
- K ≤ 4(5z)^(0.499736) ≤ z^0.4998 for large z.
- K(n − Kα) ≤ K²/(3z ln 2) ≤ z^(−0.0004)/(3 ln 2) < z^(−0.0004).

The attack failed.

**Section 12.**

- *"Nothing at an explicit size".* True; see F5 and F11. The part about L13503 is unchecked (F10).
- *"The margin at width five is small".*
  - 1/2 − d_5 = 0.000514.
  - 2^285 < 3^180 because 285 < 180α = 285.29.
  - The maximum is 0.947712 · 2^285, which is at least 2^284.

  True.

- *"Width eight stops short of the square root".* d_8 = 0.620413. True.
- *"Other widths".* True, with the rescaling noted in F11.
- *"The hypotheses differ from those of L13503".* The part about this claim is true: k ≈ (4/(3α)) log2 Y = 0.8412 log2 Y. The part about L13503 is unchecked.
- *"Carries".* The three-label part is true at both widths (F7). The two-label part and "6 and 15" are unchecked.
- *"Seeds that are not integers".* Lemma 2.2 does use that v_0 is an integer. The falsity assertion is unchecked (F10).

**The evidence.** For each leg, an input that would make it fail:

- *Cell counts:* a missing or repeated cut.
- *Constancy:* a missing cut, so that the two sampled points straddle a jump.
- *Advances 1 or 2:* a faulty floor routine.
- *Three or two recurrences agree:* any disagreement among the implementations.
- *Certificate:* any cell at or above the bound; replacing 285 by 284 would fail.
- *Pinned maxima and E_0 bit lengths:* any change in the computed values.
- *Exponent checks:* changed constants. For example, 2^286 < 3^180 is false.
- *Path legs:* any violation of an identity.
- *Pinned path and carry example:* changed values.
- *Controls:* each is built to fail if the corresponding conclusion is false.

For the two legs that cannot fail, see F9. No finite check is presented as more than it is.

## Independent reproduction leg

**The frozen route.**

- Cuts are formed as reductions of 3^(−i) and (5/4) 3^(−i) into [1, 2) by a floor of log2 on fractions. Records are taken at the left end of each cell and compared with the midpoint.
- `pair_moments` runs a backward recursion from site m − 1 to site 0, starting at carry 0. Its state is (carry, unordered pair, unordered pair), with multiplicity weights for the pairs. The new carry is (2^a h − Δ)/3, kept when it is an integer. E_0 is read at final carry 0, and E_3 is the total. It uses Python integers.
- A second backward recursion runs over four ordered labels, and enumeration covers m ≤ 6.

**My route (`certificate_forward.py`).**

- Cuts are built from bit lengths. Records are evaluated at the midpoint, and constancy is checked at the left end, the midpoint and a third interior point.
- The count is a **forward** recursion from site 0 to site m − 1. It starts from every initial carry in [−Bd_0, Bd_0] for E_3, and from carry 0 only for E_0.
  - The new carry is (3H + Δ)/2^a, kept when it is an integer.
  - Carries outside my own exact bound Bd_i are dropped. Bd_i is derived from H_i = −G_i/3^(m−i), independently of the frozen code.
  - The count is read at final carry 0.
- The state holds four *ordered* labels as a 3 × 3 × 3 × 3 array, with one transfer step per word.
- The arithmetic uses numpy int64 residues modulo primes near 2^61, combined by the Chinese remainder theorem. A float64 run of the same recursion bounds the value. Its relative error is far below 1e-9, because it only adds nonnegative numbers. The primes are chosen so that their product exceeds 4 times that bound, so the CRT value is exact, and the agreement is asserted.
- The route is cross-checked against direct enumeration of words and their pair sums for every cell of every length up to 10, on 195 records, for both E_0 and E_3.

**Why one bug cannot affect both routes the same way.**

- *Carry update.* A wrong update or integrality test (dividing by 3 backward against dividing by 2^a forward) would change the surviving quadruples differently in the two directions.
- *Boundary condition.* The frozen route starts at H_m = 0 and reads H_0; mine starts from all H_0 and reads H_m = 0.
- *Pair weights.* The multiplicity weights for unordered pairs exist only in the frozen route.
- *Overflow.* The frozen route uses Python integers; mine uses guarded residues.
- *Cell representatives.* The frozen route uses the left end; mine uses the midpoint.

The routes agree exactly on two integers of 86 and 107 digits, on their cells, and on the E_0 bit lengths. Under any of the bug classes above, that agreement would be a coincidence.

**The common-mode risk that remains.** Both routes implement the page's definition of word and chart. I checked mathematically that this is the quantity Lemma 8.1 needs. The label strings of every path with a given record are words of each sub-block's record, by Lemma 3.2's last sentence and Lemma 5.1 (i). Lemma 8.1 needs the congruence count of exactly those words.

## Programs, commands and outputs

### `certificate_forward.py`

Commands (from the repository root):

```
nice -n 19 .venv/bin/python -I wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review/certificate_forward.py small
nice -n 19 .venv/bin/python -I wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review/certificate_forward.py cert 5
nice -n 19 .venv/bin/python -I wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review/certificate_forward.py cert 8
```

```python
#!/usr/bin/env python3
"""Reviewer's independent recomputation of the L13504 certificate.

Definitions (from the proof page, section 3 and 4). A phase is u in [1, 2).
Its record of length m: f_i = floor(log2(u 3^i)), advances a_i = f_(i+1) - f_i,
cap c_i = 2 if 4 u 3^i < R 2^(f_i) else 1. A word is b_0..b_(m-1) in {0,1,2}
with b_i <= c_i and b_(i+1) <= b_i + a_i - 1. Toll t = 4, 2, 1 for b = 0, 1, 2.
Chart C = sum 3^(m-1-i) 2^(A_i) t_i. E_3 counts ordered quadruples of words
with C_1 + C_2 = C_3 + C_4 modulo 3^m, E_0 those with equality of integers.

Route (differs from the frozen program, which runs a backward recursion from
the last site, starting at carry 0, over pairs or ordered labels with Python
integers):

* cells: cut points built from bit lengths, record evaluated at the cell's
  midpoint, and checked equal at the left end and at a second interior point;
* count: FORWARD recursion from site 0 to site m-1. The reviewer's own
  derivation: a quadruple satisfies the congruence iff there are integers
  H_0..H_m with H_m = 0 and 3 H_i + Delta_i = 2^(a_i) H_(i+1), and then
  H_i = -G_i / 3^(m-i) with G_i = sum_(l>=i) 3^(m-1-l) 2^(A_l - A_i) Delta_l,
  so |H_i| <= 2 sum_(l>=i) 2^(A_l-A_i) / 3^(l-i) =: Bd_i (computed exactly).
  The recursion starts from every H_0 in [-Bd_0, Bd_0] (E_3) or from H_0 = 0
  only (E_0), keeps a step only when 2^(a_i) divides 3 H_i + Delta_i, drops
  carries outside [-Bd_i, Bd_i], and counts the states with H_m = 0;
* arithmetic: numpy int64 residues modulo several primes below 2^61,
  combined by CRT; a float64 run of the same recursion (sums of nonnegative
  terms only, relative error far below 1e-9) bounds the value, and the primes
  are chosen with product above 4 times that bound, so the CRT value is exact.

Modes:
  small        forward recursion vs direct enumeration of words, m = 1..10
  cert R       every cell at m = 120 for width R (5 or 8)
  one R i      the cell of index i at m = 120 (left end, (E_0, E_3))

Usage: nice -n 19 <repository>/.venv/bin/python -I certificate_forward.py MODE
"""

from __future__ import annotations

import sys
from fractions import Fraction
from itertools import product

import numpy as np

TOLLS = (4, 2, 1)
LABEL_TUPLES = list(product(range(3), repeat=4))
DELTAS = np.array(
    [TOLLS[p] + TOLLS[q] - TOLLS[r] - TOLLS[s] for p, q, r, s in LABEL_TUPLES]
)
MAX_LABEL = np.array([max(t) for t in LABEL_TUPLES])
GROUPS = {int(d): np.flatnonzero(DELTAS == d) for d in sorted(set(DELTAS.tolist()))}


def is_prime(n: int) -> bool:
    """Deterministic Miller-Rabin for n < 3.3e24."""
    bases = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    if n < 2:
        return False
    for p in bases:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in bases:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


PRIMES = []
_n = (1 << 61) - 1
while len(PRIMES) < 12:
    if is_prime(_n):
        PRIMES.append(_n)
    _n -= 2


def cut_points(m: int, width: int) -> list[Fraction]:
    """Return the sorted cut points u in [1, 2) of length m."""
    points = set()
    for i in range(m + 1):
        p3 = 3**i
        # 2^(-i alpha) reduced into [1, 2) is 2^ceil(log2 3^i) / 3^i
        points.add(Fraction(1 << (p3 - 1).bit_length(), p3))
        if width == 5:
            # (5/4) 2^(-i alpha) reduced into [1, 2)
            den = 4 * p3
            p = 0
            while (5 << p) < den:
                p += 1
            points.add(Fraction(5 << p, den))
    return sorted(points)


def record_at(u: Fraction, m: int, width: int) -> tuple[tuple, tuple]:
    """Return (advances, caps) of the phase u at length m, by integer bit lengths."""
    num, den = u.numerator, u.denominator
    floors = [((num * 3**i) // den).bit_length() - 1 for i in range(m + 1)]
    advances = tuple(floors[i + 1] - floors[i] for i in range(m))
    caps = tuple(
        2 if 4 * num * 3**i < (width * den) << floors[i] else 1 for i in range(m)
    )
    return advances, caps


def cell_records(m: int, width: int) -> tuple[list, bool]:
    """Return [(left end, advances, caps)] per cell and a constancy flag."""
    cuts = cut_points(m, width)
    out, constant = [], True
    for j, left in enumerate(cuts):
        right = cuts[j + 1] if j + 1 < len(cuts) else Fraction(2)
        mid = record_at((left + right) / 2, m, width)
        constant &= mid == record_at(left, m, width)
        constant &= mid == record_at(left + (right - left) / 7, m, width)
        out.append((left, *mid))
    return out, constant


def carry_bounds(advances: tuple) -> list[int]:
    """Return Bd_0..Bd_m, the exact bound on |H_i| for a valid quadruple."""
    m = len(advances)
    partial = [0]
    for a in advances:
        partial.append(partial[-1] + a)
    bounds = []
    for i in range(m):
        num = 2 * sum(
            (1 << (partial[l] - partial[i])) * 3 ** (m - 1 - l) for l in range(i, m)
        )
        bounds.append(num // 3 ** (m - 1 - i))
    bounds.append(0)
    return bounds


def label_step(arr: np.ndarray, axis: int, advance: int, cap_next: int, mods):
    """Move one word's label from site i to site i+1 along the given axis."""
    s0, s1, s2 = (np.take(arr, b, axis=axis) for b in range(3))

    def red(x):
        return x if mods is None else x % mods[(...,) + (None,) * (x.ndim - 1)]

    if advance == 1:  # b' <= b
        n2 = s2
        n1 = red(s1 + s2)
        n0 = red(n1 + s0)
    else:  # advance 2: b' <= b + 1
        n2 = red(s1 + s2)
        n0 = red(n2 + s0)
        n1 = n0
    if cap_next == 1:
        n2 = np.zeros_like(n2)
    return np.stack([n0, n1, n2], axis=axis)


def forward_count(advances, caps, bounds, mods, all_starts: bool):
    """Return per-slot totals of the forward carry recursion."""
    m = len(advances)
    dtype = np.float64 if mods is None else np.int64
    slots = 1 if mods is None else len(mods)
    b0 = bounds[0]
    state = np.zeros((slots, 2 * b0 + 1, 81), dtype)
    allowed = MAX_LABEL <= caps[0]
    if all_starts:
        state[:, :, allowed] = 1
    else:
        state[:, b0, allowed] = 1
    for i in range(m):
        a, bi, bn = advances[i], bounds[i], bounds[i + 1]
        moved = np.zeros((slots, 2 * bn + 1, 81), dtype)
        hs = np.arange(-bi, bi + 1, dtype=np.int64)
        for delta, labs in GROUPS.items():
            num = 3 * hs + delta
            ok = (num % (1 << a)) == 0
            src = hs[ok]
            dst = num[ok] >> a
            keep = np.abs(dst) <= bn
            src, dst = src[keep], dst[keep]
            if src.size:
                moved[:, (dst + bn)[:, None], labs[None, :]] = state[
                    :, (src + bi)[:, None], labs[None, :]
                ]
        if i == m - 1:
            final = moved[:, bn, :]  # H_m = 0
            if mods is None:
                return [float(final.sum())]
            return [sum(int(x) for x in final[s]) % int(mods[s]) for s in range(slots)]
        arr = moved.reshape(slots, 2 * bn + 1, 3, 3, 3, 3)
        for axis in range(2, 6):
            arr = label_step(arr, axis, a, caps[i + 1], mods)
        state = arr.reshape(slots, 2 * bn + 1, 81)
    raise AssertionError


def crt(residues: list[int], moduli: list[int]) -> int:
    """Return the CRT value in [0, product)."""
    value, prod = 0, 1
    for r, p in zip(residues, moduli, strict=True):
        t = ((r - value) * pow(prod, -1, p)) % p
        value += prod * t
        prod *= p
    return value


def exact_moments(advances, caps, want_e0: bool = True) -> tuple[int | None, int]:
    """Return (E_0, E_3) exactly, by float bound + CRT over primes."""
    bounds = carry_bounds(advances)
    approx = forward_count(advances, caps, bounds, None, True)[0]
    moduli, prod = [], 1
    for p in PRIMES:
        if prod > 4 * approx + 4:
            break
        moduli.append(p)
        prod *= p
    assert prod > 4 * approx + 4
    mods = np.array(moduli, dtype=np.int64)
    e3 = crt(forward_count(advances, caps, bounds, mods, True), moduli)
    assert abs(e3 - approx) <= 1e-9 * approx + 1, (e3, approx)
    e0 = None
    if want_e0:
        # E_0 <= E_3 < prod, so the CRT value is exact
        e0 = crt(forward_count(advances, caps, bounds, mods, False), moduli)
    return e0, e3


def words(advances, caps) -> list[tuple]:
    """Enumerate the words of a record directly."""
    m = len(advances)
    out = [(b,) for b in range(caps[0] + 1)]
    for i in range(1, m):
        out = [
            w + (b,)
            for w in out
            for b in range(min(caps[i], w[-1] + advances[i - 1] - 1) + 1)
        ]
    return out


def enumerated_moments(advances, caps) -> tuple[int, int]:
    """Return (E_0, E_3) by enumerating words and their pair sums."""
    m = len(advances)
    partial = [0]
    for a in advances:
        partial.append(partial[-1] + a)
    charts = [
        sum(3 ** (m - 1 - i) * (TOLLS[w[i]] << partial[i]) for i in range(m))
        for w in words(advances, caps)
    ]
    c = np.array(charts, dtype=np.int64)
    sums = (c[:, None] + c[None, :]).ravel()
    _, counts = np.unique(sums, return_counts=True)
    e0 = sum(int(x) ** 2 for x in counts)
    _, counts = np.unique(sums % 3**m, return_counts=True)
    e3 = sum(int(x) ** 2 for x in counts)
    return e0, e3


def mode_small() -> None:
    """Compare the forward recursion with enumeration for m = 1..10."""
    records = 0
    agree = True
    for m in range(1, 11):
        for width in (5, 8):
            cells, constant = cell_records(m, width)
            assert constant
            expected = 2 * (m + 1) if width == 5 else m + 1
            assert len(cells) == expected
            for _, adv, cap in cells:
                fwd = exact_moments(adv, cap)
                enu = enumerated_moments(adv, cap)
                if fwd != enu:
                    agree = False
                    print('MISMATCH', m, width, adv, cap, fwd, enu)
                records += 1
    print(f'small: forward recursion = enumeration on {records} records, m = 1..10:',
          agree)


def mode_cert(width: int) -> None:
    """Compute E_3 (and E_0) on every cell at m = 120."""
    m = 120
    bits = {5: 285, 8: 354}[width]
    cells, constant = cell_records(m, width)
    print(f'R = {width}: {len(cells)} cells at m = {m}; record constant on '
          f'left end, midpoint and a second interior point: {constant}')
    print(f'R = {width}: every advance in (1, 2):',
          all(set(adv) <= {1, 2} for _, adv, _ in cells))
    print(f'R = {width}: every cap 2:', all(set(cap) == {2} for _, _, cap in cells))
    print(f'R = {width}: distinct records among cells:',
          len({(adv, cap) for _, adv, cap in cells}))
    results = []
    for index, (left, adv, cap) in enumerate(cells):
        e0, e3 = exact_moments(adv, cap)
        nwords = len_words(adv, cap)
        assert nwords**2 <= e0 <= e3, index
        assert nwords**4 <= 3**m * e3, index
        results.append((e3, index, left, e0, nwords))
    e3max, imax, left, e0_at, w_at = max(results)
    e0max = max(r[3] for r in results)
    print(f'R = {width}: E_3 < 2^{bits} on every cell:',
          all(r[0] < 1 << bits for r in results))
    print(f'R = {width}: largest E_3 = {e3max}')
    print(f'R = {width}: at cell index {imax}, left end u = {left}')
    print(f'R = {width}: largest E_3 / 2^{bits} = {e3max / 2**bits:.6f}'
          f' (exact ratio > 0.947: {100 * e3max > 947 * 2**bits // 10})')
    print(f'R = {width}: largest E_3 >= 2^{bits - 1}:', e3max >= 1 << (bits - 1))
    print(f'R = {width}: log2 of largest E_3 / 120 = '
          f'{np.log2(float(e3max)) / 120:.6f}  (g_R = {bits / 120})')
    print(f'R = {width}: largest E_0 has {e0max.bit_length()} bits;'
          f' E_0 on extremal cell = {e0_at} (< E_3: {e0_at < e3max})')
    print(f'R = {width}: words on extremal cell = {w_at}; '
          f'largest word count = {max(r[4] for r in results)}')
    smallest = min(results)
    print(f'R = {width}: smallest E_3 = 2^{np.log2(float(smallest[0])):.3f}'
          f' at cell {smallest[1]}')


def len_words(advances, caps) -> int:
    """Count words by a transfer recursion over labels (Python integers)."""
    ways = [1 if b <= caps[0] else 0 for b in range(3)]
    for i in range(1, len(advances)):
        a = advances[i - 1]
        ways = [
            sum(ways[b] for b in range(3) if nb <= b + a - 1) if nb <= caps[i] else 0
            for nb in range(3)
        ]
    return sum(ways)


def main() -> int:
    """Dispatch on the mode."""
    if sys.argv[1] == 'small':
        mode_small()
    elif sys.argv[1] == 'cert':
        mode_cert(int(sys.argv[2]))
    elif sys.argv[1] == 'one':
        m = 120
        width = int(sys.argv[2])
        index = int(sys.argv[3])
        cells, _ = cell_records(m, width)
        left, adv, cap = cells[index]
        print(left, exact_moments(adv, cap))
    return 0


if __name__ == '__main__':
    sys.exit(main())
```

Output of `small` (exit 0):

```
small: forward recursion = enumeration on 195 records, m = 1..10: True
```

Output of `cert 5` (exit 0):

```
R = 5: 242 cells at m = 120; record constant on left end, midpoint and a second interior point: True
R = 5: every advance in (1, 2): True
R = 5: every cap 2: False
R = 5: distinct records among cells: 241
R = 5: E_3 < 2^285 on every cell: True
R = 5: largest E_3 = 58914920097602107964115543713264593275747015111776837750801367457801046386958563496192
R = 5: at cell index 36, left end u = 65536/59049
R = 5: largest E_3 / 2^285 = 0.947712 (exact ratio > 0.947: True)
R = 5: largest E_3 >= 2^284: True
R = 5: log2 of largest E_3 / 120 = 2.374354  (g_R = 2.375)
R = 5: largest E_0 has 284 bits; E_0 on extremal cell = 18614591383290576524680501558125705733562938473592479661342438762726552728194767486976 (< E_3: True)
R = 5: words on extremal cell = 27818179625232576000000000000000000; largest word count = 27818179625232576000000000000000000
R = 5: smallest E_3 = 2^281.120 at cell 90
```

Output of `cert 8` (exit 0):

```
R = 8: 121 cells at m = 120; record constant on left end, midpoint and a second interior point: True
R = 8: every advance in (1, 2): True
R = 8: every cap 2: True
R = 8: distinct records among cells: 121
R = 8: E_3 < 2^354 on every cell: True
R = 8: largest E_3 = 28765779958668464431614633014049378120807969247079182601200057413993087798932797625953048591020876494573471
R = 8: at cell index 120, left end u = 38685626227668133590597632/19383245667680019896796723
R = 8: largest E_3 / 2^354 = 0.783895 (exact ratio > 0.947: False)
R = 8: largest E_3 >= 2^353: True
R = 8: log2 of largest E_3 / 120 = 2.947073  (g_R = 2.95)
R = 8: largest E_0 has 350 bits; E_0 on extremal cell = 1279528188443952415172908369593985442207750093817581096400060197757499712797978426763249428556564107266155 (< E_3: True)
R = 8: words on extremal cell = 61220922093206190696120775800582369006387; largest word count = 61220948552381401735666091593080771546435
R = 8: smallest E_3 = 2^351.458 at cell 0
```

The line "exact ratio > 0.947: False" for R = 8 is expected. The 0.947 figure is a width-5 statement.

### `finite_model.py`

Command (from the repository root):

```
nice -n 19 .venv/bin/python -I wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review/finite_model.py
```

```python
#!/usr/bin/env python3
"""Reviewer's finite-model attacks on clause (a) of L13504.

A. Exhaustive endpoint counts. For Y = 2^j and one band [L, R L) with
   [L, R L) meeting [Y, 2Y), and k = ceil((4/3) log3 Y) (least k with
   3^(3k) >= 2^(4j)), count the distinct z_k in [Y, 2Y) over all paths of
   length k whose k + 1 values all lie in the band (no bad step). This is
   the eps k < 1 regime; the value window [Y^(1-rho), Y^(1+rho)] is NOT
   imposed, so the count is an upper bound for the admissible count there.
B. Lemma 3.2 on true clean blocks: for j = 8, 10, 12, 16, 20 and every band
   tried, an evenly spaced sample of at most about 200 surviving paths; every
   window of length m <= k of each is checked against the set of cell records
   of length m (exact), together with the word conditions on its labels. The
   threshold Z_m = m / (3 gamma_m ln 2) is computed in floating point.
C. The step from equal bin sums to (8.1) at a finite size (Y = 3^27), on the
   inner piece I_1 of a record whose advances are those of the phase u = 1.3
   at every position, over all 3^r toll strings of the piece.
D. The two-site carry example of section 4: which widths realize its record.
E. The size from which Lemma 7.1 (ii)'s explicit inequality holds (theta = 1/100).
F. Lemma 2.1, (2.1), (2.2) for every j, Lemma 2.2 and Lemma 3.1 (i)-(iii) on
   every path of 16 steps from every odd start below 2^14, in one band system
   of each width (one with a non-integer edge, one containing the cycle 1),
   bad edges and negative advances included. Exact rational arithmetic.
G. A width-5 record with two pairs of words of equal chart sum (equality of
   integers) and unequal toll sums at some site, if one exists for m <= 8.

Usage: nice -n 19 <repository>/.venv/bin/python -I finite_model.py
"""

from __future__ import annotations

import math
import sys
from fractions import Fraction
from itertools import product

import numpy as np

ALPHA = math.log2(3)
D_R = {5: 285 / (360 * ALPHA), 8: 354 / (360 * ALPHA)}
TOLLS = (4, 2, 1)


def cut_points(m: int, width: int) -> list[Fraction]:
    """Return the sorted cut points u in [1, 2) of length m."""
    points = set()
    for i in range(m + 1):
        p3 = 3**i
        points.add(Fraction(1 << (p3 - 1).bit_length(), p3))
        if width == 5:
            den = 4 * p3
            p = 0
            while (5 << p) < den:
                p += 1
            points.add(Fraction(5 << p, den))
    return sorted(points)


def record_at(u: Fraction, m: int, width: int) -> tuple[tuple, tuple]:
    """Return (advances, caps) of the phase u at length m."""
    num, den = u.numerator, u.denominator
    floors = [((num * 3**i) // den).bit_length() - 1 for i in range(m + 1)]
    advances = tuple(floors[i + 1] - floors[i] for i in range(m))
    caps = tuple(
        2 if 4 * num * 3**i < (width * den) << floors[i] else 1 for i in range(m)
    )
    return advances, caps


def cell_record_set(m: int, width: int) -> set:
    """Return the set of records of the cells of length m."""
    cuts = cut_points(m, width)
    out = set()
    for j, left in enumerate(cuts):
        right = cuts[j + 1] if j + 1 < len(cuts) else Fraction(2)
        out.add(record_at((left + right) / 2, m, width))
    return out


def z_threshold(m: int, width: int) -> float:
    """Return Z_m = m / (3 gamma_m ln 2) (floating point, experiment only)."""
    phases = [(-i * ALPHA) % 1 for i in range(m + 1)]
    if width == 5:
        phases += [(math.log2(1.25) - i * ALPHA) % 1 for i in range(m + 1)]
    phases.sort()
    gaps = [b - a for a, b in zip(phases, phases[1:], strict=False)]
    gaps.append(1 - phases[-1] + phases[0])
    return 1.0001 * m / (3 * min(gaps) * math.log(2))


def clock(j: int) -> int:
    """Return k = ceil((4/3) log3 2^j), exactly."""
    k = 0
    while 3 ** (3 * k) < 2 ** (4 * j):
        k += 1
    return k


def survivors(low: int, width: int, k: int) -> tuple[np.ndarray, np.ndarray]:
    """Return (starts, ends) of the paths of length k inside [low, width low)."""
    start = low | 1
    z = np.arange(start, width * low, 2, dtype=np.int64)
    origin = z.copy()
    for _ in range(k):
        n = 3 * z + 1
        z = n // (n & -n)
        keep = (z >= low) & (z < width * low)
        z, origin = z[keep], origin[keep]
    return origin, z


def path_data(z0: int, low: int, width: int, k: int):
    """Return values, advances, labels and true caps of the path from z0."""
    values, exps = [z0], []
    for _ in range(k):
        n = 3 * values[-1] + 1
        e = (n & -n).bit_length() - 1
        values.append(n >> e)
        exps.append(e)
    labels = [(z // low).bit_length() - 1 for z in values]
    advances = [exps[i] - labels[i] + labels[i + 1] for i in range(k)]
    caps = [2 if 4 * z < (width * low) << b else 1 for z, b in zip(values, labels, strict=True)]
    return values, advances, labels, caps


def part_a_b() -> None:
    """Endpoint counts and Lemma 3.2 on true clean blocks."""
    for width in (5, 8):
        print(f'--- width {width}: d_R = {D_R[width]:.5f}')
        record_sets: dict[int, set] = {}
        z_m = {m: z_threshold(m, width) for m in range(1, 40)}
        windows_checked = windows_failed = small_failed = small_checked = 0
        for j in range(8, 22):
            y = 1 << j
            k = clock(j)
            best = (0, 0)
            # lower edges: a geometric grid across (Y / R, 2Y), plus the two
            # edges that make the band end at 2Y or start at Y
            lows = {int(round(y / width * (2 * width) ** (t / 48))) for t in range(1, 48)}
            lows |= {y, -(-2 * y // width)}
            lows = sorted(lo for lo in lows if y // width < lo < 2 * y)
            for low in lows:
                origin, ends = survivors(low, width, k)
                inside = (ends >= y) & (ends < 2 * y)
                count = np.unique(ends[inside]).size
                best = max(best, (count, low))
                if j in (8, 10, 12, 16, 20):
                    starts = np.unique(origin)
                    stride = max(1, starts.size // 200)
                    for z0 in starts[::stride].tolist():
                        values, adv, labels, caps = path_data(z0, low, width, k)
                        for m in range(1, k + 1):
                            if m not in record_sets:
                                record_sets[m] = cell_record_set(m, width)
                            for i0 in range(k - m + 1):
                                rec = (tuple(adv[i0:i0 + m]), tuple(caps[i0:i0 + m]))
                                word = all(
                                    labels[i0 + i] <= caps[i0 + i] for i in range(m)
                                ) and all(
                                    labels[i0 + i + 1] < labels[i0 + i] + adv[i0 + i]
                                    for i in range(m - 1)
                                )
                                if min(values[i0:i0 + m + 1]) >= z_m[m]:
                                    windows_checked += 1
                                    windows_failed += (rec not in record_sets[m]) or not word
                                else:
                                    small_checked += 1
                                    small_failed += rec not in record_sets[m]
            count, low = best
            ratio = count / y ** D_R[width]
            expo = math.log(count) / math.log(y) if count > 1 else float('nan')
            print(f'j = {j:2d}  k = {k:2d}  bands tried = {len(lows):2d}  max endpoints = '
                  f'{count:6d} (L = {low})  count / Y^d_R = {ratio:.4f}  '
                  f'log count / log Y = {expo:.4f}')
        print(f'width {width}: Lemma 3.2 windows above Z_m checked = {windows_checked}, '
              f'not a cell record or labels not a word = {windows_failed}')
        print(f'width {width}: windows below Z_m = {small_checked}, '
              f'not a cell record = {small_failed}')
        print(f'width {width}: Z_m for m = 1, 6, 12, 18: '
              + ', '.join(f'{z_m[m]:.1f}' for m in (1, 6, 12, 18)))


def part_c() -> None:
    """Bins against numerators on one inner piece at Y = 3^27."""
    n = 27
    k = -(-4 * n // 3)
    theta = Fraction(1, 100)
    d = math.ceil(theta * n)
    r = k // 4 - 2 * d
    s = (k // 4) + d  # inner piece I_1
    t = s + r
    q = 3**k
    big_m = -(-q // 3**n)
    # record: advances of the phase u = 1.3 at every position (a clean path)
    u = Fraction(13, 10)
    adv, _ = record_at(u, k, 8)
    partial = [0]
    for a in adv:
        partial.append(partial[-1] + a)
    p_mod = 3**t
    d_pow = 1 << (partial[k] - partial[s] + 2)
    d_inv = pow(d_pow, -1, p_mod)
    strings = np.array(list(product(TOLLS, repeat=r)), dtype=object)
    weights = [3 ** (t - 1 - i) * (1 << (partial[i] - partial[s] + 2)) for i in range(s, t)]
    numerators = [sum(w * int(x) for w, x in zip(weights, row, strict=True)) for row in strings]
    bins = np.array([(d_inv * b % p_mod) * big_m // p_mod for b in numerators], dtype=np.int64)
    nums = np.array(numerators, dtype=np.int64)
    bin_sums = ((bins[:, None] + bins[None, :]) % big_m).ravel()
    num_sums = (nums[:, None] + nums[None, :]).ravel()
    _, c_bins = np.unique(bin_sums, return_counts=True)
    _, c_nums = np.unique(num_sums, return_counts=True)
    _, c_joint = np.unique(num_sums * big_m + bin_sums, return_counts=True)
    en_bins = sum(int(h) ** 2 for h in c_bins)
    en_nums = sum(int(h) ** 2 for h in c_nums)
    joint = sum(int(h) ** 2 for h in c_joint)
    # one explicit witness: two pairs with equal bin sums and unequal numerator sums
    order = np.lexsort((num_sums, bin_sums))
    sb, sn = bin_sums[order], num_sums[order]
    hit = np.flatnonzero((sb[1:] == sb[:-1]) & (sn[1:] != sn[:-1]))[0]
    pair_a, pair_b = divmod(int(order[hit]), len(nums)), divmod(int(order[hit + 1]), len(nums))
    l1, l2 = pair_a
    l3, l4 = pair_b
    w = numerators[l1] + numerators[l2] - numerators[l3] - numerators[l4]
    jj = [int(bins[x]) for x in (l1, l2, l3, l4)]
    assert (jj[0] + jj[1] - jj[2] - jj[3]) % big_m == 0 and w != 0
    w_max = 2 * int(nums.max()) - 2 * int(nums.min())
    y = 3**n
    rhs = float(y) ** (-float(theta) / 2) * min(p_mod, d_pow, big_m)
    print(f'C: Y = 3^{n}, k = {k}, d = {d}, r = {r}, piece [{s}, {t}), M = {big_m},'
          f' P = 3^{t}, D = 2^{partial[k] - partial[s] + 2}')
    print(f'C: strings = {len(strings)}; quadruples with j1+j2 = j3+j4 (mod M) = {en_bins}')
    print(f'C: of which with B1+B2 = B3+B4: {joint}; with w != 0: {en_bins - joint}')
    print(f'C: quadruples with B1+B2 = B3+B4 (any bins) = {en_nums}')
    print(f'C: witness strings {tuple(strings[l1])}, {tuple(strings[l2])}, '
          f'{tuple(strings[l3])}, {tuple(strings[l4])}: bins {jj}, w = {w}')
    print(f'C: largest |w| = {w_max} against Y^(-theta/2) min(P, D, M) = {rhs:.1f}')


def part_d() -> None:
    """Records of length 2 with first advance 1 and both caps 2."""
    for width in (5, 8):
        recs = cell_record_set(2, width)
        hit = [rec for rec in recs if rec[0][0] == 1 and rec[1] == (2, 2)]
        print(f'D: width {width}: length-2 records with a_0 = 1 and caps (2, 2): {hit}')


def part_e() -> None:
    """Least log2 Y at which 256 r Y^(-4 theta / 5) <= Y^(-theta / 2), theta = 1/100."""
    theta = 0.01
    lo = 10
    while True:
        n = lo / ALPHA
        k = math.ceil(4 * n / 3)
        r = k // 4 - 2 * math.ceil(theta * n)
        if r >= 1 and math.log2(256 * r) - 0.8 * theta * lo <= -0.5 * theta * lo:
            break
        lo += 10
    print(f'E: Lemma 7.1 (ii) explicit inequality first holds near log2 Y = {lo}')


def floor_log2(x: Fraction) -> int:
    """Return floor(log2 x) for a positive rational x."""
    f = x.numerator.bit_length() - x.denominator.bit_length()
    return f if Fraction(2) ** f <= x else f - 1


def part_f() -> None:
    """Lemmas 2.1, 2.2 and 3.1 on true paths in band systems with a bad edge."""
    systems = {
        5: [Fraction(5, 2), Fraction(26), Fraction(263), Fraction(2700)],
        8: [Fraction(1), Fraction(17), Fraction(300), Fraction(5000)],
    }
    steps = 16
    for width, lows in systems.items():
        assert lows[0] >= 1 and all(b >= 2 * width * a for a, b in zip(lows, lows[1:]))
        ok = True
        paths = negative = bad = clean = residues = 0
        for z0 in range(1, 1 << 14, 2):
            values, exps = [z0], []
            for _ in range(steps):
                n = 3 * values[-1] + 1
                e = (n & -n).bit_length() - 1
                values.append(n >> e)
                exps.append(e)
            band = []
            for z in values:
                hit = [lo for lo in lows if lo <= z < width * lo]
                band.append(hit[0] if hit else None)
            labels = [floor_log2(z / lo) if lo else 0 for z, lo in zip(values, band, strict=True)]
            tolls = [4 >> b for b in labels]
            v = [t * z for t, z in zip(tolls, values, strict=True)]
            adv = [exps[i] - labels[i] + labels[i + 1] for i in range(steps)]
            part = [0]
            for a in adv:
                part.append(part[-1] + a)
            for i in range(steps):
                ok &= Fraction(2) ** adv[i] * v[i + 1] == 3 * v[i] + tolls[i]
                ok &= adv[i] >= -1
                negative += adv[i] == -1
                same = band[i] is not None and band[i] == band[i + 1]
                if same:
                    clean += 1
                    lo = band[i]
                    w_floor = floor_log2(values[i] / lo)
                    ok &= adv[i] == floor_log2(Fraction(3 * values[i] + 1) / lo) - w_floor
                    ok &= adv[i] in (1, 2) and labels[i + 1] < labels[i] + adv[i]
                    if labels[i] == 2:
                        ok &= 4 * values[i] < width * lo * 4
                else:
                    bad += 1
            for j in range(steps + 1):
                for i in range(j, steps + 1):
                    ok &= part[i] - part[j] >= i - j - 2
                lhs = 2 ** (part[steps] - part[j] + 2) * v[steps]
                rhs = 4 * 3 ** (steps - j) * v[j] + sum(
                    3 ** (steps - 1 - i) * 2 ** (part[i] - part[j] + 2) * tolls[i]
                    for i in range(j, steps)
                )
                ok &= lhs == rhs
            q = 3**steps
            if v[steps] < q:
                residues += 1
                total = sum(3 ** (steps - 1 - i) * 2 ** (part[i] + 2) * tolls[i] for i in range(steps))
                ok &= total * pow(2 ** (part[steps] + 2), -1, q) % q == v[steps]
            paths += 1
        print(f'F: width {width}: {paths} paths of {steps} steps; edges clean {clean}, bad {bad},'
              f' advance -1 on {negative}; least residue checked on {residues}; all hold: {ok}')


def part_g() -> None:
    """A width-5 instance of equal chart sums with unequal toll sums."""
    for m in range(2, 9):
        cuts = cut_points(m, 5)
        for j, left in enumerate(cuts):
            right = cuts[j + 1] if j + 1 < len(cuts) else Fraction(2)
            adv, caps = record_at((left + right) / 2, m, 5)
            partial = [0]
            for a in adv:
                partial.append(partial[-1] + a)
            words = [w for w in product(range(3), repeat=m)
                     if all(w[i] <= caps[i] for i in range(m))
                     and all(w[i + 1] < w[i] + adv[i] for i in range(m - 1))]
            seen: dict[int, tuple] = {}
            for w1 in words:
                for w2 in words:
                    tolls = tuple(TOLLS[x] + TOLLS[y] for x, y in zip(w1, w2, strict=True))
                    chart = sum(3 ** (m - 1 - i) * (tolls[i] << partial[i]) for i in range(m))
                    if chart in seen and seen[chart][0] != tolls:
                        print(f'G: width 5, m = {m}, record {adv}, {caps}: words {seen[chart][1]}'
                              f' + {seen[chart][2]} and {w1} + {w2} have chart sum {chart},'
                              f' toll sums {seen[chart][0]} and {tolls}')
                        return
                    seen.setdefault(chart, (tolls, w1, w2))
    print('G: no width-5 instance found up to m = 8')


def main() -> int:
    """Run every part."""
    part_g()
    part_f()
    part_d()
    part_e()
    part_c()
    part_a_b()
    return 0


if __name__ == '__main__':
    sys.exit(main())
```

Output (exit 0):

```
G: width 5, m = 3, record (1, 2, 1), (2, 1, 2): words (0, 0, 0) + (1, 1, 2) and (2, 0, 0) + (2, 0, 0) have chart sum 130, toll sums (6, 6, 5) and (2, 8, 8)
F: width 5: 8192 paths of 16 steps; edges clean 44900, bad 86172, advance -1 on 7064; least residue checked on 8192; all hold: True
F: width 8: 8192 paths of 16 steps; edges clean 70541, bad 60531, advance -1 on 9105; least residue checked on 8192; all hold: True
D: width 5: length-2 records with a_0 = 1 and caps (2, 2): []
D: width 8: length-2 records with a_0 = 1 and caps (2, 2): [((1, 2), (2, 2))]
E: Lemma 7.1 (ii) explicit inequality first holds near log2 Y = 6080
C: Y = 3^27, k = 36, d = 1, r = 7, piece [10, 17), M = 19683, P = 3^17, D = 2^43
C: strings = 2187; quadruples with j1+j2 = j3+j4 (mod M) = 5307598645
C: of which with B1+B2 = B3+B4: 2166509967; with w != 0: 3141088678
C: quadruples with B1+B2 = B3+B4 (any bins) = 3240551595
C: witness strings (1, 1, 1, 1, 1, 1, 4), (2, 4, 4, 2, 2, 2, 1), (4, 4, 4, 4, 4, 1, 1), (1, 4, 1, 1, 2, 1, 1): bins [17980, 1706, 858, 18828], w = -12816
C: largest |w| = 99624 against Y^(-theta/2) min(P, D, M) = 16969.9
--- width 5: d_R = 0.49949
j =  8  k =  7  bands tried = 49  max endpoints =     13 (L = 154)  count / Y^d_R = 0.8148  log count / log Y = 0.4626
j =  9  k =  8  bands tried = 49  max endpoints =      9 (L = 523)  count / Y^d_R = 0.3990  log count / log Y = 0.3522
j = 10  k =  9  bands tried = 49  max endpoints =     15 (L = 823)  count / Y^d_R = 0.4704  log count / log Y = 0.3907
j = 11  k = 10  bands tried = 49  max endpoints =     19 (L = 1646)  count / Y^d_R = 0.4215  log count / log Y = 0.3862
j = 12  k = 11  bands tried = 49  max endpoints =     22 (L = 3624)  count / Y^d_R = 0.3452  log count / log Y = 0.3716
j = 13  k = 11  bands tried = 49  max endpoints =     37 (L = 4487)  count / Y^d_R = 0.4107  log count / log Y = 0.4007
j = 14  k = 12  bands tried = 49  max endpoints =     51 (L = 11966)  count / Y^d_R = 0.4004  log count / log Y = 0.4052
j = 15  k = 13  bands tried = 49  max endpoints =     81 (L = 31914)  count / Y^d_R = 0.4499  log count / log Y = 0.4227
j = 16  k = 14  bands tried = 49  max endpoints =     74 (L = 41449)  count / Y^d_R = 0.2907  log count / log Y = 0.3881
j = 17  k = 15  bands tried = 49  max endpoints =    117 (L = 133929)  count / Y^d_R = 0.3251  log count / log Y = 0.4041
j = 18  k = 16  bands tried = 49  max endpoints =    121 (L = 243353)  count / Y^d_R = 0.2378  log count / log Y = 0.3844
j = 19  k = 16  bands tried = 49  max endpoints =    272 (L = 401729)  count / Y^d_R = 0.3782  log count / log Y = 0.4257
j = 20  k = 17  bands tried = 49  max endpoints =    353 (L = 765826)  count / Y^d_R = 0.3472  log count / log Y = 0.4232
j = 21  k = 18  bands tried = 49  max endpoints =    405 (L = 1606916)  count / Y^d_R = 0.2818  log count / log Y = 0.4125
width 5: Lemma 3.2 windows above Z_m checked = 2944304, not a cell record or labels not a word = 0
width 5: windows below Z_m = 8686, not a cell record = 0
width 5: Z_m for m = 1, 6, 12, 18: 5.2, 161.0, 3544.8, 5317.3
--- width 8: d_R = 0.62041
j =  8  k =  7  bands tried = 47  max endpoints =     18 (L = 256)  count / Y^d_R = 0.5770  log count / log Y = 0.5212
j =  9  k =  8  bands tried = 47  max endpoints =     21 (L = 483)  count / Y^d_R = 0.4379  log count / log Y = 0.4880
j = 10  k =  9  bands tried = 47  max endpoints =     39 (L = 813)  count / Y^d_R = 0.5290  log count / log Y = 0.5285
j = 11  k = 10  bands tried = 47  max endpoints =     48 (L = 1534)  count / Y^d_R = 0.4235  log count / log Y = 0.5077
j = 12  k = 11  bands tried = 47  max endpoints =     67 (L = 3649)  count / Y^d_R = 0.3845  log count / log Y = 0.5055
j = 13  k = 11  bands tried = 47  max endpoints =    153 (L = 6502)  count / Y^d_R = 0.5712  log count / log Y = 0.5583
j = 14  k = 12  bands tried = 47  max endpoints =    209 (L = 12274)  count / Y^d_R = 0.5075  log count / log Y = 0.5505
j = 15  k = 13  bands tried = 47  max endpoints =    305 (L = 26008)  count / Y^d_R = 0.4818  log count / log Y = 0.5502
j = 16  k = 14  bands tried = 47  max endpoints =    424 (L = 61858)  count / Y^d_R = 0.4357  log count / log Y = 0.5455
j = 17  k = 15  bands tried = 47  max endpoints =    591 (L = 131072)  count / Y^d_R = 0.3950  log count / log Y = 0.5416
j = 18  k = 16  bands tried = 47  max endpoints =    813 (L = 196386)  count / Y^d_R = 0.3535  log count / log Y = 0.5371
j = 19  k = 16  bands tried = 47  max endpoints =   1628 (L = 494862)  count / Y^d_R = 0.4604  log count / log Y = 0.5615
j = 20  k = 17  bands tried = 47  max endpoints =   2514 (L = 1048576)  count / Y^d_R = 0.4625  log count / log Y = 0.5648
j = 21  k = 18  bands tried = 47  max endpoints =   3489 (L = 1664511)  count / Y^d_R = 0.4175  log count / log Y = 0.5604
width 8: Lemma 3.2 windows above Z_m checked = 3482588, not a cell record or labels not a word = 0
width 8: windows below Z_m = 0, not a cell record = 0
width 8: Z_m for m = 1, 6, 12, 18: 1.2, 38.4, 295.2, 442.8
```

### Frozen evidence reruns

Commands, run from the root of the checkout at the revision of 2026-11-30 at 02:41:32Z, which is the command line of `subject/evidence/_index.md`:

```
nice -n 19 uv run --no-sync python wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/main.py
nice -n 19 uv run --no-sync python wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/main.py --quick
```

- Full run: "ALL CHECKS PASS (33 checks)", exit 0, 70.6 s.
- `--quick`: "ALL CHECKS PASS (31 checks)", exit 0, 10.7 s.
- Every printed check line was `[ok]`.
- In the full run, the certificate lines were "R = 5: E_3 < 2^285 on 242 cells of length 120" and "R = 8: E_3 < 2^354 on 121 cells of length 120". The pinned maxima and the E_0 bit lengths were confirmed.

## Verdict

**refutation-failed.**

- The proof of all three clauses survived every commissioned attack. It is conditional on the finite-place rational Subspace theorem exactly as `subject/premises/subspace_theorem.md` states it, which is the condition the claim declares.
- The one consumed finite computation, the certificate E_3 < 2^(120 g_R) at block length 120 on every phase, holds by an independent exact recomputation along a structurally different route.
- No claim of the corpus is consumed.
- Findings F7 to F11 are points of presentation and precision outside the `statement:` field. None affects the validity of the proof or the truth of the statement.
