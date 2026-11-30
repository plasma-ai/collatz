---
name: theory/g2_divergence/L13503_fourfold_band_endpoint_count/evidence/verify/refutation_review/grade
title: "Grade of the refutation review of claim L13503"
desc: |
  Grade of the refutation-charge review of L13503, by a separately
  started fresh-context grader (Claude Opus 5.5): assignment and contract
  checks, a re-derivation of the weakest steps, reruns of the frozen
  evidence and of the reviewer's four programs, checks by a third route
  of its own, rulings on five findings, and seven corrections word for
  word, none of them in the statement field and none required. It names
  three defects of the assignment and rules each immaterial. Grade pass;
  accepted verdict refutation-failed; tier 1 asserted as of 2026-11-30,
  as a theorem conditional on the published theorem, on the five
  conditions it lists.
tags: []
sources: []
created: 2026-11-30T01:32:53Z
updated: 2026-11-30T01:32:53Z
---

# Grade of the refutation review of claim L13503

***

**Grade: pass. Accepted verdict: refutation-failed. Tier 1 asserted as of 2026-11-30 (UTC), under the conditions in section 7.**

## 1. Grader, independence, what I read and ran

- **Role.** I am a fresh-context grader. I am not the author or the reviewer, and I was given only the grading assignment. Model: Claude Opus 5.5. I had no part in building the claim, its proof, its evidence, the reviewer's assignment or the report.
- **Read, in full.** `grading_assignment.md`, `assignment.md`, `contract.md`, `independence.md`, `handoff_reviewer.md.txt`, `report.md`, and the five files of `subject/`.
- **Not read.** I did not open `handoff_grader.md.txt`, any file of the frozen checkout, the reviewer's scratch folder, or any other file on the machine. I did not search the web.
- **Other material in my context.** Two things:
  - the hand-off message that commissioned this grade (reading rules, run commands, and the fact ruled on in 2.3);
  - the organization's general instruction file, which holds coding and writing conventions and nothing about this claim, its author or its corpus.
- **Runs.** Every run was at `nice -n 19`, one at a time, with the frozen checkout's interpreter:
  - the frozen evidence, full and `--quick`;
  - the reviewer's four programs, copied from the fenced blocks of `report.md` into the grader's scratch folder, full and, where offered, `--quick`;
  - my own program `grader_checks.py` (section 8).
- **Changes.** I wrote only in the grader's scratch folder. The evidence run may let Python write a bytecode cache inside the frozen checkout. Nothing else there was touched.

## 2. The assignment against `independence.md`

### 2.1 Required items

| Item | Ruling |
|---|---|
| 1. Refutation charge | Present (§1), with a full list of attacks. |
| 2. Statement, convention, consumed ledger rows | Present. I derived the list again from the frozen bytes. The proof names no claim of the corpus, and its only cross-reference is the library page. The statement field and the Statement section name no claim, and no consequence sentence consumes one. The textbook facts the proof uses (F5) are not ledger rows. "None, and one published theorem" is right, and the theorem's statement is in `subject/premises/`. |
| 3. Exact subject and freeze time | Present: four repository-relative paths, frozen 2026-11-30 00:25:33Z, extraction in `subject/`. Defects A1 to A3 below. |
| 4. Complete checklist and contract | Present. `contract.md` holds the report contract, the routes, the grading rules, the 7 canonical modes, the 12 named patterns and the repository's addition. I could not compare it with the repository page, and it shows no gap. |
| 5. Durable home, preservation | Present (§5). |
| 6. Dependency standing | Present. No claim is consumed, and the theorem's read status is given. |
| 7. Batch or second cycle | Inapplicable: a single claim in its first cycle, as §7 says. |

### 2.2 Defects

- **A1. The premise page was supplied whole, beyond the cut.**
  - *What happened.* Item 3 lets a premise's statement and standing travel. `subject/premises/subspace_theorem.md` also carries consumer paragraphs:
    - one names three other claims and sketches how their proofs use the theorem, which is unrelated approach information and an exclusion;
    - one describes how this claim's proof applies the theorem.
  - *What the assignment said.* It disclosed these lines as "not evidence for anything".
  - **Ruling: a defect, and immaterial.** By the content test:
    - the paragraph on this claim restates §7 of the proof page: the forms, the vectors that need not be primitive, the exclusion of lines by their slopes, and the threshold that is not effective;
    - the other paragraphs bear on nothing the report uses;
    - the report's only trace of them is one sentence in (e) setting them aside;
    - the attacks on vectors that are not primitive and on uniformity were commissioned by the assignment itself.
  - *Consequence.* Excluded text did reach the reviewer, so the record must state this exposure and ruling (condition T4).
- **A2. The evidence harness is not in the extraction.**
  - *What happened.* `main.py` imports `Checker` and `evidence_parser` from the repository's `tools` module. So no one in this review could read how a failed check becomes a nonzero exit status.
  - **Ruling: a minor gap, and immaterial.** No step of the proof and no part of the verdict rests on that exit status. The evidence prints every check by name, and every number the verdict uses was reproduced by the reviewer's code and by mine.
- **A3. No revision is pinned.**
  - *What happened.* Item 3 asks a private commission to name its revision. The assignment instead names the subject by its paths and freeze time, citing the repository's convention. I cannot tell from this folder whether this commission is private.
  - **Ruling: immaterial to the review's content.** The reviewer read a supplied extraction. The evidence rerun in the checkout matched the extracted `main.py`: 57 and 43 checks, with the same names and pinned values.
  - *Consequence.* If the commission is private, the record should add the frozen checkout's revision. That the extraction equals the frozen bytes is condition T2.

Two phrases I checked and do not count as defects:

- §2's "proves the identities it needs" reports the proof page's own scope.
- The attack list's "a statement that holds only for large X" describes the statement's scope, not its truth.

Neither weakened the charge.

### 2.3 Other material near the reviewer

- **The hand-off message.** `handoff_reviewer.md.txt` carries only reading rules, the checkout's location, the run commands and the machine's rules. It holds no mathematics, no encouragement and no verdict.
- **The two grading files.** `grading_assignment.md` and `independence.md` stood in the reviewer's folder for under a minute during the review.
  - The reviewer was told to read only `assignment.md`, `contract.md` and `subject/`, and its report lists exactly those.
  - Neither file holds mathematical content about the claim.
  - Nothing in the report could only have come from them. Its marking of corrections "outside the `statement:` field" follows the grading rules in `contract.md`.
  - **Ruling: no exposure is shown, and any exposure would be immaterial.**

