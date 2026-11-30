---
name: theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review/grade
title: "Grade of the refutation review of L13504, the endpoint count in bands of width five and eight: pass, refutation-failed"
desc: |
  Grade of the refutation-charge review of L13504, by a separately
  started fresh-context grader (Claude Opus 5.5): assignment and contract
  checks, a re-derivation of the weakest steps, reruns of the frozen
  evidence and of the reviewer's two programs, a third exact route to the
  certificate that agrees with the filed program cell by cell, rulings on
  eleven findings, and five corrections word for word, none of them in
  the statement field and none required. It corrects two points of the
  report's reasoning and names three defects of the assignment, each
  ruled immaterial. Grade pass; accepted verdict refutation-failed; tier
  1 asserted as of 2026-11-30, as a theorem conditional on the published
  theorem, on the six conditions it lists.
tags: []
sources: []
created: 2026-11-30T04:03:31Z
updated: 2026-11-30T04:03:31Z
---

# Grade of the refutation review of L13504, the endpoint count in bands of width five and eight: pass, refutation-failed

***

I have all the results. Writing the grade.

## Grader, independence, and what was read and run

- **Role.** I am a fresh-context grader. I am not the author and not the reviewer, and I was given only the grading assignment. Model: Claude Opus 5.5. I had no part in building the claim, its proof, its evidence, the review assignment or the report. The reviewer is the same model, working in its own separate fresh context. Its only input was its own assignment.
- **Read, in full.** `grading_assignment.md`, `assignment.md`, `contract.md`, `independence.md`, `report.md`, `handoff_reviewer.md.txt`, and every file of `subject/`: `statement.md`, `_proof.md`, `evidence/_index.md`, `evidence/main.py`, `evidence/harness.py` and `premises/subspace_theorem.md`.
- **Not read.** I opened no file of the frozen checkout and no other file of the repository. I read no other claim, including L13503, and made no web search.
- **Hand-off and exposure.** The message that handed me this assignment fixed the read set, the frozen checkout and its revision, the commands, the scratch folder and the operating rules. It carried no mathematical content. The organization's general coding and communication guidelines were in context; they say nothing about this claim. No other excluded material reached me.
- **Ran.** Every run was under `nice -n 19`, one at a time, with the frozen checkout's interpreter:
  - the frozen evidence in the frozen checkout at the revision of 2026-11-30 at 02:41:32Z, with and without `--quick`;
  - the reviewer's two programs in all four of the report's modes. I wrote them into the grader's scratch folder from the report's fenced blocks, and `extract_blocks.py` (below) confirmed they are byte-identical to those blocks;
  - my own programs `grader_certificate.py` and `compare_frozen.py` (below). `compare_frozen.py` loaded the extracted `subject/evidence/main.py`, with the extracted `subject/evidence/harness.py` standing in for `tools`.
- **Changes.** Nothing outside the grader's scratch folder was changed.

## 1. The assignment checked against `independence.md`

**Item by item.**

1. **Refutation charge.** Present (§1 and the closing attack list).
2. **Statement, convention and consumed rows.**
   - The `statement:` field is copied whole at the head of `subject/statement.md`.
   - The convention `[map: odd-point Syracuse map]` is named and defined.
   - **Consumed ledger rows: none. This is right.** I derived it from the frozen bytes. The proof page says it uses "no claim of the corpus". The only claim it links is L13503: once in the opening paragraph, as the origin of the method, and again in section 12, whose remarks "are not part of the claim". No consequence or schedule sentence in the statement field, the Statement section or the proof cites a claim.
   - **Published theorem: one.** The finite-place rational Subspace theorem, used once, in Lemma 6.1.
   - **Finite computation: one.** The certificate of section 4.
   - Beyond these, the proof uses only textbook facts: unique factorization, ln(1 + x) ≤ x, the entropy bound for binomial sums, Cauchy–Schwarz, Hölder, and orthogonality of characters modulo M.
3. **The exact subject.** The assignment gives four repository-relative paths and the freeze time 2026-11-30 02:41:32Z. The pinned revision is named in the hand-off message. The extraction follows the cut:
   - the `statement:` field and the card's Statement section (conventions and claim);
   - the proof page, whole;
   - the evidence page and program, with no `evidence/verify/` material and no sentence recounting a review;
   - the premise's statement, conventions, scope and read status.

   The card's standing, status, history and roadmap text and its tier are absent. The library page's list of consuming claims was cut.
4. **Contract and checklist.** Supplied whole, as `contract.md`.
5. **Durable home.** `evidence/verify/refutation_review/`, with instructions to preserve code and reasoning (§5).
6. **Dependency standing at filing.** §6 says nothing is consumed, and says what to do if another premise is found.
7. **Batch or second cycle.** Not applicable; §7 says this is a single claim in its first cycle.

**Exclusions.** Nothing excluded was supplied. The hand-off message holds only paths, the revision, the command, a scratch folder and operating rules. The attack list points at places in the frozen text. It asserts no step correct and brings in no material from outside the subject.

**Defects and rulings.** None of these needs a repaired assignment.

- **(a) A pointer to excluded text.** The Statement section ends "both named under Standing", which points to text outside the subject. No standing content travelled, and the `statement:` field itself names the theorem and the computation. **Immaterial.**
- **(b) An extra file.** The extraction adds the repository file `tools/core/harness.py`, which lies outside the four subject paths. It is a required input of the frozen program, the assignment names its role, and it holds no claim content. **Not a defect.**
- **(c) One phrase in the assignment.** Its last sentence speaks of "a statement that holds only for large Y". Read strictly, this presumes the statement is true. It means "asserted only for large Y", which is what the statement field says. The report shows no deference to it: it carries every attack to its end and reports the finite failure F5 as found. **Immaterial.**
- **(d) Linked pages not supplied.** `contract.md` links pages that were not supplied: the tier law, the evidence contract and approach vetting. Item 4 requires only this page, and the claim makes no statistical inference. **Immaterial to the review.** It limits what I can confirm about the tier law (section 6).

## 2. The report checked against the contract