## 3. The report against the contract

The report meets the whole report contract, and no part is missing.

- **Subject block.** It gives the role and independence facts, the frozen paths and the premise page, the freeze time, the scope and convention, the independent reasoning, and the code location with rerun commands.
- **Independence section.** It records the separation, what was read and run, and the frozen-text question. It could not compare bytes and says so. It discloses the general instruction file as the only outside material.
- **(a) Restatement.** It keeps every quantifier: one `eps_0` and one `X_0` for every X ≥ X_0 and every band system. It keeps the unrestricted intermediate values and the convention. I agree with its finding that the statement field and the Statement section say the same thing.
- **(b) Checklist.** It gives a verdict for each of the 7 canonical modes, the repository's addition, the 12 named patterns and the two neighbouring disciplines.
- **(c) Weakest steps.** It re-derives three: W1 (Lemma 7.1), W2 (Lemmas 8.2 and 8.3), and W3 (Lemmas 3.2, 4.1 and 4.2).
- **(d) Strongest attack.** It attacks the step from equal bin sums to (8.3) and explains why the attack failed. It adds exhaustive models.
- **(e) Dependencies.** No ledger claim is consumed. The published theorem is checked hypothesis by hypothesis against the premise page.
- **Findings and attacks.** Findings F1 to F5 come with witnesses. I matched the report's 28 attack items against the assignment's list, and none is missing.
- **Verdict and code.** The verdict is in full words. The four programs are in fenced blocks with their commands and outputs, and the routes are named.

Every program of the report reproduced the output it relies on:

| Run | Result |
|---|---|
| Frozen evidence, full | 57 checks ok, exit 0, 2.4 s |
| Frozen evidence, `--quick` | 43 checks ok, exit 0, 0.3 s |
| `constants.py` | identical output, exit 0 |
| `endpoints.py`, full and `--quick` | identical output, exit 0, 18 s and 4 s |
| `bins.py`, full and `--quick` | identical output (all 42 per-B lines compared), exit 0, 11 s and 0.5 s |
| `orbit_b.py` | identical output, exit 0 |

The report contains one inaccurate sentence, which bears on no verdict. It is corrected under F2.

No card sentence that quotes a verifier was supplied to me. The pattern "verifier quotations are claims" therefore applies when the card records this grade (section 7).

## 4. My own checks of the mathematics

I re-derived sections 1 to 11 of the proof. These are the steps I judge weakest, in my own words.

**R1. Lemma 7.1, against the premise page.**

- *Setup.* Suppose w ≠ 0 meets (7.1). Take u ≡ D′w (mod P) with |u| ≤ P/2, so |u| ≤ 4P/M. Since Du ≡ w, the number v = (Du − w)/P is an integer.
- *Both coordinates are nonzero.* If u = 0, then P divides w, but 0 < |w| < P. If v = 0, then w = Du is a nonzero multiple of D, but |w| < D. So x = Du and y = Pv = x − w are both nonzero.
- *The theorem's hypotheses.*
  - The places are S = {∞, 2, 3}.
  - The forms are {x, x − y} at ∞ and {x, y} at 2 and at 3. Each pair is independent and has integer coefficients.
  - The local values are |x||w| at ∞; |x|_2 ≤ 1/D and |y|_2 ≤ 1; |x|_3 ≤ 1 and |y|_3 ≤ 1/P. Their product is at most |u||w|/P ≤ 4|w|/M ≤ 4X^(−c).
  - The max norm is at most DP/2 + |w| ≤ DP ≤ X^C.
  - With δ = c/(2C) and X^(c/2) ≥ 4, the product is at most the norm to the power −δ.
- *Applying the theorem.* The forms and δ depend on (C, c) alone. So all such vectors, for every X, P, D, M and w, lie in one solution set. The theorem confines that set to finitely many lines through 0, which in the plane are the proper rational subspaces apart from 0 itself.
- *Excluding the lines.* With both coordinates nonzero, the vector lies on a line y = λx with λ ≠ 0, and |1 − λ| = |w|/|x| ≤ X^(−c). The slope λ = 1 gives w = 0. The finitely many other slopes are excluded for large X.
- *Vectors that are not primitive.* The page allows them. They also reduce to primitive ones: dividing by the gcd N multiplies the product by (N_S/N)^2 ≤ 1, where N_S is the part of N made of 2s and 3s, and divides the norm by N.
- *Uniformity.* The threshold depends only on (C, c), as the lemma says.

**R2. From equal bins to (8.3).**

- *Value bounds.* For a qualifying record, Lemma 8.1 gives Y/(4·8^b) ≤ z_i ≤ 4·8^b X, with 8^b ≤ 2X^0.00021. So 2^(A_i − A_s) ≤ 64·3^(i−s)(X/Y)8^(2b).
- *Every string.* These exponents belong to the record, so the bound on C(λ) holds for every λ in {1, 2}^r, realized or not.
- *The size conditions.*
  - |w|/M ≤ (512/3) r X^(−0.005054), which gives |w| ≤ X^(−0.004)M for large X.
  - M ≤ X^0.159474.
  - P > 3^(k/4) ≥ X^0.2774.
  - D ≥ 2^(k/3 − 1), since A_k − A_s ≥ k − s − 1 and s < 2k/3.
  - PD ≤ X^(3.5095 + o(1)).

  All are uniform in Y, the record and the band system.

- *Applying Lemma 7.1.* Equal bin sums give ‖D′w/P‖ < 2/M. Lemma 7.1 with (C, c) = (4, 0.003) then gives w = 0.
- *Equality at each position.* In the sum Σ 3^(t−1−i) 2^(A_i − A_s)(σ_i − σ′_i) = 0, only the last term is prime to 3, and |σ − σ′| ≤ 2. So the last toll sums agree. Dividing by 3 and repeating gives agreement at every position.
- *The counts.* The counts 6 and 15 follow from the product form of the allowed strings.

**R3. Every endpoint is counted (Lemma 8.5 and section 9).**

- *The target bins.* For a qualifying path, take its own record, b_k, λ_0 and λ_5. Since v_k ∈ [Y, 4Y) and v_k < 2X < q, (8.1) puts x_1 + … + x_4 in a fixed arc of length 4Y/q. The bin sum then lies, modulo M, in an open interval of length 4MY/q + 4 ≤ 8 + 4Y/q < 9.
- *One endpoint per choice.* Lemma 2.2 with j = 0 makes the endpoint a function of the record, b_k and the six strings.
- *Coverage of all endpoints.*
  - Endpoints at most Y_0 fall to Lemma 6.1, since v_k ≤ 2Y_0 < 3^n.
  - The rest fall into at most log2 X dyadic intervals.
  - Paths with a value below Z give at most (k + 1)Z endpoints.
- *Lemma 8.4.* It is Parseval and Hölder's inequality on Z/MZ.

**R4. Records (Lemmas 3.2, 4.1 and 4.2).**

- *Lemma 3.2.* A clean block's values lie in one band. Its advances are the differences of ⌊u + iα + c_i⌋, with 0 ≤ c_i < γ_m.
  - At most one index i ≥ 1 is raised; two raised indices would give ‖(i′ − i)α‖ < γ_m.
  - The unraised sequence depends only on which of the m + 1 arcs cut by the points {−iα} holds u.
  - So there are at most (m + 1)^2 sequences, and the count of 1s exceeds dm − c_m − 1 > dm − 2.
- *Lemma 4.1(iii).* An unmarked block gives at least dm − 3 positions of Π. Expanding the count of blocks gives p ≥ d|I| − Δ, which holds trivially when the bracket is negative.
- *Lemma 4.2.* The advances off the unmarked blocks are nonnegative, with sum at most A_k ≤ (24/7)k + 1, on any range. That covers the suffix of section 6 as well as the whole path.

**R5. Clause (b).**

- *The rank.* A value z of rank j has O(z) ≤ 2z < 2L_(j+1) < L_(j+2), so the rank rises by at most 1 per edge. A value z in [L_j, 4L_j) has O(z) ≤ 2z < 8L_j ≤ L_(j+1), so an edge between two bands of U lowers the rank.
- *Exceptional edges.* Only edges with an end outside U can raise the rank, and there are at most 2D_0 of them. The rank stays in [0, J]. So W has at most 4D_0 + J exceptional edges.
- *The windows.* At least N/2 − k − J/eps_0 windows are admissible, and their endpoints are distinct orbit values in E.

**R6. Clause (c).**

- *The band system.* The band [z, 4z) is a band system below X = 4z, given X_0 ≥ 4, which the choice of a large X_0 allows.
- *The constant.* The cycle gives n − Kα = Σ log2(1 + 1/(3x)) ∈ (0, K/(3z ln 2)]. Then K(n − Kα) ≤ 1.9183·z^(−0.002) < 2z^(−0.002).

**Other steps, checked with no defect found.**

- Lemma 2.1 on every edge, since 2^b(2 − b) = 2.
- Lemma 2.2, with v_k < X < q/2.
- Lemmas 2.3 and 3.1, including z = 1, where α + δ = 2 and the advance is 2.
- Display (5.1), section 6, the residue reduction behind (8.1), and Lemma 8.1.
- The exponents η_s and η_l, the existence of an admissible pair from the limits, and the order of the choices m, eps, Z_m, X_0.
- No threshold depends on the band system or on a path.

**My computations (`grader_checks.py`, section 8).** Each uses a route different from both the author's evidence and the reviewer's programs:

- *Constants, in 80-digit decimal arithmetic.* This is a third route, after ball arithmetic and the reviewer's artanh series.
  - The sides of (9.1) at (40000, 10^-9) are 0.497197 and 0.498554.
  - At (40000, 2.5·10^-9) the second side is 0.499247.
  - The clock window's roots are 0.692736 and 0.708630.
  - The constant of clause (c) is 1.918267.
- *One-band endpoint sets, by iterating the image of a set.* This reproduces the pinned counts 33, 45, 82, 247, 296 and 801, the 352 at the short clock, and the 5x + 1 counts of F3.
- *F2 at X = 2^48.* The advances are taken from the three named paths themselves, and every quadruple is enumerated directly. The figures are 420, 216 and 204 bad with all 8 strings, and 156, 90 and 66 bad with the 6 paired strings.
- *F2 and F4 at X = 2^100.* Three strings are fixed and the fourth is solved for. The bin energies are 32440, 32440, 32596 and 37944, and piece I_3 has 52 bad quadruples.
- *F4 at X = 2^153.* The floors are exact integer comparisons. The bin energy is 40634424 with 32 bad quadruples, and one bad quadruple is exhibited.
- *F3, the coset family.* Its closed form gives 1,887,436 clean endpoints.

## 5. Rulings on the findings

**F1. Accepted.**

- *Defect.* Section 10 says "8 L_j > 2·4 L_j", which is false because the two sides are equal.
- *Why the conclusion holds.* The needed strict sign comes from z < 4L_j (R5).
- *Correction.* In `wiki/theory/g2_divergence/L13503_fourfold_band_endpoint_count/_proof.md`, outside the `statement:` field. Old:

  ```
  and `L_(j+1) >= 8 L_j > 2 * 4 L_j`, so the edge cannot pass to a higher
  ```

  New:

  ```
  and `2 z < 8 L_j <= L_(j+1)` for z in `[L_j, 4 L_j)`, so the edge
  cannot pass to a higher
  ```

- *Status.* Recommended. The grade does not depend on it, because the argument stands without the false link.

**F2. Accepted, with one correction to the report.**

- *Defect.* A piece of 3 positions holds no block of m ≥ 8 positions, so the proof's p is 0 there. The 156 and 90 of the X = 2^48 remark belong to a model that pairs position 8 with position 9. In the proof's own terms the figures are 420 against 216, and the remark's conclusion still holds.
- *Correction to the report.* Its sentence "Item 7's pass holds only in the pairing model" is inaccurate. With p = 0, the reviewer's own figures (32440, 32440, 32596 and 37944, each at most 46656) also pass item 7's inequalities. Only item 7's pinned figures are specific to the pairing model. What the proof's own p adds is that piece I_3 has 52 bad quadruples at X = 2^100, which item 7 does not test.
- *Status.* All five changes below are optional and lie outside the `statement:` field. The grade does not depend on them.
- *Program behaviour.* The `main.py` changes touch only its docstring. The program passes only the docstring's first line, which is unchanged, to its argument parser.

1. In `_proof.md`, §12. Old:

   ```
   of the bins of that piece is 156, above the `6^(r-2p) 15^p = 90` of
   Lemma 8.3. The evidence reproduces this.
   ```

   New:

   ```
   of the bins of that piece, over all 8 of its strings, is 420, above the
   bound `6^3 = 216` that Lemma 8.3 gives there: a piece of 3 positions
   holds no block, so `p = 0`. The evidence reproduces the three paths and
   the two sums. Its energy control pairs position 8 with position 9, as
   an unmarked block would, and finds a bin energy of 156 against
   `6^(r-2p) 15^p = 90` for the 6 strings that this pairing allows.
   ```