The report is **complete and not void.**

- **Subject block.** It gives the role and independence facts, the four frozen paths and the freeze time, the claim's scope and convention, the independent reasoning, the code location and rerun commands.
- **Independence section.** It records separation, the allowed and read material, an unchanged subject, and the exposure (general guidelines only). It also discloses that the hand-off file was seen in a listing and not opened.
- **(a) Restatement.** Faithful. Quantifiers and dependencies are preserved: ρ, ε and Y_0 depend on R and η; δ and X_0 on R, σ and c.
- **(b) Checklist.** Every item has a verdict, with inapplicable items marked: the seven canonical modes, the repository's 2-adic addition, all twelve named patterns, and the two neighboring disciplines.
- **(c)–(e).** Three weakest steps are re-derived; the strongest attack is given with a finite witness; dependencies are covered.
- **Findings and attacks.** Findings F1 to F11 come with witnesses. "Attacks by section" answers every attack point the assignment listed.
- **Verdict.** Written in full.
- **Code.** Two programs in fenced blocks under their names, each with commands and outputs. There is a reproduction leg with both routes named and the bug classes argued.

**The report's reproducibility notes hold.** I reran every command. Every output line matched the report; only timings differ (9.5 s, 84 s, 49 s and 28 s here).

- The frozen evidence printed "ALL CHECKS PASS (33 checks)" in 58.9 s, and 31 checks with `--quick` in 8.4 s. That matches "about a minute" and "about ten seconds".
- The record counts were 81, 75, 60, 39, 32 and 16, and the path counts were 1632 and 3128, as the report says.

**Two corrections to the report's own reasoning.** Neither changes its verdict. The report stays filed unchanged; the corrections are recorded here.

- **(d) and F5.** The report says "the hypothesis of Lemma 6.1 fails: |w| reaches 99,624". The number 99,624 is the largest |w| over all quadruples of strings, so it shows that Lemma 7.1 (ii) fails at Y = 3^27. That lemma is what licenses Lemma 8.1's use of Lemma 6.1. But it is not why the report's own witness escapes. The witness has |w| = 12,816, which is within the bound Y^(−θ/2) min(P, D, M) ≈ 16,969.9, and its bin sums are equal. So it meets every displayed hypothesis of Lemma 6.1 except Y ≥ Y_1(4, 1/200). In the proof of Lemma 6.1, the size condition Y^(c/2) ≥ 4 fails, since 3^(27/400) < 4. The bound 4|w|/M on the product of the six absolute values is 5696/2187, which is above 1. The witness therefore shows only that Y_1(4, 1/200) > 3^27. The conclusion stands: this is not a counterexample.
- **F9.** The leg "R = 8: every cap is 2" can fail if the floor routine is faulty, as the report itself says. The leg "8/3 + 1/10 < 4" is a fixed comparison of constants, like "2^285 < 3^180", which the report accepts.

**Byte identity of the extraction.** Neither the reviewer nor I could compare the extraction with the frozen checkout's bytes without opening the checkout. The evidence is consistent with identity:

- the frozen run prints the extracted program's check names and counts;
- it confirms the pinned values that are written in the extracted program;
- the per-cell digest computed from the extracted program equals the digest from my own route (section 3.2).

## 3. My own checks

### 3.1 The weakest steps, re-derived

**1. Clean blocks, phases and cells (Lemma 3.2 and the cuts).**

- In a clean block in the band [L, RL), with values y_0, ..., y_m all at least Z_m, put w_i = log2(y_i / L). Then w_(i+1) = w_i + α + δ_i − e_i, with 0 < δ_i ≤ 1/(3 y_i ln 2).
- So w_i = φ_0 + iα + c_i − S_i, where the c_i are partial sums of the δ_j. They increase, and c_m ≤ m/(3 Z_m ln 2) < γ_m.
- The data of time i depend on the single real φ_0 + c_i. These data are the floor of w_i (which enters the advances a_(i−1) and a_i) and the true cap at site i.
- Each datum of time i is a right-continuous step function of the phase, and it jumps only at the cuts of time i.
- All the phases φ_0 + c_i lie in [φ_0, φ_0 + c_m]. That interval is shorter than the least gap between cuts, so it holds at most one cut κ other than φ_0. Data of times other than κ's time are constant on the interval. At κ's time s, the data at φ_0 + c_s equal the data at φ_0 or the data at κ. So φ_0 or κ reproduces every datum.
- At length 120, the cuts include every point where a record datum can jump: floor cuts of times 0 to 120 and cap cuts of times 0 to 119. They also include one unused cap cut, of time 120. So the record is constant on each half-open cell, and the 242 + 121 cells give every record of a phase.
- My walk around the circle and the frozen program agree on the unused cut. At width 5, cell 27 opens at the cap cut of time 120 and repeats the record of cell 26. It is the only repeat.

**2. From equal bin sums to (8.1) (Lemmas 7.1 and 6.1).**

- Equal bin sums give ||D'w/P|| < 2/M.
- If w ≠ 0, let u be the least absolute residue of D'w modulo P, and v = (Du − w)/P. Then (x, y) = (Du, Pv) has x ≠ 0 and y ≠ 0, because |w| < P and |w| < D.
- The six absolute values multiply to at most |u||w|/P ≤ 4|w|/M ≤ 4 Y^(−θ/2). The vector's norm is at most PD ≤ Y^4.
- The theorem is applied once, to one fixed system: places {∞, 2, 3}; forms x and x − y at ∞; x and y at 2 and at 3; exponent θ/16. So its finite list of lines depends on θ only.
- The data P, D, M, w and Y enter only through the solution vector.
- On a line y = λx we get |1 − λ| = |w|/|x| ≤ |w|/D ≤ Y^(−θ/2). The case λ = 1 gives w = 0. The finitely many other values of λ are bounded away from 1.
- The premise file allows vectors that are not primitive, and uses the maximum norm and the weak inequality, exactly as here.
- Lemma 7.1 supplies the size of |w|. The record fixes the coefficients 2^(A_i − A_s + 2), and (7.2) puts each within a factor Y^(±2ρ) of 4 · 3^(i−s) (up to the constants 1/4 and 8).
- The three exponents 2ρ − 2θ, 2ρ − θ and 4ρ − θ are all at most −4θ/5 when ρ ≤ θ/20. Also PD ≤ 288 Y^(8/3 + 2ρ).