2. In `evidence/_index.md`, item 10. Old:

   ```
       is 156 against 90; the short clock at `X = 2^16`, with 352
   ```

   New:

   ```
       is 156 against 90 in a model that pairs position 8 with position 9
       (the proof's own `p` is 0 on a piece of 3 positions); the short
       clock at `X = 2^16`, with 352
   ```

3. In `evidence/_index.md`, item 7. Old:

   ```
   7. The four pieces at `X = 2^100` on that schedule: the integer energy
   ```

   New:

   ```
   7. The four pieces at `X = 2^100` on that schedule, in a model that pairs
      each position of advance 1 with the next (the proof's own `p` is 0 on
      a piece of 6 positions): the integer energy
   ```

4. In `evidence/main.py`, the docstring's item 10. Old:

   ```
        6^(r-2p) 15^p = 90: the energy bound holds only for large X;
   ```

   New:

   ```
        6^(r-2p) 15^p = 90 when position 8 is paired with position 9 (the
        proof's own p is 0 on a piece of 3 positions): the energy bound holds
        only for large X;
   ```

5. In `evidence/main.py`, the docstring's item 7. Old:

   ```
   7. The four pieces at X = 2^100 on that schedule, r = 6: the integer
   ```

   New:

   ```
   7. The four pieces at X = 2^100 on that schedule, r = 6, in a model that
      pairs each position of advance 1 with the next (the proof's own p is 0
      on a piece of 6 positions): the integer
   ```

**F3. Accepted.**

- *Defect.* The 5x + 1 remark's argument needs k ≥ ⌈log5(4X)⌉. At the clock c log2 X with c < 0.245194, one residue class gives more than X^(log5 2 + η) clean endpoints. I checked the reviewer's proof of this step by step, and checked its family by its closed form. The "o(1)" also has support only for paths with no exceptional edge.
- *Correction.* In `_proof.md`, §12, outside the `statement:` field. Old:

  ```
  at most `X^(log5 2 + o(1))` endpoints, about `X^0.431`, at any clock of
  order `log X`. So a count below `X^(1/2)` is not special to the map
  ```

  New:

  ```
  at most `X^(log5 2 + o(1))` endpoints, about `X^0.431`, at any clock k
  of order `log X` with `k >= ceil(log5(4X))`, for paths with no
  exceptional edge. So a count below `X^(1/2)` is not special to the map
  ```

- *Status.* Optional. The remark is marked "not part of the claim" and "in outline", and no step of the proof uses it.

**F4. Accepted as an observation.** The step from equal bin sums to (8.3) fails at every size that can be computed. This is what a step proved only for X ≥ X_1(4, 0.003), which is not effective, leads one to expect. A finite failure shows only that X_0 is larger. The effective size estimates of about 10^4 and 7.79·10^7 for log2 X are right. No change is needed.

**F5. Accepted as a disclosure.** The entropy bounds, Hölder's inequality and Parseval's identity, the irrationality of log2 3 and modular inverses are textbook facts, not ledger rows. This is not an assignment defect, and no change is needed.

## 6. Grade and accepted verdict

- **Grade: pass.** The report meets the whole contract. The assignment's defects A1 to A3 are immaterial by the content test. No contamination is shown.
- **Accepted verdict: refutation-failed.** The proof survives every commissioned attack, my own re-derivations and my own computations. The only defects found lie outside the claim's chain of reasoning, or are a wrong sign with a valid conclusion (F1).
- **Corrections.** The grade depends on none of the corrections in section 5. F1 is recommended, and F2 and F3 are optional.

## 7. Tier

I assert **tier 1 for claim L13503**, as frozen on 2026-11-30 at 00:25:33Z, as of **2026-11-30 (UTC)**, under these conditions:

- **T1. The imported theorem.** The acceptance covers the proof given the finite-place rational Subspace theorem exactly as `subject/premises/subspace_theorem.md` states it. That theorem's own proof is imported and not verified here: the library holds it at "claims checked". The card's standing must say this.
- **T2. The frozen bytes.** The extraction in `subject/` is the frozen text of the four subject paths at the freeze time. I was not allowed to compare it with the repository.
- **T3. No consumed claim.** The frozen proof consumes no ledger row. If one is found later, this assertion is suspended until that row is checked under report part (e).
- **T4. The exposure on the record.** The record's index page and the card's Standing paragraph state exposure A1 and its ruling: immaterial.
- **T5. The tier law.** The tier law's other requirements are met, for example the clean-checkout gate that `independence.md` names. I was not given the tier law and did not read it.

How later changes and the card bear on this assertion:

- **Corrections.** Section 5's corrections, made word for word and disclosed on the card, leave this assertion in force.
- **The statement field.** Any change to the `statement:` field makes a new subject, which takes no tier from this grade.
- **Quoting.** The card quotes this grade as "pass" and the verdict in full, as refutation-failed.

## 8. Program relied on

File `grader_checks.py` (to be filed beside this grade):

```python
"""Grader's own checks for the refutation review of claim L13503.

Each part uses a route that differs from the author's evidence and from the
reviewer's programs.

1. Constants of sections 1, 8, 9, 11 and 12 in decimal arithmetic at 80
   significant digits (the decimal module's ln; no ball arithmetic and no
   artanh series). Every strict comparison below has a margin above 10^-6,
   far above the rounding error of a few hundred operations at 80 digits.
2. Clean endpoints in one band [L, 4L) by iterating the image of a set:
   G_0 = the odd integers of the band, G_(j+1) = O(G_j) intersected with the
   band, so G_k is exactly the set of endpoints of clean paths of length k.
   For 3x + 1 this rechecks the pinned counts; for 5x + 1 it rechecks the
   counts of finding F3.
3. Finding F2 at X = 2^48: the advances are read off the three named true
   paths themselves, and the energies of the piece [8, 11) are counted by
   enumerating every quadruple of strings directly.
4. Findings F2 and F4 at X = 2^100: the energies of the four pieces are
   counted by fixing three strings and solving for the fourth.
5. Finding F4 at X = 2^153, the reviewer's last bad case: the floors of
   u + i log2 3 are decided by exact integer arithmetic, and one bad
   quadruple is exhibited and checked from scratch.
6. Finding F3: the coset family of 5x + 1 paths of length 3, by its closed
   form, at X = 2^30.

Run: nice -n 19 <checkout>/.venv/bin/python -I grader_checks.py
Exit status 0 means every check passed. Reads no input, writes no file.
"""

import sys
from collections import Counter, defaultdict
from decimal import Decimal, getcontext
from itertools import product

import numpy as np

failures = []


def check(name, ok, detail=''):
    print(('  [ok] ' if ok else '  [FAIL] ') + name + (f'   {detail}' if detail else ''), flush=True)
    if not ok:
        failures.append(name)


def clock(B):
    """Return ceil((7/10) B), the clock at X = 2^B."""
    return -(-7 * B // 10)


# ------------------------------------------------------------------ part 1
def part1():
    print('1. constants in 80-digit decimal arithmetic')
    getcontext().prec = 80
    D = Decimal
    ln2 = D(2).ln()

    def log2(x):
        return D(x).ln() / ln2

    alpha = log2(3)
    d = 2 - alpha
    h = 1 - d * d
    g = (1 - 2 * d) * log2(6) + d * log2(15)
    tau = D(7) / 10 * alpha - 1
    saving = 4 * h - g
    eta_s = 19 * h / (20 * alpha)
    eta_l = D(7) / 10 * h - D(19) / 20 * (tau / alpha) * saving
    print(f'    alpha {alpha:.12f}  d {d:.12f}  h {h:.12f}  g {g:.12f}  tau {tau:.12f}')
    print(f'    eta_s {eta_s:.12f}  eta_l {eta_l:.12f}  4h - g {saving:.12f}')
    check('g = log2 6 - d log2(12/5)', abs(g - (log2(6) - d * log2(D(12) / 5))) < D(10) ** -70)
    check('eta_s < 0.49614 and eta_l < 0.49739', eta_s < D('0.49614') and eta_l < D('0.49739'))

    def H2(x):
        return -(x * x.ln() + (1 - x) * (1 - x).ln()) / ln2

    def sides(m, eps):
        mu = m * eps
        budget = D(24) / 7
        rho = 2 * log2(m + 1) / m + H2(eps) + (budget + mu) * H2(mu / (budget + mu))
        kappa = D(3) / m + d * mu
        wide = 2 * d + log2(D(12) / 5)
        return (eta_s + D(7) / 10 * (rho + d * kappa),
                eta_l + D(7) / 10 * (rho + wide * kappa), rho, kappa, wide)

    s1, s2, rho, kappa, wide = sides(40000, D('1e-9'))
    print(f'    (40000, 1e-9): rho {rho:.12f}  kappa {kappa:.12f}  sides {s1:.12f} {s2:.12f}')
    check('(40000, 1e-9) is admissible: both sides of (9.1) below 0.499', s1 < D('0.499') and s2 < D('0.499'))
    t1, t2, _, _, _ = sides(40000, D('2.5e-9'))
    print(f'    (40000, 2.5e-9): sides {t1:.12f} {t2:.12f}')
    check('(40000, 2.5e-9) is not admissible: second side above 0.499', t2 > D('0.499'))

    def exponent(kap):
        return kap * h - D(19) / 20 * (kap - 1 / alpha) * saving

    def fits(kap):
        return D(1) / 4 + 4 * D(19) / 20 * (1 - 1 / (alpha * kap))

    root_e = (D(1) / 2 - D(19) / 20 * saving / alpha) / (h - D(19) / 20 * saving)
    root_f = 1 / (alpha * (1 - (D(2) / 3 - D(1) / 4) / (4 * D(19) / 20)))
    print(f'    clock window: exponent = 1/2 at kappa {root_e:.6f}; pieces end at 2k/3 at kappa {root_f:.6f}')
    check('exponent above 1/2 at 0.6927 and below at 0.6928',
          exponent(D('0.6927')) > D(1) / 2 > exponent(D('0.6928')))
    check('pieces end before 2k/3 at 0.708 and not at 0.709', fits(D('0.708')) < D(2) / 3 < fits(D('0.709')))
    ratio = D(19) / 20 * tau / (D(7) / 10 * alpha)
    check('lim r/k in (0.0937, 0.0938) and 1/4 + 4 lim r/k < 2/3',
          D('0.0937') < ratio < D('0.0938') and D(1) / 4 + 4 * ratio < D(2) / 3, f'{ratio:.8f}')
    sizes = (tau / 20 - D('0.00042'), D(7) / 10 * alpha - D(19) / 20, D(7) / 40 * alpha,
             1 + D(7) / 10 * log2(12), D(19) / (20 * alpha))
    print('    Lemma 8.2 and section 6 exponents: ' + ', '.join(f'{x:.6f}' for x in sizes))
    check('Lemma 8.2: tau/20 - 0.00042 > 0.004, (7/10) alpha - 19/20 < 0.16, (7/40) alpha > 0.2, '
          '1 + (7/10) log2 12 < 4; section 6: 19/(20 alpha) < 7/10',
          sizes[0] > D('0.004') and sizes[1] < D('0.16') and sizes[2] > D('0.2')
          and sizes[3] < 4 and sizes[4] < D(7) / 10)
    const_c = (D('0.998') * D(4).ln()).exp() / (3 * ln2)
    check('clause (c): 4^0.998 / (3 ln 2) < 2', const_c < 2, f'{const_c:.6f}')
    # finding F4: size of X at which the constant d m of Delta is absorbed in (9.1)
    need = wide * d * 40000 / (D('0.499') - s2)
    print(f'    F4: (2d + log2(12/5)) d m = {wide * d * 40000:.1f} at m = 40000, margin {D("0.499") - s2:.6f}, '
          f'so log2 X must exceed {need:.4E}')
    check('F4: that size exceeds 7.7e7', need > D('7.7e7'))
    # finding F3: the thresholds of the short clocks of 5x + 1
    log2_5 = log2(5)
    c_log, c_half = (1 - 1 / log2_5) / log2_5, 1 / (2 * log2_5)
    check('F3: (1 - log5 2) / log2 5 in (0.2451, 0.2452) and 1 / (2 log2 5) in (0.2153, 0.2154)',
          D('0.2451') < c_log < D('0.2452') and D('0.2153') < c_half < D('0.2154'), f'{c_log:.6f}, {c_half:.6f}')


# ------------------------------------------------------------------ part 2
def image_iterate(L, k, mult):
    """Return the set of endpoints of clean paths of length k in [L, 4L)."""
    cur = np.arange(L + 1, 4 * L, 2, dtype=np.int64)
    sizes = []
    for _ in range(k):
        n = mult * cur + 1
        y = n // (n & -n)
        cur = np.unique(y[(y >= L) & (y < 4 * L)])
        sizes.append(int(cur.size))
    return sizes


def part2():
    print('2. clean endpoints in one band by iterating the image of a set')
    pinned = {14: 33, 16: 45, 18: 82, 20: 247, 22: 296, 24: 801}
    for B, count in pinned.items():
        k = clock(B)
        got = image_iterate(1 << (B - 2), k, 3)[-1]
        check(f'3x + 1, X = 2^{B}, k = {k}: {got} endpoints (pinned {count}), below X^0.499',
              got == count and got**1000 < 2 ** (499 * B))
    got = image_iterate(1 << 14, 8, 3)[-1]
    check(f'3x + 1, X = 2^16, short clock 8: {got} endpoints (pinned 352), above X^0.499',
          got == 352 and got**1000 > 2 ** (499 * 16))
    sizes = image_iterate(1 << 18, 10, 5)
    reported = [157286, 62912, 25164, 10064, 4026, 1617, 659, 273, 118, 55]
    print(f'    5x + 1, X = 2^20, clocks 1..10: {sizes}')
    check('F3: 5x + 1 counts at X = 2^20 equal the reviewer\'s', sizes == reported)
    # X^(log5 2) at X = 2^20 is 2^(20 ln 2 / ln 5)
    getcontext().prec = 40
    bound = Decimal(2) ** (Decimal(20) * Decimal(2).ln() / Decimal(5).ln())
    over = [k + 1 for k, c in enumerate(sizes) if c > bound]
    print(f'    X^(log5 2) = {bound:.2f}; clocks with more endpoints: {over}; ceil(log5(4X)) = 10')
    check('F3: at X = 2^20 the clocks 1..7, all below ceil(log5(4X)) = 10, have more than X^(log5 2) endpoints',
          over == list(range(1, 8)) and 5**9 < 4 * 2**20 <= 5**10)


# ------------------------------------------------------------------ part 3
def run_path(z0, k):
    zs, es = [z0], []
    for _ in range(k):
        n, e = 3 * zs[-1] + 1, 0
        while n % 2 == 0:
            n, e = n // 2, e + 1
        zs.append(n)
        es.append(e)
    return zs, es


def energies_direct(Cs, js, M):
    """Count quadruples directly: (bin energy, integer energy, bad quadruples)."""
    eb = ei = bad = 0
    for a, b, c, d in product(range(len(Cs)), repeat=4):
        same_bin = (js[a] + js[b] - js[c] - js[d]) % M == 0
        same_int = Cs[a] + Cs[b] == Cs[c] + Cs[d]
        eb += same_bin
        ei += same_int
        bad += same_bin and not same_int
    return eb, ei, bad


def part3():
    print('3. finding F2 at X = 2^48: the piece [8, 11) from the three named paths')
    B, k = 48, clock(48)
    L = 1 << 46
    q = 3**k
    M = -(-q // (1 << 47))
    starts = (106591132944889, 107144640137721, 105186503309817)
    data = []
    for z0 in starts:
        zs, es = run_path(z0, k)
        b = [int(z >= 2 * L) for z in zs]
        a = [es[i] - b[i] + b[i + 1] for i in range(k)]
        A = [0]
        for x in a:
            A.append(A[-1] + x)
        data.append((zs, b, a, A))
    clean = all(L <= z < 4 * L for zs, _, _, _ in data for z in zs)
    same = all(dd[3] == data[0][3] for dd in data)
    check('the three paths are clean in [2^46, 2^48) and share their advances', clean and same)
    A = data[0][3]
    a = data[0][2]
    s, t = 8, 11
    P, Dp = 3**t, 2 ** (A[k] - A[s])
    Dinv = pow(Dp, -1, P)
    weights = [3 ** (t - 1 - i) * 2 ** (A[i] - A[s]) for i in range(s, t)]
    strings = list(product((1, 2), repeat=t - s))
    Cs = [sum(w * x for w, x in zip(weights, lam)) for lam in strings]
    js = [Dinv * c % P * M // P for c in Cs]
    named = []
    for zs, b, _, _ in data:
        lam = tuple(2 - b[i] for i in range(s, t))
        c = sum(w * x for w, x in zip(weights, lam))
        named.append((c, Dinv * c % P * M // P))
    print(f'    k = {k}, M = {M}, a_8..a_10 = {a[8:11]}, weights {weights}, named (C, bin) = {named}')
    check('named paths: C = 46, 38, 37 in bins 15, 12, 12; pair sums 84 and 83 in bin sum 27',
          named == [(46, 15), (38, 12), (37, 12)] and (M, a[8], a[9]) == (119, 1, 2))
    eb, ei, bad = energies_direct(Cs, js, M)
    print(f'    all 8 strings (the proof\'s p = 0): bin energy {eb}, integer energy {ei}, bad {bad}')
    check('F2: with all 8 strings the bin energy is 420 against the bound 6^3 = 216', (eb, ei, bad) == (420, 216, 204))
    keep = [i for i, lam in enumerate(strings) if (lam[0], lam[1]) != (2, 1)]
    eb6, ei6, bad6 = energies_direct([Cs[i] for i in keep], [js[i] for i in keep], M)
    print(f'    6 strings with position 8 paired (a_8 = {a[8]}): bin energy {eb6}, integer energy {ei6}, bad {bad6}')
    check('F2: with position 8 paired the figures are 156 against 90', (eb6, ei6, bad6) == (156, 90, 66))


# ------------------------------------------------------------------ part 4
def energies_solve(Cs, js, M):
    """Count quadruples by fixing three strings and solving for the fourth."""
    by_bin = Counter(js)
    by_C = {c: i for i, c in enumerate(Cs)}
    assert len(by_C) == len(Cs)
    eb = ei = both = 0
    n = len(Cs)
    for x in range(n):
        for y in range(n):
            jx, cx = js[x] + js[y], Cs[x] + Cs[y]
            for z in range(n):
                eb += by_bin.get((jx - js[z]) % M, 0)
                w = by_C.get(cx - Cs[z])
                if w is not None:
                    ei += 1
                    both += (jx - js[z] - js[w]) % M == 0
    return eb, ei, eb - both


def part4():
    print('4. findings F2 and F4 at X = 2^100, the evidence schedule, Y = X/4')
    B, k = 100, clock(100)
    q = 3**k
    M = -(-q // (1 << 98))
    floors = [(3 ** (i + 1)).bit_length() - 2 for i in range(k + 1)]
    A = [f - floors[0] for f in floors]
    adv = [A[i + 1] - A[i] for i in range(k)]
    r, s1 = 6, k // 4
    rows = []
    for l in range(4):
        s, t = s1 + l * r, s1 + (l + 1) * r
        P, Dp = 3**t, 2 ** (A[k] - A[s])
        Dinv = pow(Dp, -1, P)
        weights = [3 ** (t - 1 - i) * 2 ** (A[i] - A[s]) for i in range(s, t)]
        strings = list(product((1, 2), repeat=r))
        Cs = [sum(w * x for w, x in zip(weights, lam)) for lam in strings]
        js = [Dinv * c % P * M // P for c in Cs]
        full = energies_solve(Cs, js, M)
        pairs = [i - s for i in range(s, t - 1) if adv[i] == 1]
        keep = [n for n, lam in enumerate(strings) if all((lam[j], lam[j + 1]) != (2, 1) for j in pairs)]
        paired = energies_solve([Cs[n] for n in keep], [js[n] for n in keep], M)
        rows.append((len(pairs),) + full + paired)
    print(f'    M = {M}; per piece (pairs, E_bin all, E_int all, bad all, E_bin paired, E_int paired, bad paired):')
    for row in rows:
        print(f'      {row}')
    check('X = 2^100: with all 64 strings the integer energies are 6^6 = 46656',
          all(row[2] == 6**6 for row in rows))
    check('F2: bin energies with all strings 32440, 32440, 32596, 37944',
          [row[1] for row in rows] == [32440, 32440, 32596, 37944])
    check('F2/F4: piece I_3 has 52 bad quadruples with all strings, the others none',
          [row[3] for row in rows] == [0, 0, 52, 0])
    check('evidence item 7 figures in the paired model: (5820, 8100), (2895, 3375), (5764, 8100), (3087, 3375), no bad',
          [(row[4], row[5], row[6]) for row in rows]
          == [(5820, 8100, 0), (2895, 3375, 0), (5764, 8100, 0), (3087, 3375, 0)])


# ------------------------------------------------------------------ part 5
def part5():
    print('5. finding F4 at X = 2^153: phase 79/100, Y = X/2, D shifted by 3, piece I_4')
    B, k = 153, clock(153)
    q = 3**k
    # floor(u + i log2 3) = floor((floor(100 i log2 3) + 79) / 100), and
    # floor(100 i log2 3) = bit length of 3^(100 i) minus 1
    f = [((3 ** (100 * i)).bit_length() - 1 + 79) // 100 for i in range(k + 1)]
    A = [x - f[0] for x in f]
    r = 0
    while 3 ** (20 * (r + 1)) * 2 ** (19 * B) <= 3 ** (19 * k):
        r += 1
    s1 = k // 4
    s, t = s1 + 3 * r, s1 + 4 * r
    M = -(-q // (1 << (B - 1)))
    P, Dp = 3**t, 2 ** (A[k] - A[s] + 3)
    Dinv = pow(Dp, -1, P)
    weights = [3 ** (t - 1 - i) * 2 ** (A[i] - A[s]) for i in range(s, t)]
    strings = list(product((1, 2), repeat=r))
    Cs = [sum(w * x for w, x in zip(weights, lam)) for lam in strings]
    js = [Dinv * c % P * M // P for c in Cs]
    groups = defaultdict(Counter)
    n = len(Cs)
    for x in range(n):
        for y in range(n):
            groups[(js[x] + js[y]) % M][Cs[x] + Cs[y]] += 1
    eb = sum(sum(c.values()) ** 2 for c in groups.values())
    both = sum(v * v for c in groups.values() for v in c.values())
    print(f'    k = {k}, r = {r}, piece [{s}, {t}), M = {M}: bin energy {eb}, 6^r = {6**r}, bad {eb - both}')
    check('F4: at X = 2^153 the reviewer\'s case has bin energy 40634424 and 32 bad quadruples',
          (k, r, eb, eb - both) == (108, 10, 40634424, 32))
    key = next(key for key, c in groups.items() if len(c) > 1)
    c1, c2 = list(groups[key])[:2]
    found = {}
    for x in range(n):
        for y in range(n):
            if (js[x] + js[y]) % M == key and Cs[x] + Cs[y] in (c1, c2):
                found.setdefault(Cs[x] + Cs[y], (x, y))
    (x, y), (z, w) = found[c1], found[c2]
    lhs = (js[x] + js[y] - js[z] - js[w]) % M
    print(f'    a bad quadruple: strings {strings[x]}, {strings[y]}, {strings[z]}, {strings[w]}; '
          f'integer sums {Cs[x] + Cs[y]} and {Cs[z] + Cs[w]}; bin sums agree modulo M')
    check('F4: the exhibited quadruple has equal bin sums and unequal integer sums',
          lhs == 0 and Cs[x] + Cs[y] != Cs[z] + Cs[w])


# ------------------------------------------------------------------ part 6
def part6():
    print('6. finding F3: the coset family of 5x + 1 at X = 2^30, clock 3')
    B = 30
    L = 1 << (B - 2)
    # z0 = 128 t - 1 gives z1 = 160 t - 1, z2 = 200 t - 1, z3 = 250 t - 1, each with exponent 2
    ok = True
    for t in (1, 2, 3, 12345, 2**21 + 1):
        z, chain = 128 * t - 1, []
        for _ in range(3):
            n = 5 * z + 1
            e = (n & -n).bit_length() - 1
            z = n >> e
            chain.append((z, e))
        ok &= chain == [(160 * t - 1, 2), (200 * t - 1, 2), (250 * t - 1, 2)]
    check('closed form: 128t - 1 -> 160t - 1 -> 200t - 1 -> 250t - 1, each with exponent 2', ok)
    t_min = -(-(L + 1) // 128)
    t_max = (19 * L + 10) // 1280
    inside = all(L <= c * t - 1 < 4 * L for t in (t_min, t_max) for c in (128, 160, 200, 250))
    count = t_max - t_min + 1
    getcontext().prec = 40
    bound = Decimal(2) ** (Decimal(B) * Decimal(2).ln() / Decimal(5).ln())
    print(f'    t from {t_min} to {t_max}: {count} clean paths with distinct endpoints; X^(log5 2) = {bound:.1f}')
    check('F3: 1887436 clean endpoints at clock 3, above X^(log5 2)', inside and count == 1887436 and count > bound)


def main():
    part1()
    part2()
    part3()
    part4()
    part5()
    part6()
    print('FAILURES:', failures if failures else 'none')
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
```