**3. The count after (8.1), and which quantity the certificate must bound (Lemmas 8.1 and 4.2).**

- B is the sum over the units [u, v) of 3^(t−v) 2^(A_u − A_s + 2) C_unit.
- Fix the strings on the units to the right of [u, v), and reduce (8.1) modulo 3^(t−u). The units to the left vanish. The units to the right contribute T, which must be divisible by 3^(t−v). Then ΔC_unit lies in one class modulo 3^(v−u), and that class is arbitrary, not zero.
- So the certificate must bound the quadruples of words in an arbitrary class modulo 3^120. Lemma 4.2 reduces that to the class 0, which is E_3, by Cauchy–Schwarz. The integer-equality count E_0 would not do. I confirmed that E_0 < E_3 on every one of the 363 cells.
- The product over the units is at most (2^(120 g_R))^(r/120) · 81^(m'(εk + 1)).

**4. Clause (b): the window count.**

- The potential p rises only on edges that have an end outside U, and by at most 4 per edge. There are at most 2 D_0 such edges.
- So the total variation is at most 16 D_0 + log2 X, and there are at most 10 D_0 + log2 X bad edges.
- Each edge lies in at most k_max windows. Counting (not probability) then shows that at most K(D_0 + log2 X) windows are not good, with K depending on σ, ρ and ε.
- A good window keeps every value within a factor 2^((ρ/2) log2 Y_t + 4) of Y_t, so inside [Y_t^(1−ρ), Y_t^(1+ρ)] for large X. It has at most ε k_t bad edges, so it is admissible.
- Good windows have distinct endpoints. Clause (a) and a geometric sum bound them by K' X^(d_R + η).
- With δ = 1/(2(K + 1)), the inequality contradicts N ≥ c X^σ for large X.

**Other steps checked line by line, all holding.**

- **Section 2.** Lemma 2.1: the labels cancel on every edge, including when the advance is −1. Also (2.1), the factor 4 in (2.2), and Lemma 2.2, which applies once Y > 512. Lemma 2.3 holds for k ≥ 5, since (3α/2)(1/4) = 0.594.
- **Section 3.** Lemma 3.1, using α + δ_i ∈ (1, 2].
- **Section 4.** Lemma 4.1: the recursion for G_i, the divisibility 3^(m−i) | G_i, and |H_i| < 4(m − i).
- **Section 5.** Lemma 5.1 (ii):
  - the marked sets number at most Σ_(j ≤ εk) binom(k, j) ≤ 2^(H2(ε)k), because blocks inject into positions;
  - each unmarked block has one of at most 2(m' + 1) records;
  - the binomial bound for the other positions increases with l.
- **Section 7.** The pieces are disjoint, k − 4r ≤ 8d + 3, and (7.1) holds modulo 3^t.
- **Section 9.**
  - Lemma 9.1: Fourier inversion, Hölder with four exponents 4, and orthogonality.
  - Lemma 9.2: at most 13 residues, the factor 39, and every endpoint counted at least once.
  - Proof of clause (a): the constants are (8α − 2g_5)/α = 5.003, (8α − 2g_8)/α = 4.278, 4/(3α) = 0.841 and log2 81 = 6.34. The total is at most d_R + 3η/4.
- **Clause (c).** The interval (z/2, 5z) holds at most four powers of 2. Also d_5 + 1/4000 = 0.499736 < 0.4998, and K(n − Kα) ≤ K²/(3z ln 2).
- **The statement.** The `statement:` field and the Statement section say the same thing.

**Reading of one statement sentence.** The field's sentence "No threshold is effective" is a scope disclaimer: no threshold is claimed to be effective. The report reads it the same way in its part (a). Read as a theorem saying no effective threshold exists, it would be unproved, but nothing supports that reading. I require no change. Any change to this sentence would be a change to the `statement:` field.

### 3.2 The certificate

**The reviewer's leg is independent of the frozen program.**

It differs in structure on every axis where a bug could hide:

| Axis | Frozen program | Reviewer |
|---|---|---|
| Direction | Backward | Forward |
| Divisibility test | By 3 | By 2^a |
| Start | Carry 0 at site m | Every carry at site 0 |
| Label state | Unordered pairs with multiplicity weights | 81 ordered label tuples |
| Arithmetic | Python integers | Residues modulo primes near 2^61, joined by the Chinese remainder theorem, with a float run as the bound |
| Cell representative | Left end | Midpoint |

**What the two legs share, and how each shared part is checked.**

- Both use the page's definitions of record, word and chart. Re-derivation 3 above confirms these are what Lemma 8.1 needs.
- Both use the carry characterization of Lemma 4.1. The reviewer validated it against direct enumeration of pair sums modulo 3^m on all 195 records of length up to 10; I reran that.
- The reviewer's truncation bound Bd_i is correct. It is the bound on |G_i| divided by 3^(m−i).
- The CRT value is exact. The float run adds only nonnegative numbers, so its error is tiny against the factor 4 of margin in the product of the primes, and the program asserts the agreement.

**It covers every case.** The leg computes E_3, the congruence count, on all 242 cells at width 5 and all 121 at width 8, at length 120. It prints "E_3 < 2^bits on every cell: True" for both widths. That the cells cover every phase follows from the cut argument (re-derivation 1). The three-point constancy test is only a sanity check.

**My third route (`grader_certificate.py`).**

- **Records.** I generate the cuts by the recursion u → u/3, doubled back into [1, 2). I evaluate the record directly only at u = 1. Every other cell's record comes from walking once around the circle: a floor cut of time i raises f_i and sets cap i to 2; a cap cut of time i sets cap i to 1. Afterwards I compare every walked record with a direct evaluation at the cell's left end.
- **Count.** A meet in the middle at site 60, in exact Python integers. A forward pass with the 2-adic step runs over sites 0 to 59. A backward pass with the 3-adic step runs from carry 0 at site 120. The two are joined on the carry and the four labels.
- **No a priori carry bound.** The forward pass keeps only carries from which carry 0 at site 120 can be reached at all. That set is computed without labels, so the truncation cannot drop a valid quadruple.
- **Validation.** The join equals direct enumeration of pair sums on all 162 records of length 1 to 9, at both widths.

**Results.**

- At width 5: 242 cells, all with E_3 < 2^285. The largest is the pinned integer, at cell 36, left end 65536/59049, with 1000 · E_3 // 2^285 = 947 and E_3 ≥ 2^284. The largest E_0 has 284 bits.
- At width 8: 121 cells, all with E_3 < 2^354. The largest is the pinned integer, at cell 120. The largest E_0 has 350 bits.
- The per-cell SHA-256 digests over the lines "index u E_0 E_3" are identical to those of the frozen program's own `pair_moments` on its own cells:
  - width 5: (digest removed at filing);
  - width 8: (digest removed at filing).

So my route and the frozen program agree on all 363 cells, value by value. The reviewer's route agrees with both on every printed quantity: the maxima and their cells, the minima, the E_0 bit lengths, and every cell below the bound.

**Why one bug cannot pass through my route unseen.** A wrong record generator shows up against the direct evaluation. A wrong carry step in either direction breaks the small-m agreement and the digest. Truncation by reachability is lossless.

### 3.3 The finite-size witness of F5

I recomputed it on my own: Y = 3^27, piece [10, 17), M = 19683, P = 3^17, D = 2^43.

- The bins are [17980, 1706, 858, 18828]; both pair sums are 19686, and w = −12816.
- The witness itself lies within the Lemma 6.1 bound on |w|.
- The largest |w| over all quadruples of strings is 99,624, which is outside that bound.

Section 2 states what this shows.

## 4. Rulings on the findings

**The grade depends on no correction.** Every correction below is optional, and none lies in the `statement:` field. No change to any program is required. Each correction, if made, must use exactly the words given (the line breaks may be rewrapped) and must be disclosed on the card as a place where the current text differs from the reviewed text.

- **F1. Accepted.** The certificate holds on every cell at both widths. My route and the frozen program confirm it per cell. "About 0.947" truncates 0.947712 and needs no change.
- **F2. Accepted.** The frozen `pair_moments` returns as E_3 the total over all surviving final carries, which is the congruence count, and returns E_0 at carry 0. My route computes the congruence count directly, and it agrees.
- **F3. Accepted** as supporting evidence only. Its Z_m is computed in floating point, and the finding bears no load. The output reproduced exactly.
- **F4. Accepted.** The output reproduced exactly.
- **F5. Accepted**, with the correction to its reasoning given in section 2: the witness meets the bound on |w|, and what fails at Y = 3^27 is the size condition Y ≥ Y_1. It is not a refutation, because nothing is asserted at that size. No change to the reviewed text.
- **F6. Accepted** as consistent with the claim but not evidence for it, as the report says.
- **F7. Accepted.** At width 5 no record has a first advance of 1 and a cap of 2 at time 1, since then frac(φ + α) ≥ α − 1 > log2(5/4). The record does occur at width 8. The width-5 example (000, 112) against (200, 200), with chart sum 130, checks by hand. **Optional correction**, in `wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/_proof.md`, section 4. Old:
  ```
  sites with first advance 1 and both caps 2: the words with labels `00`
  ```
  New:
  ```
  sites with first advance 1 and both caps 2, a record that occurs only at
  width 8: the words with labels `00`
  ```
- **F8. Accepted; harmless**, because R is fixed throughout. **Optional correction**, same file, section 3. Old:
  ```
  cuts of length m, and fix a real `Z_m >= 1` with
  ```
  New:
  ```
  cuts of length m, which depends on m and on R, and fix a real
  `Z_m >= 1` with
  ```
- **F9. Accepted**, with the nuance given in section 2. None of these points bears on the verdict, and no program change is required. **Optional correction**, in `wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/_index.md`, item 6. Old:
  ```
  6. Lemma 2.1 with three labels on every path of 12 steps from an odd
     start below `2^13` in two band systems, one of each width: the
  ```
  New:
  ```
  6. Lemma 2.1 with three labels on every path of 12 steps from an odd
     start below `2^13` that lies in a band of one of two band systems,
     one of each width: the
  ```
- **F10. Accepted.** The section 12 statements about L13503 and about seeds that are not integers lie outside both read sets. They are in remarks that are "not part of the claim" and bear no load. I did not check them either. No change required; the integrator may check them against L13503's card.
- **F11. Accepted.**
  - The slack between 2/M and 4/M is harmless.
  - "Every threshold comes through Y_1(4, theta/2)" is loose but true in substance, and needs no change.
  - The "Other widths" remark needs the constant rescaled. **Optional correction**, in `_proof.md`, section 12. Old:
    ```
    clause (b) for `R = 5`, with `5X` in place of X, covers every union of
    ```
    New:
    ```
    clause (b) for `R = 5`, with `5X` in place of X and `c 5^(-sigma)` in
    place of c, covers every union of
    ```
    And, in the same paragraph, old:
    ```
    `R = 8` covers `R' <= 8` with a factor 16.
    ```
    New:
    ```
    `R = 8`, with `8X` in place of X and `c 8^(-sigma)` in place of c,
    covers `R' <= 8` with a factor 16.
    ```

## 5. Grade

**pass.** The accepted verdict is **refutation-failed**.

- The assignment meets `independence.md`; no defect is material.
- The report meets the whole contract.
- The proof of clauses (a), (b) and (c) survives the commissioned attacks and my own re-derivations.
- The one finite computation it consumes holds on every cell. Three exact, structurally different routes agree on it, and two of them agree cell by cell.

## 6. Tier

I assert **tier 1 for L13504 as of 2026-11-30**, under these conditions:

1. **The published theorem.** The claim is proved conditionally on the finite-place rational Subspace theorem exactly as the library's premise file states it. The library's read status is: statement checked against the page image; the classical theorem imported; its proof not verified. The card's standing text must state this condition. It must not present clauses (a) to (c) as unconditional. It must also say that no threshold is effective and nothing is asserted at an explicit size.
2. **The frozen subject.** The tier covers the four paths as frozen on 2026-11-30 at 02:41:32Z. Any change to the `statement:` field makes a new subject that this record does not cover. The optional corrections of section 4 keep the acceptance only if each is made exactly as given and disclosed on the card. Any other change to the reviewed bytes falls outside this acceptance.
3. **No consumed claim.** The card's dependencies list no claim of the corpus. If one is found, the tier waits until part (e) is read again against it.
4. **Filing.** The report and its two programs, this grade, and the three programs below are filed unchanged in the claim's verification home, and their rerun commands work as given.
5. **The card's standing text.** I could not read it. The integrator must check that it carries the verdict refutation-failed in full, cites this grade, and names the reviewer and the grader by role and model (both Claude Opus 5.5, in separate fresh contexts).
6. **The tier law.** Any requirement of the tier law that this folder does not show, such as its clean-checkout gate, must be met at integration.

## Programs this grade relies on

Commands are given from the repository root, for the programs filed in `wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review/` beside the report and the reviewer's programs. I ran the same bytes from the grader's scratch folder, with the frozen checkout's interpreter, against the extracted subject.

### `extract_blocks.py`

Command:

```
nice -n 19 .venv/bin/python -I wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review/extract_blocks.py wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review/report.md wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review
```

````python
"""Compare the grader's transcriptions with the python blocks of report.md."""

import sys
from pathlib import Path

report = Path(sys.argv[1]).read_text()
scratch = Path(sys.argv[2])
blocks = []
lines = report.split('\n')
i = 0
while i < len(lines):
    if lines[i].strip() == '```python':
        j = i + 1
        while lines[j].strip() != '```':
            j += 1
        blocks.append('\n'.join(lines[i + 1:j]) + '\n')
        i = j
    i += 1
print('python blocks:', len(blocks))
for name, block in zip(('certificate_forward.py', 'finite_model.py'), blocks, strict=True):
    path = scratch / name
    if path.exists():
        print(name, 'identical to report block:', path.read_text() == block)
    else:
        print(name, 'not yet written')
````

Output (exit 0):

```
python blocks: 2
certificate_forward.py identical to report block: True
finite_model.py identical to report block: True
```

### `grader_certificate.py`

Commands:

```
nice -n 19 .venv/bin/python -I wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review/grader_certificate.py small
nice -n 19 .venv/bin/python -I wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review/grader_certificate.py cert 5
nice -n 19 .venv/bin/python -I wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review/grader_certificate.py cert 8
nice -n 19 .venv/bin/python -I wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review/grader_certificate.py witness
```

```python
#!/usr/bin/env python3
"""Grader's recomputation of the L13504 certificate by a third route.

Definitions are those of sections 3 and 4 of the proof page. A phase is
u = 2^phi in [1, 2). Its record of length m has floors f_i = floor(log2(u 3^i)),
advances a_i = f_(i+1) - f_i and caps c_i = 2 when 4 u 3^i < R 2^(f_i), else 1.
A word is b_0..b_(m-1) in {0, 1, 2} with b_i <= c_i and b_(i+1) < b_i + a_i;
its tolls are 4, 2, 1 and its chart is C = sum 3^(m-1-i) 2^(A_i) t_i.
E_3 counts ordered quadruples of words with C_1 + C_2 = C_3 + C_4 modulo 3^m,
E_0 those with equality of integers.

Route.
* Records: the cuts are generated by the recursion u -> u / 3, doubled back
  into [1, 2), from u = 1 (floor cuts) and u = 5/4 (cap cuts, width 5).
  The record is evaluated directly at u = 1 only; every other cell's record
  is obtained by walking once around the circle and updating the record at
  each cut (a floor cut of time i raises f_i by one and sets cap i to 2; a
  cap cut of time i sets cap i to 1). Afterwards every walked record is
  compared with a direct evaluation at the cell's left end.
* Count: meet in the middle at site h = m // 2, in exact Python integers.
  The carries are those of Lemma 4.1: H_m = 0 and 3 H_i + Delta_i =
  2^(a_i) H_(i+1). A forward pass over sites 0..h-1 starts from every
  admissible H_0 (E_3) or from H_0 = 0 (E_0); a backward pass over sites
  m-1..h starts from H_m = 0; the two are joined on H_h and the four labels
  at site h-1. The forward pass keeps only carries from which carry 0 at
  site m is reachable at all (a label-free reachability set), so no
  a priori bound on the carries is used.
* Check: the join is compared with direct enumeration of the words and of
  their pair sums on every cell of every length 1..9, both widths.

Modes:
  small        join against enumeration, every cell, m = 1..9
  cert R       every cell at m = 120 for width R (5 or 8): the summary, and a
               digest of the per-cell values for comparison with other routes
  witness      the bin-sum example of the review at Y = 3^27

Usage: nice -n 19 <checkout>/.venv/bin/python -I grader_certificate.py MODE
"""

from __future__ import annotations

import hashlib
import sys
from fractions import Fraction
from itertools import product

import numpy as np

TOLL = (4, 2, 1)
LABELS = list(product(range(3), repeat=4))
DELTA = np.array([TOLL[p] + TOLL[q] - TOLL[r] - TOLL[s] for p, q, r, s in LABELS])
TOP = np.array([max(x) for x in LABELS])
DELTA_VALUES = sorted(set(DELTA.tolist()))


# ------ records by walking around the circle


def normalized(u: Fraction) -> Fraction:
    """Return u times the power of 2 that puts it in [1, 2)."""
    while u < 1:
        u *= 2
    while u >= 2:
        u /= 2
    return u


def cut_events(m: int, width: int) -> list[tuple[Fraction, str, int]]:
    """Return the cuts of length m as (u, kind, time), sorted by u."""
    events = []
    seeds = [('floor', Fraction(1))]
    if width == 5:
        seeds.append(('cap', Fraction(5, 4)))
    for kind, u in seeds:
        for i in range(m + 1):
            events.append((u, kind, i))
            u = normalized(u / 3)
    events.sort()
    assert len({u for u, _, _ in events}) == len(events), 'two cuts coincide'
    return events


def direct_record(u: Fraction, m: int, width: int) -> tuple[tuple, tuple]:
    """Return (advances, caps) of u by direct exact evaluation."""
    p, q = u.numerator, u.denominator
    floors = []
    for i in range(m + 1):
        f = (3**i).bit_length() - 1
        if p * 3**i >= q << (f + 1):
            f += 1
        floors.append(f)
    advances = tuple(floors[i + 1] - floors[i] for i in range(m))
    caps = tuple(2 if 4 * p * 3**i < (width * q) << floors[i] else 1 for i in range(m))
    return advances, caps


def walked_records(m: int, width: int) -> list[tuple[Fraction, tuple, tuple]]:
    """Return [(left end, advances, caps)] for every cell, by the walk."""
    events = cut_events(m, width)
    assert events[0][0] == 1
    floors = [(3**i).bit_length() - 1 for i in range(m + 1)]
    caps = [2 if 4 * 3**i < width << floors[i] else 1 for i in range(m + 1)]
    out = []
    for u, kind, i in events:
        if u > 1:
            if kind == 'floor':
                floors[i] += 1
                caps[i] = 2
            else:
                caps[i] = 1
        advances = tuple(floors[j + 1] - floors[j] for j in range(m))
        out.append((u, advances, tuple(caps[:m])))
    return out


# ------ the count: meet in the middle


def reachable(advances: tuple) -> list[set]:
    """Return R_0..R_m: carries from which carry 0 at site m is reachable."""
    m = len(advances)
    sets = [set() for _ in range(m + 1)]
    sets[m] = {0}
    for i in range(m - 1, -1, -1):
        scale = 1 << advances[i]
        sets[i] = {
            (scale * h - d) // 3
            for h in sets[i + 1]
            for d in DELTA_VALUES
            if (scale * h - d) % 3 == 0
        }
    return sets


def forward_transfer(x: np.ndarray, advance: int, cap_next: int) -> np.ndarray:
    """Move the four labels from site i to site i + 1, word by word."""
    for axis in range(1, 5):
        old = [np.take(x, b, axis=axis) for b in range(3)]
        everything = old[0] + old[1] + old[2]
        if advance == 1:
            new = [everything, old[1] + old[2], old[2]]
        else:
            new = [everything, everything, old[1] + old[2]]
        if cap_next == 1:
            new[2] = np.zeros_like(new[2])
        x = np.stack(new, axis=axis)
    return x


def backward_transfer(x: np.ndarray, advance: int) -> np.ndarray:
    """Sum the labels at site j over those allowed after the labels at j - 1."""
    for axis in range(1, 5):
        old = [np.take(x, b, axis=axis) for b in range(3)]
        everything = old[0] + old[1] + old[2]
        if advance == 1:
            new = [old[0], old[0] + old[1], everything]
        else:
            new = [old[0] + old[1], everything, everything]
        x = np.stack(new, axis=axis)
    return x


def carry_map(x, lo, dst_set, rule):
    """Apply a carry rule label group by label group; return (array, lo)."""
    dst_lo = min(dst_set)
    size = max(dst_set) - dst_lo + 1
    member = np.zeros(size, dtype=bool)
    member[[h - dst_lo for h in dst_set]] = True
    out = np.zeros((size, 81), dtype=object)
    flat = x.reshape(x.shape[0], 81)
    hs = np.arange(lo, lo + x.shape[0], dtype=np.int64)
    for d in DELTA_VALUES:
        group = np.flatnonzero(DELTA == d)
        ok, dst = rule(hs, d)
        idx = dst - dst_lo
        ok &= (idx >= 0) & (idx < size)
        ok[ok] = member[idx[ok]]
        src = np.flatnonzero(ok)
        if src.size:
            out[np.ix_(idx[src], group)] = flat[np.ix_(src, group)]
    return out.reshape(size, 3, 3, 3, 3), dst_lo


def count(advances: tuple, caps: tuple, all_starts: bool) -> int:
    """Return E_3 (all_starts) or E_0 by the meet in the middle."""
    m = len(advances)
    h = max(1, m // 2)
    sets = reachable(advances)
    allowed0 = (TOP <= caps[0]).reshape(3, 3, 3, 3)
    # forward pass over sites 0..h-1
    starts = sorted(sets[0]) if all_starts else [0]
    if not all_starts and 0 not in sets[0]:
        return 0
    lo = starts[0]
    fwd = np.zeros((starts[-1] - lo + 1, 3, 3, 3, 3), dtype=object)
    for h0 in starts:
        fwd[h0 - lo][allowed0] = 1
    for i in range(h):
        a = advances[i]

        def rule(hs, d, a=a):
            num = 3 * hs + d
            return num % (1 << a) == 0, num >> a

        fwd, lo = carry_map(fwd, lo, sets[i + 1], rule)
        if i < h - 1:
            fwd = forward_transfer(fwd, a, caps[i + 1])
    # backward pass over sites m-1..h: state Bt_j[H_j, labels at j - 1]
    blo = 0
    bwd = np.ones((1, 3, 3, 3, 3), dtype=object)
    for j in range(m - 1, h - 1, -1):
        a = advances[j]

        def rule(hs, d, a=a):
            num = hs * (1 << a) - d
            return num % 3 == 0, num // 3

        bwd, blo = carry_map(bwd, blo, sets[j], rule)
        capped = (TOP > caps[j]).reshape(3, 3, 3, 3)
        bwd[:, capped] = 0
        bwd = backward_transfer(bwd, advances[j - 1])
    # join on the carry at site h and the labels at site h - 1
    total = 0
    for k in range(fwd.shape[0]):
        b = k + lo - blo
        if 0 <= b < bwd.shape[0]:
            total += int(np.sum(fwd[k] * bwd[b]))
    return total


# ------ direct enumeration


def enumerate_words(advances: tuple, caps: tuple) -> list[tuple]:
    """Return every word of the record."""
    words = [()]
    for i in range(len(advances)):
        words = [
            w + (b,)
            for w in words
            for b in range(caps[i] + 1)
            if i == 0 or b < w[-1] + advances[i - 1]
        ]
    return words


def enumerated(advances: tuple, caps: tuple) -> tuple[int, int]:
    """Return (E_0, E_3) from the pair sums of the enumerated words."""
    m = len(advances)
    partial = [0]
    for a in advances:
        partial.append(partial[-1] + a)
    charts = [
        sum(3 ** (m - 1 - i) * 2 ** partial[i] * TOLL[w[i]] for i in range(m))
        for w in enumerate_words(advances, caps)
    ]
    exact, modular = {}, {}
    for x in charts:
        for y in charts:
            exact[x + y] = exact.get(x + y, 0) + 1
            modular[(x + y) % 3**m] = modular.get((x + y) % 3**m, 0) + 1
    return sum(n * n for n in exact.values()), sum(n * n for n in modular.values())


# ------ modes


def mode_small() -> None:
    """Compare the join with enumeration on every cell of length 1..9."""
    records = mismatches = 0
    for m in range(1, 10):
        for width in (5, 8):
            cells = walked_records(m, width)
            assert len(cells) == (2 if width == 5 else 1) * (m + 1)
            for left, adv, cap in cells:
                assert (adv, cap) == direct_record(left, m, width)
                got = (count(adv, cap, False), count(adv, cap, True))
                if got != enumerated(adv, cap):
                    mismatches += 1
                    print('MISMATCH', m, width, left, got, enumerated(adv, cap))
                records += 1
    print(f'small: join = enumeration on {records} records of length 1..9; '
          f'mismatches {mismatches}')


def mode_cert(width: int) -> None:
    """Compute E_0 and E_3 on every cell at m = 120 and summarize them."""
    m = 120
    bits = {5: 285, 8: 354}[width]
    cells = walked_records(m, width)
    same_as_direct = all((adv, cap) == direct_record(u, m, width) for u, adv, cap in cells)
    repeats = [j for j in range(1, len(cells)) if cells[j][1:] == cells[j - 1][1:]]
    print(f'R = {width}: {len(cells)} cells; walked records equal direct records at '
          f'the left ends: {same_as_direct}; advances in (1, 2): '
          f'{all(set(adv) <= {1, 2} for _, adv, _ in cells)}')
    print(f'R = {width}: cells whose record repeats the previous cell: {repeats}')
    digest = hashlib.sha256()
    rows = []
    for index, (u, adv, cap) in enumerate(cells):
        e0, e3 = count(adv, cap, False), count(adv, cap, True)
        rows.append((e3, index, u, e0))
        digest.update(f'{index} {u} {e0} {e3}\n'.encode())
    e3max, imax, umax, _ = max(rows)
    e3min, imin, _, _ = min(rows)
    print(f'R = {width}: E_3 < 2^{bits} on every cell: {all(r[0] < 1 << bits for r in rows)}')
    print(f'R = {width}: largest E_3 = {e3max} at cell {imax}, left end {umax}')
    print(f'R = {width}: largest E_3 >= 2^{bits - 1}: {e3max >= 1 << (bits - 1)}; '
          f'1000 * largest E_3 // 2^{bits} = {1000 * e3max >> bits}')
    print(f'R = {width}: smallest E_3 has {e3min.bit_length()} bits, at cell {imin}')
    print(f'R = {width}: largest E_0 has {max(r[3] for r in rows).bit_length()} bits; '
          f'E_0 < E_3 on every cell: {all(r[3] < r[0] for r in rows)}')
    print(f'R = {width}: sha256 of the lines "index u E_0 E_3" = {digest.hexdigest()}')


def mode_witness() -> None:
    """Recompute the review's bin-sum example at Y = 3^27, theta = 1/100."""
    n, k, d = 27, 36, 1
    r = k // 4 - 2 * d
    s = k // 4 + d
    t = s + r
    q, big_m = 3**k, 3 ** (k - n)
    adv, _ = direct_record(Fraction(13, 10), k, 8)
    partial = [0]
    for a in adv:
        partial.append(partial[-1] + a)
    p_mod = 3**t
    dexp = partial[k] - partial[s] + 2
    d_inv = pow(2**dexp, -1, p_mod)

    def numerator(tolls):
        return sum(3 ** (t - 1 - i) * 2 ** (partial[i] - partial[s] + 2) * x
                   for i, x in zip(range(s, t), tolls, strict=True))

    def bin_of(b):
        return d_inv * b % p_mod * big_m // p_mod

    strings = [(1, 1, 1, 1, 1, 1, 4), (2, 4, 4, 2, 2, 2, 1),
               (4, 4, 4, 4, 4, 1, 1), (1, 4, 1, 1, 2, 1, 1)]
    nums = [numerator(x) for x in strings]
    bins = [bin_of(b) for b in nums]
    w = nums[0] + nums[1] - nums[2] - nums[3]
    spread = 2 * (numerator((4,) * r) - numerator((1,) * r))
    # the bound Y^(-theta/2) min(P, D, M) with Y = 3^27, theta = 1/100:
    # |w| <= bound iff |w|^200 * 3^27 <= min(P, D, M)^200
    least = min(p_mod, 2**dexp, big_m)
    print(f'witness: q = 3^{k}, M = {big_m} (= ceil(q / Y): {-(-q // 3**n) == big_m}), '
          f'piece [{s}, {t}), P = 3^{t}, D = 2^{dexp}')
    print(f'witness: bins {bins}, bin sums {bins[0] + bins[1]} and {bins[2] + bins[3]}, '
          f'w = {w}')
    print(f'witness: |w| <= Y^(-theta/2) min(P, D, M): '
          f'{abs(w) ** 200 * 3**n <= least**200}; '
          f'largest |w| over all quadruples of strings = {spread}, within it: '
          f'{spread ** 200 * 3**n <= least**200}')
    print(f'witness: 4 |w| / M = {Fraction(4 * abs(w), big_m)} '
          f'(the inequality of the theorem needs it below 1); '
          f'Y^(c/2) >= 4 with c = theta/2 needs 3^(27/400) >= 4: {3**27 >= 4**400}')


def main() -> int:
    """Dispatch on the mode."""
    if sys.argv[1] == 'small':
        mode_small()
    elif sys.argv[1] == 'cert':
        mode_cert(int(sys.argv[2]))
    elif sys.argv[1] == 'witness':
        mode_witness()
    return 0


if __name__ == '__main__':
    sys.exit(main())
```

Output of `small` (exit 0, 9.3 s):

```
small: join = enumeration on 162 records of length 1..9; mismatches 0
```

Output of `cert 5` (exit 0, 59 s):

```
R = 5: 242 cells; walked records equal direct records at the left ends: True; advances in (1, 2): True
R = 5: cells whose record repeats the previous cell: [27]
R = 5: E_3 < 2^285 on every cell: True
R = 5: largest E_3 = 58914920097602107964115543713264593275747015111776837750801367457801046386958563496192 at cell 36, left end 65536/59049
R = 5: largest E_3 >= 2^284: True; 1000 * largest E_3 // 2^285 = 947
R = 5: smallest E_3 has 282 bits, at cell 90
R = 5: largest E_0 has 284 bits; E_0 < E_3 on every cell: True
R = 5: sha256 of the lines "index u E_0 E_3" = (digest removed at filing)
```

Output of `cert 8` (exit 0, 40 s):

```
R = 8: 121 cells; walked records equal direct records at the left ends: True; advances in (1, 2): True
R = 8: cells whose record repeats the previous cell: []
R = 8: E_3 < 2^354 on every cell: True
R = 8: largest E_3 = 28765779958668464431614633014049378120807969247079182601200057413993087798932797625953048591020876494573471 at cell 120, left end 38685626227668133590597632/19383245667680019896796723
R = 8: largest E_3 >= 2^353: True; 1000 * largest E_3 // 2^354 = 783
R = 8: smallest E_3 has 352 bits, at cell 0
R = 8: largest E_0 has 350 bits; E_0 < E_3 on every cell: True
R = 8: sha256 of the lines "index u E_0 E_3" = (digest removed at filing)
```

Output of `witness` (exit 0):

```
witness: q = 3^36, M = 19683 (= ceil(q / Y): True), piece [10, 17), P = 3^17, D = 2^43
witness: bins [17980, 1706, 858, 18828], bin sums 19686 and 19686, w = -12816
witness: |w| <= Y^(-theta/2) min(P, D, M): True; largest |w| over all quadruples of strings = 99624, within it: False
witness: 4 |w| / M = 5696/2187 (the inequality of the theorem needs it below 1); Y^(c/2) >= 4 with c = theta/2 needs 3^(27/400) >= 4: False
```

### `compare_frozen.py`

Command (it loads the frozen evidence program, with the repository harness as `tools`):

```
nice -n 19 .venv/bin/python -I wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review/compare_frozen.py wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/main.py tools/core/harness.py
```

```python
#!/usr/bin/env python3
"""Digest of the frozen program's per-cell E_0 and E_3, for comparison.

Loads the frozen evidence program with the repository harness standing in
for the package `tools`, computes its pair_moments on every cell at length
120 for both widths, and prints the SHA-256 of the lines "index u E_0 E_3",
in the format of grader_certificate.py. Also names the cut that opens each
width-5 cell whose record repeats the previous cell's.

Usage: nice -n 19 <checkout>/.venv/bin/python -I compare_frozen.py MAIN HARNESS
  MAIN     the frozen evidence/main.py
  HARNESS  the repository's tools/core/harness.py
"""

import hashlib
import importlib.util
import sys
from fractions import Fraction


def load(name: str, path: str):
    """Load a module from a file under the given name."""
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def main() -> int:
    """Print the digests."""
    load('tools', sys.argv[2])
    frozen = load('frozen_main', sys.argv[1])
    for width in (5, 8):
        data = frozen.cells(120, width)
        digest = hashlib.sha256()
        for index, (u, advances, caps, _) in enumerate(data):
            e0, e3 = frozen.pair_moments(advances, caps)
            digest.update(f'{index} {u} {e0} {e3}\n'.encode())
        print(f'R = {width}: frozen pair_moments on {len(data)} cells, sha256 = '
              f'{digest.hexdigest()}')
        if width == 5:
            for index in range(1, len(data)):
                if data[index][1:3] == data[index - 1][1:3]:
                    u = data[index][0]
                    times = [i for i in range(121)
                             if u * 3**i * Fraction(4, 5)
                             == 2 ** frozen.floor_log2(u * 3**i * Fraction(4, 5))]
                    print(f'R = 5: cell {index} repeats cell {index - 1}; '
                          f'it opens at the cap cut of time(s) {times}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
```

Output (exit 0, 60 s):

```
R = 5: frozen pair_moments on 242 cells, sha256 = (digest removed at filing)
R = 5: cell 27 repeats cell 26; it opens at the cap cut of time(s) [120]
R = 8: frozen pair_moments on 121 cells, sha256 = (digest removed at filing)
```

### Frozen evidence reruns

From the root of the frozen checkout:

```
nice -n 19 uv run --no-sync python wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/main.py
nice -n 19 uv run --no-sync python wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/main.py --quick
```

- **Full run.** "ALL CHECKS PASS (33 checks)", exit 0, 58.9 s.
- **With `--quick`.** "ALL CHECKS PASS (31 checks)", exit 0, 8.4 s.
- Every line was `[ok]`. They included "R = 5: E_3 < 2^285 on 242 cells of length 120" and "R = 8: E_3 < 2^354 on 121 cells of length 120".