**Command.** Run it from the root of the frozen checkout, with the file filed beside this grade:

`nice -n 19 .venv/bin/python -I wiki/theory/g2_divergence/L13503_fourfold_band_endpoint_count/evidence/verify/refutation_review/grader_checks.py`

It needs the repository environment (Python 3.14 with numpy). It runs in under 2 s and exits 0.

Output relied on:

```text
1. constants in 80-digit decimal arithmetic
    alpha 1.584962500721  d 0.415037499279  h 0.827743874192  g 2.060755859421  tau 0.109473750505
    eta_s 0.496135826636  eta_l 0.497385382415  4h - g 1.250219637349
  [ok] g = log2 6 - d log2(12/5)
  [ok] eta_s < 0.49614 and eta_l < 0.49739
    (40000, 1e-9): rho 0.001477616823  kappa 0.000091601500  sides 0.497196771052 0.498553926564
  [ok] (40000, 1e-9) is admissible: both sides of (9.1) below 0.499
    (40000, 2.5e-9): sides 0.497860360284 0.499246767231
  [ok] (40000, 2.5e-9) is not admissible: second side above 0.499
    clock window: exponent = 1/2 at kappa 0.692736; pieces end at 2k/3 at kappa 0.708630
  [ok] exponent above 1/2 at 0.6927 and below at 0.6928
  [ok] pieces end before 2k/3 at 0.708 and not at 0.709
  [ok] lim r/k in (0.0937, 0.0938) and 1/4 + 4 lim r/k < 2/3   0.09373819
    Lemma 8.2 and section 6 exponents: 0.005054, 0.159474, 0.277368, 3.509474, 0.599383
  [ok] Lemma 8.2: tau/20 - 0.00042 > 0.004, (7/10) alpha - 19/20 < 0.16, (7/40) alpha > 0.2, 1 + (7/10) log2 12 < 4; section 6: 19/(20 alpha) < 7/10
  [ok] clause (c): 4^0.998 / (3 ln 2) < 2   1.918267
    F4: (2d + log2(12/5)) d m = 34748.8 at m = 40000, margin 0.000446, so log2 X must exceed 7.7899E+7
  [ok] F4: that size exceeds 7.7e7
  [ok] F3: (1 - log5 2) / log2 5 in (0.2451, 0.2452) and 1 / (2 log2 5) in (0.2153, 0.2154)   0.245194, 0.215338
2. clean endpoints in one band by iterating the image of a set
  [ok] 3x + 1, X = 2^14, k = 10: 33 endpoints (pinned 33), below X^0.499
  [ok] 3x + 1, X = 2^16, k = 12: 45 endpoints (pinned 45), below X^0.499
  [ok] 3x + 1, X = 2^18, k = 13: 82 endpoints (pinned 82), below X^0.499
  [ok] 3x + 1, X = 2^20, k = 14: 247 endpoints (pinned 247), below X^0.499
  [ok] 3x + 1, X = 2^22, k = 16: 296 endpoints (pinned 296), below X^0.499
  [ok] 3x + 1, X = 2^24, k = 17: 801 endpoints (pinned 801), below X^0.499
  [ok] 3x + 1, X = 2^16, short clock 8: 352 endpoints (pinned 352), above X^0.499
    5x + 1, X = 2^20, clocks 1..10: [157286, 62912, 25164, 10064, 4026, 1617, 659, 273, 118, 55]
  [ok] F3: 5x + 1 counts at X = 2^20 equal the reviewer's
    X^(log5 2) = 391.68; clocks with more endpoints: [1, 2, 3, 4, 5, 6, 7]; ceil(log5(4X)) = 10
  [ok] F3: at X = 2^20 the clocks 1..7, all below ceil(log5(4X)) = 10, have more than X^(log5 2) endpoints
3. finding F2 at X = 2^48: the piece [8, 11) from the three named paths
  [ok] the three paths are clean in [2^46, 2^48) and share their advances
    k = 34, M = 119, a_8..a_10 = [1, 2, 2], weights [9, 6, 8], named (C, bin) = [(46, 15), (38, 12), (37, 12)]
  [ok] named paths: C = 46, 38, 37 in bins 15, 12, 12; pair sums 84 and 83 in bin sum 27
    all 8 strings (the proof's p = 0): bin energy 420, integer energy 216, bad 204
  [ok] F2: with all 8 strings the bin energy is 420 against the bound 6^3 = 216
    6 strings with position 8 paired (a_8 = 1): bin energy 156, integer energy 90, bad 66
  [ok] F2: with position 8 paired the figures are 156 against 90
4. findings F2 and F4 at X = 2^100, the evidence schedule, Y = X/4
    M = 7899; per piece (pairs, E_bin all, E_int all, bad all, E_bin paired, E_int paired, bad paired):
      (2, 32440, 46656, 0, 5820, 8100, 0)
      (3, 32440, 46656, 0, 2895, 3375, 0)
      (2, 32596, 46656, 52, 5764, 8100, 0)
      (3, 37944, 46656, 0, 3087, 3375, 0)
  [ok] X = 2^100: with all 64 strings the integer energies are 6^6 = 46656
  [ok] F2: bin energies with all strings 32440, 32440, 32596, 37944
  [ok] F2/F4: piece I_3 has 52 bad quadruples with all strings, the others none
  [ok] evidence item 7 figures in the paired model: (5820, 8100), (2895, 3375), (5764, 8100), (3087, 3375), no bad
5. finding F4 at X = 2^153: phase 79/100, Y = X/2, D shifted by 3, piece I_4
    k = 108, r = 10, piece [57, 67), M = 592293: bin energy 40634424, 6^r = 60466176, bad 32
  [ok] F4: at X = 2^153 the reviewer's case has bin energy 40634424 and 32 bad quadruples
    a bad quadruple: strings (1, 1, 1, 1, 1, 1, 2, 1, 1, 1), (2, 1, 1, 1, 1, 1, 1, 1, 1, 1), (1, 1, 2, 2, 1, 2, 2, 2, 2, 1), (2, 1, 2, 2, 1, 2, 1, 2, 2, 2); integer sums 351869 and 529485; bin sums agree modulo M
  [ok] F4: the exhibited quadruple has equal bin sums and unequal integer sums
6. finding F3: the coset family of 5x + 1 at X = 2^30, clock 3
  [ok] closed form: 128t - 1 -> 160t - 1 -> 200t - 1 -> 250t - 1, each with exponent 2
    t from 2097153 to 3984588: 1887436 clean paths with distinct endpoints; X^(log5 2) = 7751.7
  [ok] F3: 1887436 clean endpoints at clock 3, above X^(log5 2)
FAILURES: none
```
