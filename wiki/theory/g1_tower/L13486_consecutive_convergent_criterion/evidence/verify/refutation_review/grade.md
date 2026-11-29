---
name: theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/verify/refutation_review/grade
title: "Grade of the refutation review of L13486 (cycle 1)"
desc: |
  Grade of the refutation-charge review of L13486, by a separately
  started fresh-context grader (Claude Opus 5.5): assignment and contract
  checks, a re-derivation of all four clauses, reruns of the frozen
  evidence and the reviewer's programs, a third route for the convergents
  and for the table, a witness that the uncovered case of the card's
  sentence occurs, and rulings on the findings with seven required and
  two optional corrections word for word. Grade pass; accepted verdict
  refutation-failed; tier 1 asserted as of 2026-11-29 on the conditions
  it lists.
tags: []
sources: []
created: 2026-11-29T11:27:52Z
updated: 2026-11-29T11:27:52Z
---

# Grade of the refutation review of L13486 (cycle 1)

***

## Grader and independence

- **Role.** I am a fresh-context grader, not the author and not the reviewer, given only this grading assignment; model Claude Opus 5.5. I had no part in constructing the claim, its proof, its evidence, the review assignment or the report.
- **Read.** I read these files of the assignment folder in full: `grading_assignment.md`, `assignment.md`, `contract.md`, `independence.md`, `report.md`, and the four files of `subject/` (`statement.md`, `_proof.md`, `evidence/_index.md`, `evidence/main.py`). I read nothing else.
  - I did not open or list any file of the frozen checkout.
  - I did not open the reviewer's scratch folder.
  - I used no git and did not search the web.
- **Other exposure.**
  - The hand-off message described the reviewer's hand-off and the command rules. It carried no mathematics.
  - An org-wide instruction file was shown to me at start. It holds workflow and style guidance, with no mathematics and nothing about this claim. It bound only how I ran commands.
  - I also saw environment metadata.
- **One independence fact for the record.** The report quotes the reviewer's scratch folder. That folder sits in the same commissioning workspace as the grader's scratch folder. My context is separate from the reviewer's, and I did not read its folder.
- **What I ran.** Every program ran under `nice -n 19`, one at a time. The list is in section 3.6 and under "Programs".
- **The subject graded.** It is the frozen extraction in `subject/`, of these repository-relative paths, frozen on 2026-11-29 at 10:02:13Z:
  - `wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/_index.md` (its `statement:` field and Statement section only);
  - `.../_proof.md`;
  - `.../evidence/_index.md`;
  - `.../evidence/main.py`.

  The SHA-256 hashes of the extraction files are:

  | File | SHA-256 |
  | --- | --- |
  | `subject/statement.md` | (removed at filing) |
  | `subject/_proof.md` | (removed at filing) |
  | `subject/evidence/_index.md` | (removed at filing) |
  | `subject/evidence/main.py` | (removed at filing) |
  | `report.md` (as graded) | (removed at filing) |

## 1. The assignment checked against `independence.md`

1. **Refutation charge.** Present (§1). It says agreement is not the goal and asks for serious attacks to be shown.
2. **Statement, convention and consumed rows.**
   - The statement is the `statement:` field at the head of `subject/statement.md`.
   - The convention `[map: T]` and `log2` are stated in §2.
   - The consumed rows are given as **none**, and that is right. I checked the frozen bytes for links and claim identifiers.
     - The only other claim named is L13487, once (`_proof.md` line 91). It is named as a later user of the bound (Ub).
     - (Ub) is proved in place and is used here only for the table. So L13487 is a mention, not a premise.
     - "Plateau of the logarithmic-depth family" is terminology only. The table restates every hypothesis it uses: n = M = 2^(d−6), spread at most 1 about slope 1/2, and an entering value below 2^(3M+2).
     - `main.py` imports a repository helper module for check bookkeeping and argument parsing. That is not a claim.
3. **Exact subject.** The paths and the freeze time are present.
   - **Defect A1:** no pinned revision is named. The assignment explains that the repository names a subject by its paths and the freeze time. If this commission counts as private, item 3 asks for a revision as well.
   - *Ruling: immaterial.*
     - The reviewer read a supplied extraction and never read the repository.
     - I ran the extraction's `main.py`, as a byte-identical copy in the grader's scratch folder, in full mode. Its output is identical to the frozen checkout's full run.
     - This grade pins the extraction by its hashes above.
   - **The cut.** It matches item 3.
     - It carries the `statement:` field and the card's Statement section. That section holds this card's conventions and the consequence sentences, which item 2 and the checklist require to travel.
     - It carries the proof and the evidence, with no `evidence/verify/` (first cycle) and no sentence recounting a review.
     - No Standing, Status, History or Roadmap text travelled, and no tier.
     - The cut's wording names "Conventions and Scope paragraphs", where this card has a Statement section. That is not a defect.
4. **Contract and checklist.** `contract.md` holds the report contract, the independent-route rules, the grading rules, the full checklist and this repository's addition. It cites the evidence contract on another page, which was not supplied. Item 4 does not require it, and the reviewer applied the discipline as the checklist words it. Immaterial.
5. **Verification home and preservation.** Present (§5). It names `evidence/verify/refutation_review/` and asks for code, rerun commands and outputs in the report. Temporary work stays in scratch.
6. **Dependency standing.** Present (§6). This is adequate because no premise is consumed.
7. **Batch and second cycle.** Not applicable: one claim, first cycle (§7).

**Exclusions.**

- Neither the assignment nor the hand-off supplied private plans, narrative, advocacy, sibling verdicts or approach information.
- The list of attacks in the assignment directs attacks. It carries no reconciliation and no verification content, so it strengthens the charge rather than weakening it.
- §2 includes the commissioner's reading of the dependencies. That is the list item 2 requires, and the reviewer was told to check it.

**Assignment result:** valid. The one defect, A1, is immaterial.

## 2. The report checked against the whole contract

- **Subject block.** Present: role and independence facts with model, the paths and freeze time, the scope and convention, the independent reasoning, and the code with rerun commands.
- **Independence section.** Present: the separation from authorship, the allowed material and what was read, a check that the frozen subject was unchanged, and the exposures.
- **Parts (a) to (e).** All present, under identifiable headings.
- **(b) verdicts.** There are verdicts for all 7 canonical modes, the repository's addition, all 12 named patterns, and the two disciplines. I agree with every one. Under "consequence sentences" I add the optional point G1 (section 4).
- **Attacks exhibited.** Present: part (d), "Attacks by surface" (12 items), and the controls.
- **Code.** Four programs are given in full, with run commands, filing commands and the outputs relied on. Each of the three computational legs names its failing inputs and explains how its route differs from the author's.
- **Verdict** is written in full words.

**Observations. None of these voids the report.**

- **R1. Absolute local paths.** The report quotes absolute local paths. They contain an account name and a session-like identifier. No contract part is missing because of this, and the reviewer is identified by role. Whoever files the report should know that these strings will enter the record.
- **R2. A write into the assignment folder.** The reviewer's first mutation run wrote a bytecode cache beside `subject/evidence/main.py`. The reviewer then deleted it. This breached "change nothing outside your scratch folder", and the report does not say how the folder was removed. It was disclosed and reverted.
  - The folder now holds only `_index.md` and `main.py`, with their original timestamps.
  - My full run of a byte-identical copy of `main.py` equals the checkout's output.

  Immaterial.

- **R3. Exposure.** The reviewer disclosed three things: the org-wide instruction file, environment metadata, and seeing the file name `independence.md` in a listing without opening it.
  - None of these is excluded material under `independence.md`.
  - By the content test, nothing in the report could only have come from them. The direction of the attacks follows the assignment's own list.
  - *Ruling: no excluded text reached the reviewer, and the exposure is immaterial.* If the integrator nonetheless treats any of it as excluded text, the record's index page and the card's Standing paragraph state it together with this ruling.

**Contract result:** complete. The report is not void.

## 3. My own re-derivations and checks

### 3.1 Clause (i)

- **The cross-determinant identity.** QP' − Q'P = Q'(QH − P) − Q(Q'H − P'). So the cross determinant has no term below the smaller of the two contacts.
- **The space V_m.**
  - A pair of degree at most m lies in V_m exactly when P is QH cut at degree m and T_m Q = 0. So dim V_m = m + 1 − rank T_m ≥ 1.
  - In a nonzero element, Q ≠ 0, because P cannot have degree at most m and no term below 2m+1 unless P = 0.
  - Also P ≠ 0, because the lowest term of QH has coefficient Q_e c_0 ≠ 0.
- **Uniqueness and rank.** Let π be a convergent of degree m and π' any element of V_m.
  - det(π, π') has degree at most 2m and no term below 2m+1, so it is 0.
  - Coprimality gives Q | Q'. So π' = Rπ, and the degree bound forces R to be a constant.
  - Hence dim V_m = 1 and rank T_m = m.
  - The minor vector is nonzero at rank m. It lies in the kernel, because its product with a row of T_m expands a determinant with a repeated row. So it spans the kernel, and Q is a multiple of it.
- **The reduction step (C4).** Let γ = z^e γ_0 be the monic gcd. Dividing by γ lowers the contact by exactly e ≤ deg γ. So the quotient keeps contact at least 2·deg + 1, and it is a convergent.
- **Consecutive convergents.** Suppose the exact contact w of π satisfies w < m + m'.
  - Then k = w − m lies strictly between m and m', and 2k + 1 ≤ n.
  - A nonzero ψ in V_k equals γχ, with χ a convergent of degree j ≤ k. Consecutiveness forces j ≤ m.
  - If j = m: ψ = Rπ with deg R ≤ k − m. Then ψ has a nonzero term at degree ord(R) + w ≤ 2k.
  - If j < m: det(χ, π) ≠ 0 and has degree at most j + m. Since π has contact at least 2m+1 > j + m, the exact contact of χ is at most j + m < n. Then ψ has a nonzero term at degree at most (k − j) + (j + m) = k + m < 2k.

  Both cases contradict ψ ∈ V_k, so w ≥ m + m'.

  - Then det(π, π') has degree at most m + m' and no term below min(m + m', 2m' + 1) = m + m'. So it is κz^(m+m'), with κ ≠ 0 because the pairs are not proportional.
  - Contact m + m' + 1, which is at most n, would make it vanish. So the exact contact is m + m'.
- **The last convergent.** The same argument applies under "w ≤ n and w < m + n/2". This gives 2k < n, and the degrees in (m, k] are excluded by the hypothesis. The result is w > n or w ≥ m + ⌈n/2⌉.
- **Edge cases I checked:**
  - Degree 0: only (λ, λ), and (1, 1) has contact exactly 1 because c_1 ≥ 1.
  - 2m = n: contact n+1, and there is never an admissible N in (iii).
  - 2m + 1 = n: the bound reads "contact at least n".
  - Contact n+1: covered by "w > n".
  - n = 1: only degree 0 exists.
  - A convergent has Q(0) = P(0) ≠ 0. Elements of V_k that vanish at 0 are handled by the factor z^e.

### 3.2 Clause (ii) and the height bound (Hb)

- **Pulling out the slope.** Write c_(r−k') = 2^(ρr) 2^(−ρk') 2^(e_(r−k')). This pulls out 2^(ρ(m²+k)), because Σ_(r=m+1)^(2m) r − Σ_(k'≠k) k' = m(3m+1)/2 − m(m+1)/2 + k = m² + k.
- **The size bound.** The remaining entries have r − k' in [1, 2m], so each is at most 2^(E+). Hadamard's inequality, proved in the text by Gram–Schmidt, then gives the size bound.
- **The 2-adic bound.** Each Leibniz term is ±2^(ρ(m²+k) + Σe), with Σe ≥ mE−.
- **(Hb).**
  - |q̂|_q < 2·m^(m/2)·2^(ρm² + mE+), because 2^ρ q ≤ 2q < 1/2. This is the only use of ρ ≤ 1. The hypothesis ρ ≥ 0 is never used.
  - μ_N ≥ ρm² + ρN + mE− + min_(N−m ≤ i ≤ N) e_i.
  - The ρ terms cancel against s_N = ρN + e_N.
  - Both spreads are at most Δ, because their index sets lie in 0..n.

### 3.3 Clause (iii)

- **Integrality.** I = D^(m+1)(yQ(q) + (1−u)P(q)) is an integer, because D^m q^k = 2^(ak) 3^(d(m−k)).
- **The window identity.** (W) gives yQ(q) + (1−u)P(q) = Q(q)c_N q^N y_N − (1−u)(QH_N − P)(q).
  - QH_N − P has terms only in degrees N..N+m−1. Below N it agrees with QH − P, and P has degree at most m < N.
- **Valuation.** Every monomial has 2-adic valuation at least aN + μ_N, because s is nondecreasing and y_N is an integer. D and c are odd.
- **Size.** |I| < D^(m+1)(y+2)|Q|_q, because Σ c_i q^i < 2.
- **The chain to (A).** A nonzero integer is at least its 2-part. So if I ≠ 0:
  - aN + μ_N < (m+1)·d log2 3 + log2(y+2) + log2|Q|_q.
  - By (W), log2(y+2) = log2 y_N + aN + s_N − dN log2 3 + ε.
  - Substituting gives d log2 3·(N−m−1) < log2 y_N + h_N + ε < log2 y_N + ht(m) + 1/100. That is the negation of (A).
  - Every inequality runs in the stated direction. The strictness of (A) is not even needed.
- **The bound on ε.** ε ≤ log2(1 + (1+u)/(y+1−u)).
  - Here y ≥ 256 and u ≤ (2/3)^7 < 1/17, since 17·128 = 2176 < 2187.
  - So (1+u)/(y+1−u) < 18/(17·256) < 1/241, and ε < 1/(241 ln 2) < 0.006 < 1/100.

### 3.4 Clause (iv) and the sentences after the clauses

- **Clause (iv).** If both convergents force vanishing, the nonzero vector (y, 1−u) lies in the kernel of the 2×2 matrix of values at q. Then κq^(m+m') = 0, which is impossible.
  - Clause (iv) needs from (i) only the monomial determinant at 2m' ≤ n, which 2m'+1 ≤ n supplies.
  - If each convergent used its own (ρ, Δ), (iv) would still hold, as the reviewer says.
- **"So no integer y ≥ 2^8 follows…".** This is correct when "pass (A)" means "satisfy (A) at some N as in (iii)", which is how (A) is introduced. See G1.
- **"…does not vanish at q".** True, since q ≠ 0.

### 3.5 Section 7 and the table

- **(Ub).** It holds with B = 3M+2 ≥ 9: log2(2^B + 1) < B + 1/100, and −e_N ≤ Δ because e_0 = 0.
- **y ≥ 2^8.** A follower has y ≡ −1 mod 2^d, so y ≥ 2^d − 1 ≥ 2^8 at the tabulated depths.
- **The margin.** Expanding the display gives margin(m) = (2m+1)(a + 1/2) − (m+1)·d log2 3 − B − m − 151/50 − (m/2) log2 m.
  - At d = 11 (a = 15, B = 98) it is 12.5654·m − 102.9546 − (m/2) log2 m.
  - That is −4.1305 at m = 9 and +6.0899 at m = 10. My decimal run reproduces both values.
- **"(A) at N = 2m+1 can hold only when Δ < d log2 3".** True. In fact Δ < d log2 3·m/(m+1).

### 3.6 Reruns

| Run | Result |
| --- | --- |
| Frozen evidence, exact command, `--quick` | 25 checks `[ok]`, exit 0, 0.83 s; identical to the report |
| Frozen evidence, exact command, full | 26 checks `[ok]`, exit 0, about 23 s; identical to the report |
| Extraction's `main.py`, as a byte-identical copy in the grader's scratch folder, full | output identical to the frozen checkout's run |
| `table_exact.py` | identical to the report; TABLE AGREES |
| `convergents_independent.py` | identical to the report; ALL HOLD |
| `orbits_independent.py` | identical to the report; ALL HOLD; 185 s CPU |
| `mutate_evidence.py` | M0 0, M1 1, M2 1; identical failure lines |

- I copied the reviewer's four programs from `report.md` into the grader's scratch folder. `compare_blocks.py` confirmed them byte-identical to the fenced blocks.
- I ran `mutate_evidence.py` against the scratch copy of `main.py`, so nothing was written beside the assignment folder.

### 3.7 My own computations (code and outputs under "Programs")

- **`table_decimal.py`.** This is a third route for the table. It transcribes the Section 7 display term by term, without rearranging it, in 80-digit decimal arithmetic. It evaluates every degree at all eight depths, d = 20 included.
  - All eight rows agree, including "none" at d = 10 and "fails at the degree just below".
  - The smallest |margin| met is 2.22, so every sign is decided with room to spare.
  - This route shares no primitive with the author's (256-bit balls, a pairwise scan) or the reviewer's (a bit-length comparison of a rearranged inequality, with a concavity shortcut at d = 20).
- **`convergents_euclid.py`.** This is a third route for clause (i).
  - For each m, it finds the convergents with the extended Euclidean algorithm over Q, on z^(2m+1) and H mod z^(2m+1).
  - It certifies each degree by requiring dim V_m, computed separately by its own integer elimination of the joint system, to equal m − D + 1. Here D is the degree of the Euclidean pair.
  - It uses neither the rank of T_m nor the minor vector to find convergents, and it relies on no theorem about the Euclidean algorithm.
  - Over all 8,190 words with n ≤ 12, plus 40 words of 24 and 40 blocks, every leg held. That covers 52,562 degree certificates and 28,795 convergents of degree at least 1. The legs are uniqueness, rank m, Q proportional to the minor vector, exact contact m+m', the monomial determinant, the last-convergent bound, and both bounds of (ii).
  - Controls:
    - 7,781 degrees have rank T_m = m but no convergent. So the author's search rightly also requires a coprime pair.
    - 18,819 non-consecutive pairs have a non-monomial determinant.
    - 7,756 degrees have dim V_m ≥ 2.
- **`f2_witness.py`.** This shows that the case of finding F2 occurs.
  - At d = 11 (M = 32, tabulated value 10), it builds plateau words with spread at most 1 about slope 1/2.
  - 60 of the 64 words tried have convergent degrees whose only member in [10, 15] is one degree k, plus degree 16.
  - The first witness is the word `11001010101100101010110011001010`, with convergent degrees [0, 1, 2, 3, 4, 8, 9, 10, 16].
    - The degree-10 convergent has exact contact 26 and a nonzero monomial cross determinant with the degree-16 one.
    - (10, 16) are consecutive and both at least the tabulated value. Clause (iv) does not apply to them, since 2·16 + 1 = 33 > 32.
    - The least integer that follows this window has 496 bits. So no follower has an entering value below 2^98, and the card's conclusion holds for this window. It is simply not supplied by (iv).
- **`apply_corrections.py`.** It applies every correction of section 5 to scratch copies.
  - Each old text occurs exactly once.
  - The corrected `main.py` passes 24 checks in quick mode and 25 in full mode, with exit status 0. Its full output differs from the frozen output only by the removed rank line and the count.

## 4. Rulings on the findings

**F1: the rank leg can never fail, and the page misdescribes the search. Accepted; a correction is required.**

- `convergents()` admits a degree m only when `fmpz_mat(rows).rank() >= m`. A matrix with m rows has rank at most m, so every admitted degree has rank exactly m.
- The leg "(i) rank m at every convergent degree" then recomputes that same rank on the same degrees. No input can make it fail.
- The evidence page lists the rank as checked. It also says the convergents are computed "from their definition, by the rank". In fact the search assumes clause (i)'s rank statement, as the docstring of `main.py` admits.
- These are harness-coverage statements that are false as written. The proof does not rest on the evidence.
- Corrections C2–C7 delete the leg and make the page and docstring say what the search assumes. All of them lie outside the `statement:` field.

**F2: the last sentence of "Size of the condition" has no upper bound on the degrees. Accepted; a correction is required.**

- Read literally, the sentence covers a pair of consecutive degrees (k, M/2) with k at least the tabulated value. Clause (iv) needs 2m'+1 ≤ n, and (iii) admits no N at degree M/2, so nothing in the subject proves the sentence there.
- `f2_witness.py` shows the case is real: 60 plateau words at d = 11 realize it.
- For the witness tested, the conclusion is still true, because its least follower has 496 bits. So the statement is unproved there, not refuted.
- In every other case, the two least convergent degrees in [m0, (M−1)/2] are consecutive and covered by (iv).
- Correction C1 bounds the sentence as proof Section 7 already does. It lies outside the `statement:` field.

**F3: the evidence never meets a case in which (A) holds. Accepted as informational; no change required.**

- My reruns confirm it: largest margins −60.66 (full run), −101.09 (quick run) and −33.73 (the reviewer's orbits).
- The page already says this under "What is not checked".
- Mutation M2 shows the (iii) and (iv) legs can fail, so they are not decoration.
- The page's item 4 does not say at which values of N (A) is decided. Correction O1 states it; it is optional and outside the `statement:` field.

**F4: three minor points. Accepted as informational; no change required.**

- The `statement:` field and the Statement section agree.
- The section's omission of n ≥ 1 is harmless.
- ρ ≥ 0 is never used.
- (iv) holds even with a separate (ρ, Δ) for each convergent.

**Grader's observation G1: optional.**

- The sentence "So no integer `y >= 2^8` follows a window in which two consecutive convergents both pass (A) for that y" is right under its natural reading, as the reviewer found. "Pass (A)" there means "at some N as in (iii)".
- Read with (A) at an unrestricted N, it would claim more. Above the contact, (A) can hold without forcing anything; the author's control (b) shows that the valuation bound fails there.
- Correction O2 makes the reading explicit. It is optional and outside the `statement:` field.

**Grader's observation G2: informational.**

- `_proof.md` Section 2 says that L13487 "proves it again for its own use". This is a statement about another claim, and it cannot be checked within this subject.
- It is not load-bearing here. I make no correction. The integrator may check it against L13487 when filing.

## 5. Corrections, word for word

- Each old text below is copied from the frozen extraction and occurs exactly once in its file.
- The new text replaces it exactly, line breaks included.
- If the card's own bytes wrap an old text differently from the extraction, the old text is the same words in the card's wrapping. The new text keeps the wrapping given here.
- No correction touches the `statement:` field.

### Required (the grade depends on these)

**C1 (F2).** File `wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/_index.md`, Statement section, paragraph "Size of the condition". This is outside the `statement:` field.

Old:
```text
So no such integer follows a plateau whose convergents include
two consecutive degrees from the tabulated value on.
```
New:
```text
So no such integer follows a plateau whose convergents include
two consecutive degrees `m < m'` with m at least the tabulated value
and `m' <= (M-1)/2`.
```

**C2 (F1).** File `.../L13486_consecutive_convergent_criterion/evidence/_index.md`. This is outside the `statement:` field.

Old:
```text
The convergents are computed from their
definition, by the rank of the matrix `T_m` and its vector of minors.
```
New:
```text
The convergents are found from the matrix
`T_m` and its vector of minors: a degree m is tried only when `T_m`
has rank m, which clause (i) proves of every convergent degree, and
it is kept when the minor vector gives a coprime pair of degree m.
```

**C3 (F1).** Same file.

Old:
```text
2. Clause (i) of [the claim](../_index.md): the rank of `T_m` at each
   convergent degree; the exact contact `m + m'` and the monomial cross
   determinant of consecutive convergents; the contact of the last
   convergent.
```
New:
```text
2. Clause (i) of [the claim](../_index.md): the exact contact `m + m'`
   and the monomial cross determinant of consecutive convergents; the
   contact of the last convergent.
```

**C4 (F1).** Same file.

Old:
```text
and the clauses themselves rest on the proof. The run proves no general
statement.
```
New:
```text
and the clauses themselves rest on the proof. The rank statement of
clause (i) is not tested, since the search for convergents assumes it.
The run proves no general statement.
```

**C5 (F1).** File `.../L13486_consecutive_convergent_criterion/evidence/main.py`, module docstring. This is outside the `statement:` field.

Old:
```text
2. Clause (i): T_m has rank m at each convergent degree; consecutive
   convergents of degrees m < m' have exact contact m + m' and cross
   determinant kappa z^(m+m') with kappa != 0; the last convergent of
   degree m with 2m+1 <= n has contact at least min(m + ceil(n/2), n).
```
New:
```text
2. Clause (i): consecutive convergents of degrees m < m' have exact
   contact m + m' and cross determinant kappa z^(m+m') with kappa != 0;
   the last convergent of degree m with 2m+1 <= n has contact at least
   min(m + ceil(n/2), n). The rank of T_m is not tested: the search
   above admits a degree only when T_m has rank m.
```

**C6 (F1).** Same file, in `NAMES`. Delete this line, with nothing in its place:
```text
    "(i) rank m at every convergent degree",
```

**C7 (F1).** Same file, in `check_instances`. Delete these three lines, with nothing in their place:
```text
                for cv in convs[1:]:
                    rank = fmpz_mat(matrix(c, cv["m"])).rank()
                    tally.record("(i) rank m at every convergent degree", rank == cv["m"])
```

After C5–C7, the program prints these results, with no line naming "(i) rank m":

| Run | Checks | Exit status |
| --- | --- | --- |
| `--quick` | `ALL CHECKS PASS (24 checks)` | 0 |
| full | `ALL CHECKS PASS (25 checks)` | 0 |

I verified this on scratch copies.

### Optional (the grade does not depend on these)

If made, each must be made exactly as given and disclosed like the required ones.

**O1 (F3).** File `.../evidence/_index.md`. This is outside the `statement:` field.

Old:
```text
4. Clause (iii): the cleared integer is 0 or has the stated valuation,
   it has the stated size, and (A) never holds while it is not 0.
```
New:
```text
4. Clause (iii), at `N = 2m+1` and at the least of the contact and n:
   the cleared integer is 0 or has the stated valuation, it has the
   stated size, and (A) never holds while it is not 0.
```

**O2 (G1).** File `.../_index.md`, Statement section, the sentence after the clauses. This is outside the `statement:` field.

Old:
```text
convergents both pass (A) for that y.
```
New:
```text
convergents both pass (A) for that y, each at some N as in (iii).
```

## 6. Grade

- **Grade: pass.** The assignment is valid, and its one defect is immaterial. The report meets the whole contract. Its independence record is sound, and no excluded text reached the reviewer.
- **Accepted verdict: refutation-failed.** I re-derived the proof of clauses (i) to (iv) in full and found no gap. Its reasoning survives every attack the report makes and the ones I added, and no consumed premise exists.
- The defects found lie outside the `statement:` field: F1 in the evidence, and F2 in a consequence sentence of the Statement section. Corrections C1–C7 repair them.

## 7. Tier

I assert **tier 1** for claim L13486, as of 2026-11-29. The tier covers the frozen `statement:` field, clauses (i) to (iv), under `[map: T]`. It holds under these conditions:

1. Corrections C1–C7 are made exactly as specified in section 5. No other reviewed byte changes, except O1 or O2 if they are made exactly as given. The card discloses the corrected places as where the current text differs from the reviewed text.
2. The `statement:` field stays exactly as frozen on 2026-11-29 at 10:02:13Z. Any change to it voids this assertion and needs a fresh blind review.
3. The repository's frozen bytes of `_proof.md`, `evidence/_index.md` and `evidence/main.py` match the extraction hashes in the first section. The `statement:` field and Statement section match `subject/statement.md`.
4. The report is filed unchanged at `evidence/verify/refutation_review/` with its four programs, each byte-identical to its fenced block, and with this grade beside it.
5. The dependency reading is that the frozen proof consumes no claim. The assertion depends on no ledger row.
6. The record carries the exposure ruling of section 2 (R3: immaterial).
7. Every surface that records this acceptance writes the verdict as **refutation-failed** in full, names the grade **pass**, and names conditions 1–6.

## Programs

Each program below is in the grader's scratch folder (`own/` under it). Each runs as shown, from any directory.

### compare_blocks.py

Command:

    nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/own/compare_blocks.py <the assignment folder>/report.md <the grader's scratch folder>/reviewer

```python
"""Compare the python fenced blocks of the report with the transcribed files."""

import sys
from pathlib import Path

report = Path(sys.argv[1]).read_text()
folder = Path(sys.argv[2])
names = ["table_exact.py", "convergents_independent.py", "orbits_independent.py", "mutate_evidence.py"]

blocks = []
lines = report.split("\n")
i = 0
while i < len(lines):
    if lines[i].strip() == "```python":
        j = i + 1
        body = []
        while lines[j].strip() != "```":
            body.append(lines[j])
            j += 1
        blocks.append("\n".join(body) + "\n")
        i = j
    i += 1

print(f"python blocks in the report: {len(blocks)}")
ok = len(blocks) == len(names)
for name, block in zip(names, blocks):
    text = (folder / name).read_text()
    same = text == block
    ok &= same
    print(f"{name}: identical to its block: {same} ({len(block.splitlines())} lines)")
print("ALL IDENTICAL" if ok else "MISMATCH")
```

Output:
```
python blocks in the report: 4
table_exact.py: identical to its block: True (96 lines)
convergents_independent.py: identical to its block: True (312 lines)
orbits_independent.py: identical to its block: True (199 lines)
mutate_evidence.py: identical to its block: True (63 lines)
ALL IDENTICAL
```

### table_decimal.py

Command:

    nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/own/table_decimal.py

```python
"""Grader's check of the table in "Size of the condition" of L13486.

Route: the display of proof Section 7 is transcribed term by term, without
algebraic rearrangement, and evaluated in decimal arithmetic at 80
significant digits (Python's decimal module, correctly rounded ln) at EVERY
degree m = 1..floor((M-1)/2) for all eight tabulated depths, d = 20
included. This differs from the author's route (arb balls at 256 bits,
pairwise (m, m+1) scan) and from the reviewer's (rearranged integer
comparison by bit length, plus a concavity shortcut at d = 20).

    margin(m) = d log2(3) m
                - [ B + g (2m+1) + 1 + 1/100 + ht(m) + 1/100 ],
    B = 3M + 2,  g = d log2 3 - a - 1/2,  ht(m) = 1 + (m/2) log2 m + (m+1).

A row's "least degree" is read as the card defines it: the least m with
2m+3 <= M from which margin > 0 at every degree up to floor((M-1)/2); the
card also says the margin fails at the degree just below. The smallest
|margin| met is printed, to show that 80 digits decide every sign with room.
"""

from decimal import Decimal, getcontext

getcontext().prec = 80
LN2 = Decimal(2).ln()
LOG2_3 = Decimal(3).ln() / LN2
CARD = {10: None, 11: 10, 12: 16, 13: 31, 14: 52, 15: 104, 16: 183, 20: 2376}


def depth_a(d: int) -> int:
    """Return a = floor(d log2 3) - 2, by decimal and checked by integers."""
    a_dec = int((d * LOG2_3).to_integral_value(rounding="ROUND_FLOOR")) - 2
    a_int = (3**d).bit_length() - 1 - 2
    assert a_dec == a_int and 2 ** (a_int + 2) < 3**d < 2 ** (a_int + 3)
    return a_int


def margin(d: int, m: int) -> Decimal:
    """Return the Section 7 margin at degree m, contact 2m + 1."""
    a = depth_a(d)
    big_m = 2 ** (d - 6)
    big_b = 3 * big_m + 2
    g = d * LOG2_3 - a - Decimal(1) / 2
    log_term = Decimal(m) / 2 * (Decimal(m).ln() / LN2)
    ht = 1 + log_term + (m + 1)
    rhs = big_b + g * (2 * m + 1) + 1 + Decimal(1) / 100 + ht + Decimal(1) / 100
    return d * LOG2_3 * m - rhs


def main() -> int:
    bad = 0
    for d, card in CARD.items():
        big_m = 2 ** (d - 6)
        top = (big_m - 1) // 2
        values = {m: margin(d, m) for m in range(1, top + 1)}
        smallest = min(abs(v) for v in values.values())
        least = None
        for m in range(1, top + 1):
            if 2 * m + 3 <= big_m and all(values[j] > 0 for j in range(m, top + 1)):
                least = m
                break
        below_fails = least is None or least == 1 or values[least - 1] < 0
        positive = [m for m, v in values.items() if v > 0]
        interval = not positive or positive == list(range(positive[0], positive[-1] + 1))
        ok = least == card and below_fails
        bad += not ok
        edge = ""
        if least is not None:
            edge = (f"; margin({least - 1}) = {values[least - 1]:.4f}, "
                    f"margin({least}) = {values[least]:.4f}")
        print(f"d={d} M={big_m} a={depth_a(d)} top={top}: least degree {least} "
              f"(card {card}){edge}; margin(top) = {values[top]:.4f}; "
              f"positive degrees {positive[0] if positive else None}..{positive[-1] if positive else None}, "
              f"an interval: {interval}; smallest |margin| {smallest:.3e}; agrees: {ok}")
    print("TABLE AGREES" if bad == 0 else f"TABLE DISAGREES in {bad} rows")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
```

Output (exit status 0):
```
d=10 M=16 a=13 top=7: least degree None (card None); margin(top) = 5.8573; positive degrees 7..7, an interval: True; smallest |margin| 2.222e+0; agrees: True
d=11 M=32 a=15 top=15: least degree 10 (card 10); margin(9) = -4.1305, margin(10) = 6.0899; margin(top) = 56.2249; positive degrees 10..15, an interval: True; smallest |margin| 4.131e+0; agrees: True
d=12 M=64 a=17 top=31: least degree 16 (card 16); margin(15) = -3.1345, margin(16) = 9.1476; margin(top) = 189.0644; positive degrees 16..31, an interval: True; smallest |margin| 3.134e+0; agrees: True
d=13 M=128 a=18 top=63: least degree 31 (card 31); margin(30) = -2.8632, margin(31) = 9.3456; margin(top) = 390.5069; positive degrees 31..63, an interval: True; smallest |margin| 2.863e+0; agrees: True
d=14 M=256 a=20 top=127: least degree 52 (card 52); margin(51) = -11.0195, margin(52) = 3.2264; margin(top) = 1043.4457; positive degrees 52..127, an interval: True; smallest |margin| 3.226e+0; agrees: True
d=15 M=512 a=21 top=255: least degree 104 (card 104); margin(103) = -10.4163, margin(104) = 3.7412; margin(top) = 2084.9439; positive degrees 104..255, an interval: True; smallest |margin| 3.741e+0; agrees: True
d=16 M=1024 a=23 top=511: least degree 183 (card 183); margin(182) = -5.4995, margin(183) = 10.6639; margin(top) = 5169.6878; positive degrees 183..511, an interval: True; smallest |margin| 5.500e+0; agrees: True
d=20 M=16384 a=29 top=8191: least degree 2376 (card 2376); margin(2375) = -11.2208, margin(2376) = 8.7516; margin(top) = 113029.4452; positive degrees 2376..8191, an interval: True; smallest |margin| 8.752e+0; agrees: True
TABLE AGREES
```

### convergents_euclid.py

Command:

    nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/own/convergents_euclid.py

```python
"""Grader's independent check of clauses (i) and (ii) of L13486 by the Euclidean algorithm.

Route (differs from the author's rank-and-minors search and from the
reviewer's flint nullspace with a certificate): for each m with 2m <= n the
extended Euclidean algorithm over Q (own Fraction polynomial code) is run on
z^(2m+1) and H mod z^(2m+1) and stopped at the first remainder of degree
<= m. It gives a pair E_m = (t, r) with t H = r mod z^(2m+1). The program
checks that E_m has degree D <= m and contact at least 2m+1, so that the
multiples alpha E_m with deg alpha <= m - D form a subspace of V_m of
dimension m - D + 1. It computes dim V_m separately, as the nullity of the
joint linear system for (Q_0..Q_m, P_0..P_m), by its own exact integer
elimination, and requires the two dimensions to agree. Then V_m is exactly
the multiples of E_m, so a convergent of degree m exists exactly when E_m is
coprime of degree m. No theorem about the Euclidean algorithm and no
statement of the claim is used to enumerate the convergents.

Clause (i) is then tested on the convergents so found: (1, 1) at degree 0;
dim V_m = 1 at each convergent degree m >= 1 (uniqueness); rank T_m = m
there; Q proportional to the signed minor vector (own Fraction
determinants); consecutive convergents have exact contact m + m' and cross
determinant kappa z^(m+m') with kappa != 0; the last convergent with
2m+1 <= n has contact at least min(m + ceil(n/2), n). Clause (ii)'s two
bounds on the minor vector are tested exactly at slopes 0, 1/2 and 1.
Controls: degrees with rank T_m = m but no convergent (so rank m alone does
not admit a degree); non-consecutive convergents whose cross determinant is
not a monomial; degrees with dim V_m >= 2 (the degenerate case is met).

Windows: every word with 1 <= n <= 12, and 40 structured or random words
of 24 and 40 blocks.
"""

import random
from fractions import Fraction
from math import gcd


def trim(p):
    """Drop trailing zero coefficients."""
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def deg(p):
    """Return the degree of a coefficient list (-1 for zero)."""
    return len(trim(p)) - 1


def p_sub(a, b):
    """Return a - b."""
    n = max(len(a), len(b))
    return trim([(a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0) for i in range(n)])


def p_mul(a, b):
    """Return a b."""
    a, b = trim(a), trim(b)
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] += x * y
    return trim(out)


def p_divmod(a, b):
    """Return the quotient and remainder of a by b over Q."""
    a, b = trim([Fraction(x) for x in a]), trim([Fraction(x) for x in b])
    quot = [Fraction(0)] * max(len(a) - len(b) + 1, 0)
    while len(a) >= len(b):
        shift = len(a) - len(b)
        coef = a[-1] / b[-1]
        quot[shift] = coef
        for i, x in enumerate(b):
            a[i + shift] -= coef * x
        assert a[-1] == 0
        a = trim(a)
    return trim(quot), a


def p_gcd(a, b):
    """Return a gcd of a and b over Q (not normalized)."""
    a, b = trim(a), trim(b)
    while b:
        a, b = b, p_divmod(a, b)[1]
    return a


def primitive(t, r):
    """Scale a rational pair to coprime integer coefficients."""
    coeffs = [Fraction(x) for x in t + r]
    den = 1
    for x in coeffs:
        den = den * x.denominator // gcd(den, x.denominator)
    t = [int(Fraction(x) * den) for x in t]
    r = [int(Fraction(x) * den) for x in r]
    g = 0
    for x in t + r:
        g = gcd(g, x)
    return [x // g for x in t], [x // g for x in r]


def euclid_pair(c, m):
    """Run the extended Euclidean algorithm on z^(2m+1) and H mod z^(2m+1)."""
    k = 2 * m + 1
    r_prev = [Fraction(0)] * k + [Fraction(1)]
    r_cur = trim([Fraction(x) for x in c[:k]])
    t_prev, t_cur = [], [Fraction(1)]
    while deg(r_cur) > m:
        quot, rem = p_divmod(r_prev, r_cur)
        r_prev, r_cur = r_cur, rem
        t_prev, t_cur = t_cur, p_sub(t_prev, p_mul(quot, t_cur))
    return primitive(trim(t_cur), trim(r_cur))


def exact_contact(q, p, c, n):
    """Return the largest N <= n+1 with no term of Q H - P below N."""
    for t in range(n + 1):
        coeff = sum(q[k] * c[t - k] for k in range(min(t, len(q) - 1) + 1))
        coeff -= p[t] if t < len(p) else 0
        if coeff:
            return t
    return n + 1


def rank_int(rows):
    """Return the rank over Q of an integer matrix, by exact row reduction."""
    a = [list(row) for row in rows]
    rank = 0
    ncols = len(a[0]) if a else 0
    for col in range(ncols):
        piv = next((i for i in range(rank, len(a)) if a[i][col]), None)
        if piv is None:
            continue
        a[rank], a[piv] = a[piv], a[rank]
        p = a[rank][col]
        for i in range(rank + 1, len(a)):
            f = a[i][col]
            if f:
                row = [x * p - y * f for x, y in zip(a[i], a[rank])]
                g = 0
                for x in row:
                    g = gcd(g, x)
                a[i] = [x // g for x in row] if g > 1 else row
        rank += 1
    return rank


def det_frac(mat):
    """Return the determinant of a square integer matrix, by Fraction elimination."""
    a = [[Fraction(x) for x in row] for row in mat]
    n = len(a)
    result = Fraction(1)
    for col in range(n):
        piv = next((i for i in range(col, n) if a[i][col] != 0), None)
        if piv is None:
            return 0
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
            result = -result
        p = a[col][col]
        result *= p
        for i in range(col + 1, n):
            f = a[i][col] / p
            if f:
                for j in range(col, n):
                    a[i][j] -= f * a[col][j]
    assert result.denominator == 1
    return int(result)


def joint_nullity(c, m):
    """Return dim V_m from the joint system on (Q_0..Q_m, P_0..P_m)."""
    rows = []
    for t in range(2 * m + 1):
        row = [0] * (2 * m + 2)
        for k in range(min(t, m) + 1):
            row[k] = c[t - k]
        if t <= m:
            row[m + 1 + t] = -1
        rows.append(row)
    return 2 * m + 2 - rank_int(rows)


def t_matrix(c, m):
    """Return T_m = (c_(r-k)), m+1 <= r <= 2m, 0 <= k <= m."""
    return [[c[r - k] for k in range(m + 1)] for r in range(m + 1, 2 * m + 1)]


def minor_vector(c, m):
    """Return qhat_k = (-1)^k det(T_m without column k)."""
    rows = t_matrix(c, m)
    return [
        (-1) ** k * det_frac([[row[j] for j in range(m + 1) if j != k] for row in rows])
        for k in range(m + 1)
    ]


def v2(x):
    """Return the 2-adic valuation of a nonzero integer."""
    x = abs(x)
    return (x & -x).bit_length() - 1


def convergents(c, n, rec, stats, top=None):
    """Return [(m, Q, P, dimV, rank)] for every convergent with m <= top."""
    out = []
    top = n // 2 if top is None else top
    for m in range(top + 1):
        q, p = euclid_pair(c, m)
        big_d = max(deg(q), deg(p))
        rec("EEA pair: degree <= m and contact >= 2m+1",
            big_d <= m and exact_contact(q, p, c, n) >= 2 * m + 1)
        dim = joint_nullity(c, m)
        rec("dim V_m = m - D + 1 (V_m is the multiples of the EEA pair)", dim == m - big_d + 1)
        stats["degenerate_dim"] += dim >= 2
        rank = rank_int(t_matrix(c, m)) if m else 0
        if deg(p_gcd(q, p)) == 0 and big_d == m:
            out.append((m, q, p, dim, rank))
        else:
            stats["absent"] += 1
            stats["rank_m_no_conv"] += m >= 1 and rank == m
    return out


def check_window(word, rec, stats):
    """Run every leg on one window."""
    n = len(word)
    s = [0]
    for b in word:
        s.append(s[-1] + b)
    c = [2**x for x in s]
    convs = convergents(c, n, rec, stats)
    stats["windows"] += 1
    stats["convergents"] += len(convs)
    m0, q0, p0, _, _ = convs[0]
    rec("(1, 1) is the convergent of degree 0", m0 == 0 and q0 == p0 and len(q0) == 1)
    for m, q, p, dim, rank in convs[1:]:
        rec("uniqueness: dim V_m = 1 at a convergent degree", dim == 1)
        rec("rank T_m = m at a convergent degree", rank == m)
        qhat = minor_vector(c, m)
        qq = q + [0] * (m + 1 - len(q))
        rec("Q proportional to the minor vector (nonzero)",
            any(qhat) and all(qq[i] * qhat[j] == qq[j] * qhat[i]
                              for i in range(m + 1) for j in range(m + 1)))
        for rho in (Fraction(0), Fraction(1, 2), Fraction(1)):
            e = [s[i] - rho * i for i in range(n + 1)]
            e_hi, e_lo = max(e[1 : 2 * m + 1]), min(e[1 : 2 * m + 1])
            size_ok = val_ok = True
            for k in range(m + 1):
                if qhat[k] == 0:
                    continue
                two_x = 2 * (rho * (m * m + k) + m * e_hi)
                assert two_x.denominator == 1
                two_x = int(two_x)
                left = qhat[k] ** 2 * 2 ** max(0, -two_x)
                right = m**m * 2 ** max(0, two_x)
                size_ok &= left <= right
                val_ok &= v2(qhat[k]) >= rho * (m * m + k) + m * e_lo
            rec("(ii) size bound on the minor vector", size_ok)
            rec("(ii) 2-adic bound on the minor vector", val_ok)
    contacts = [exact_contact(q, p, c, n) for _, q, p, _, _ in convs]
    for i in range(len(convs) - 1):
        m, q, p = convs[i][:3]
        m2, q2, p2 = convs[i + 1][:3]
        rec("consecutive: exact contact m + m'", contacts[i] == m + m2)
        det = p_sub(p_mul(q, p2), p_mul(q2, p))
        rec("consecutive: cross determinant kappa z^(m+m'), kappa != 0",
            deg(det) == m + m2 and not any(det[: m + m2]))
    for i in range(len(convs) - 2):
        m, q, p = convs[i][:3]
        q3, p3 = convs[i + 2][1:3]
        det = p_sub(p_mul(q, p3), p_mul(q3, p))
        stats["nonconsecutive_not_monomial"] += sum(1 for x in det if x) > 1
    usable = [i for i, cv in enumerate(convs) if 2 * cv[0] + 1 <= n]
    i = usable[-1]
    rec("last convergent: contact >= min(m + ceil(n/2), n)",
        contacts[i] >= min(convs[i][0] + (n + 1) // 2, n))


def main():
    counts, bad = {}, {}

    def rec(name, ok):
        counts[name] = counts.get(name, 0) + 1
        bad[name] = bad.get(name, 0) + (not ok)

    stats = dict(windows=0, convergents=0, absent=0, degenerate_dim=0,
                 rank_m_no_conv=0, nonconsecutive_not_monomial=0)
    for n in range(1, 13):
        for x in range(2**n):
            check_window([(x >> i) & 1 for i in range(n)], rec, stats)
    print(f"exhaustive n <= 12: {stats['windows']} windows, {stats['convergents']} convergents, "
          f"{stats['absent']} degrees without a convergent")
    rng = random.Random(1348629)
    for n in (24, 40):
        words = [[0] * n, [1] * n, [i % 2 for i in range(n)],
                 [bin(i).count("1") % 2 for i in range(n)],
                 [int(i % 4 == 0) for i in range(n)], [int(i >= n // 3) for i in range(n)]]
        for _ in range(6):
            words.append([rng.randint(0, 1) for _ in range(n)])
            eps = [rng.randint(0, 1) for _ in range(n // 2)]
            words.append([x for e in eps for x in ((1, 0) if e else (0, 1))])
        for _ in range(2):
            per = [rng.randint(0, 1) for _ in range(rng.randint(2, 6))]
            w = [per[i % len(per)] for i in range(n)]
            w[rng.randrange(n // 2, n)] ^= 1
            words.append(w)
        for word in words:
            check_window(word, rec, stats)
    print(f"all: {stats['windows']} windows, {stats['convergents']} convergents, "
          f"{stats['absent']} degrees without a convergent, {stats['degenerate_dim']} degrees with dim V_m >= 2")
    print(f"control: degrees with rank T_m = m but no convergent: {stats['rank_m_no_conv']}")
    print(f"control: non-consecutive pairs with a non-monomial cross determinant: "
          f"{stats['nonconsecutive_not_monomial']}")
    failed = 0
    for name in counts:
        print(f"  {name}: {counts[name] - bad[name]}/{counts[name]} hold")
        failed += bad[name]
    print("ALL HOLD" if failed == 0 else f"FAILURES: {failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
```

Output (exit status 0, 9.3 s):
```
exhaustive n <= 12: 8190 windows, 36638 convergents, 15244 degrees without a convergent
all: 8230 windows, 37025 convergents, 15537 degrees without a convergent, 7756 degrees with dim V_m >= 2
control: degrees with rank T_m = m but no convergent: 7781
control: non-consecutive pairs with a non-monomial cross determinant: 18819
  EEA pair: degree <= m and contact >= 2m+1: 52562/52562 hold
  dim V_m = m - D + 1 (V_m is the multiples of the EEA pair): 52562/52562 hold
  (1, 1) is the convergent of degree 0: 8230/8230 hold
  last convergent: contact >= min(m + ceil(n/2), n): 8230/8230 hold
  uniqueness: dim V_m = 1 at a convergent degree: 28795/28795 hold
  rank T_m = m at a convergent degree: 28795/28795 hold
  Q proportional to the minor vector (nonzero): 28795/28795 hold
  (ii) size bound on the minor vector: 86385/86385 hold
  (ii) 2-adic bound on the minor vector: 86385/86385 hold
  consecutive: exact contact m + m': 28795/28795 hold
  consecutive: cross determinant kappa z^(m+m'), kappa != 0: 28795/28795 hold
ALL HOLD
```

### f2_witness.py

This program needs `convergents_euclid.py` in the same folder.

Command:

    nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/own/f2_witness.py

```python
"""Grader's check that the case of finding F2 occurs on a plateau window.

Depth d = 11: M = 32 blocks, tabulated least degree m0 = 10, top degree
floor((M-1)/2) = 15. The words tried have spread at most 1 about slope 1/2:
b_0 = 1, then 15 pairs from {10, 01} whose choice sequence has period 5
except that choice 12 is flipped, then one free last letter. For each word
the convergents of every degree m <= 16 are enumerated by the grader's
Euclidean route (convergents_euclid.py, which certifies each degree). A
word is a witness when its convergent degrees in [m0, top] are exactly one
degree k and degree M/2 = 16 is also a convergent: then k and 16 are
consecutive convergents from the tabulated value on, while clause (iv)
needs 2*16 + 1 <= 32 and so says nothing about them.

For a witness, the least positive integer that follows the window at
d = 11 is computed from the composed block maps and checked by iterating T
step by step; every follower is congruent to it modulo 2^L. Its bit length
is compared with B = 3M + 2 = 98, the entering bound of the card's sentence.
"""

from fractions import Fraction

from convergents_euclid import convergents, deg, exact_contact, p_mul, p_sub

D, M, M0, TOP = 11, 32, 10, 15


def words():
    """Yield the candidate plateau words of 32 blocks."""
    for pattern in range(32):
        bits = [(pattern >> j) & 1 for j in range(5)]
        eps = [bits[t % 5] for t in range(15)]
        eps[12] ^= 1
        for last in (0, 1):
            yield pattern, last, [1] + [x for e in eps for x in ((1, 0) if e else (0, 1))] + [last]


def least_follower(word):
    """Return the least positive integer following the word at depth D, and L."""
    a = (3**D).bit_length() - 1 - 2
    c = 3**D - 2**D
    big_c, length = 0, 0
    for b in word:
        big_c = 3**D * big_c + c * 2**length
        length += a + b
    mod = 2**length
    y = (-big_c * pow(3 ** (D * len(word)), -1, mod)) % mod
    # literal check of the parity word 1^d 0^(G+b) per block
    x = y
    for b in word:
        for _ in range(D):
            assert x % 2 == 1
            x = (3 * x + 1) // 2
        for _ in range(a - D + b):
            assert x % 2 == 0
            x //= 2
    return y, length


def main():
    counts, bad = {}, {}

    def rec(name, ok):
        counts[name] = counts.get(name, 0) + 1
        bad[name] = bad.get(name, 0) + (not ok)

    stats = dict(windows=0, convergents=0, absent=0, degenerate_dim=0,
                 rank_m_no_conv=0, nonconsecutive_not_monomial=0)
    witnesses = []
    for pattern, last, word in words():
        assert len(word) == M
        s = [0]
        for b in word:
            s.append(s[-1] + b)
        e = [s[i] - Fraction(i, 2) for i in range(M + 1)]
        assert max(e) - min(e) <= 1
        c = [2**x for x in s]
        convs = convergents(c, M, rec, stats)
        degrees = [cv[0] for cv in convs]
        inside = [m for m in degrees if M0 <= m <= TOP]
        if len(inside) == 1 and M // 2 in degrees:
            witnesses.append((pattern, last, word, convs, c))
    print(f"words tried: {2 * 32}; witnesses: {len(witnesses)}")
    for name in counts:
        print(f"  {name}: {counts[name] - bad[name]}/{counts[name]} hold")
    if not witnesses:
        return 1
    pattern, last, word, convs, c = witnesses[0]
    degrees = [cv[0] for cv in convs]
    k = [m for m in degrees if M0 <= m <= TOP][0]
    pi_k = next(cv for cv in convs if cv[0] == k)
    pi_top = next(cv for cv in convs if cv[0] == M // 2)
    contact_k = exact_contact(pi_k[1], pi_k[2], c, M)
    det = p_sub(p_mul(pi_k[1], pi_top[2]), p_mul(pi_top[1], pi_k[2]))
    monomial = deg(det) == k + M // 2 and not any(det[: k + M // 2])
    y, length = least_follower(word)
    print(f"first witness: choice pattern {pattern:05b}, last letter {last}")
    print(f"  word: {''.join(map(str, word))}")
    print(f"  convergent degrees: {degrees}")
    print(f"  consecutive pair from m0 on: ({k}, {M // 2}); 2*{M // 2}+1 = {M + 1} > n = {M}")
    print(f"  exact contact of the degree-{k} convergent: {contact_k} (k + 16 = {k + 16}); "
          f"cross determinant a nonzero monomial of degree {k + 16}: {monomial}")
    print(f"  least follower at d = {D}: bit length {y.bit_length()}, window length L = {length}; "
          f"below 2^{3 * M + 2}: {y < 2 ** (3 * M + 2)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

Output (exit status 0):
```
words tried: 64; witnesses: 60
  EEA pair: degree <= m and contact >= 2m+1: 1088/1088 hold
  dim V_m = m - D + 1 (V_m is the multiples of the EEA pair): 1088/1088 hold
first witness: choice pattern 00001, last letter 0
  word: 11001010101100101010110011001010
  convergent degrees: [0, 1, 2, 3, 4, 8, 9, 10, 16]
  consecutive pair from m0 on: (10, 16); 2*16+1 = 33 > n = 32
  exact contact of the degree-10 convergent: 26 (k + 16 = 26); cross determinant a nonzero monomial of degree 26: True
  least follower at d = 11: bit length 496, window length L = 496; below 2^98: False
```

### apply_corrections.py

Commands:

    PYTHONDONTWRITEBYTECODE=1 nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/own/apply_corrections.py <the assignment folder>/subject <the grader's scratch folder>/corrected
    PYTHONDONTWRITEBYTECODE=1 nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/corrected/evidence__main.py --quick
    PYTHONDONTWRITEBYTECODE=1 nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/corrected/evidence__main.py

```python
"""Apply the grade's corrections to scratch copies of the frozen extraction.

Each old text must occur exactly once in its file. The corrected copies are
written to the output folder; nothing in the extraction is changed.
"""

import sys
from pathlib import Path

subject = Path(sys.argv[1])
out = Path(sys.argv[2])

EDITS = {
    "statement.md": [
        (  # F2 (required)
            "So no such integer follows a plateau whose convergents include\n"
            "two consecutive degrees from the tabulated value on.",
            "So no such integer follows a plateau whose convergents include\n"
            "two consecutive degrees `m < m'` with m at least the tabulated value\n"
            "and `m' <= (M-1)/2`.",
        ),
        (  # G1 (optional)
            "convergents both pass (A) for that y.",
            "convergents both pass (A) for that y, each at some N as in (iii).",
        ),
    ],
    "evidence/_index.md": [
        (  # F1 (required)
            "The convergents are computed from their\n"
            "definition, by the rank of the matrix `T_m` and its vector of minors.",
            "The convergents are found from the matrix\n"
            "`T_m` and its vector of minors: a degree m is tried only when `T_m`\n"
            "has rank m, which clause (i) proves of every convergent degree, and\n"
            "it is kept when the minor vector gives a coprime pair of degree m.",
        ),
        (  # F1 (required)
            "2. Clause (i) of [the claim](../_index.md): the rank of `T_m` at each\n"
            "   convergent degree; the exact contact `m + m'` and the monomial cross\n"
            "   determinant of consecutive convergents; the contact of the last\n"
            "   convergent.",
            "2. Clause (i) of [the claim](../_index.md): the exact contact `m + m'`\n"
            "   and the monomial cross determinant of consecutive convergents; the\n"
            "   contact of the last convergent.",
        ),
        (  # F1 (required)
            "and the clauses themselves rest on the proof. The run proves no general\n"
            "statement.",
            "and the clauses themselves rest on the proof. The rank statement of\n"
            "clause (i) is not tested, since the search for convergents assumes it.\n"
            "The run proves no general statement.",
        ),
        (  # F3 (optional)
            "4. Clause (iii): the cleared integer is 0 or has the stated valuation,\n"
            "   it has the stated size, and (A) never holds while it is not 0.",
            "4. Clause (iii), at `N = 2m+1` and at the least of the contact and n:\n"
            "   the cleared integer is 0 or has the stated valuation, it has the\n"
            "   stated size, and (A) never holds while it is not 0.",
        ),
    ],
    "evidence/main.py": [
        (  # F1 (required)
            "2. Clause (i): T_m has rank m at each convergent degree; consecutive\n"
            "   convergents of degrees m < m' have exact contact m + m' and cross\n"
            "   determinant kappa z^(m+m') with kappa != 0; the last convergent of\n"
            "   degree m with 2m+1 <= n has contact at least min(m + ceil(n/2), n).",
            "2. Clause (i): consecutive convergents of degrees m < m' have exact\n"
            "   contact m + m' and cross determinant kappa z^(m+m') with kappa != 0;\n"
            "   the last convergent of degree m with 2m+1 <= n has contact at least\n"
            "   min(m + ceil(n/2), n). The rank of T_m is not tested: the search\n"
            "   above admits a degree only when T_m has rank m.",
        ),
        (  # F1 (required)
            '    "(i) rank m at every convergent degree",\n',
            "",
        ),
        (  # F1 (required)
            "                for cv in convs[1:]:\n"
            '                    rank = fmpz_mat(matrix(c, cv["m"])).rank()\n'
            '                    tally.record("(i) rank m at every convergent degree", rank == cv["m"])\n',
            "",
        ),
    ],
}

ok = True
for name, edits in EDITS.items():
    text = (subject / name).read_text()
    for old, new in edits:
        found = text.count(old)
        print(f"{name}: old text found {found} time(s): {old.splitlines()[0].strip()[:60]!r}")
        ok &= found == 1
        text = text.replace(old, new)
    target = out / name.replace("/", "__")
    target.write_text(text)
print("ALL EDITS APPLY" if ok else "SOME EDIT DOES NOT APPLY")
```

Output of the first command:
```
statement.md: old text found 1 time(s): 'So no such integer follows a plateau whose convergents inclu'
statement.md: old text found 1 time(s): 'convergents both pass (A) for that y.'
evidence/_index.md: old text found 1 time(s): 'The convergents are computed from their'
evidence/_index.md: old text found 1 time(s): '2. Clause (i) of [the claim](../_index.md): the rank of `T_m'
evidence/_index.md: old text found 1 time(s): 'and the clauses themselves rest on the proof. The run proves'
evidence/_index.md: old text found 1 time(s): '4. Clause (iii): the cleared integer is 0 or has the stated '
evidence/main.py: old text found 1 time(s): '2. Clause (i): T_m has rank m at each convergent degree; con'
evidence/main.py: old text found 1 time(s): '"(i) rank m at every convergent degree",'
evidence/main.py: old text found 1 time(s): 'for cv in convs[1:]:'
ALL EDITS APPLY
```

The corrected program, `--quick`, ends with `ALL CHECKS PASS (24 checks)` and exit status 0. Every other line equals the frozen quick output, except that the rank line is gone.

The full run, diffed against the frozen checkout's full output, has exit status 0:
```
3d2
<   [ok] (i) rank m at every convergent degree (4525 cases)
28c27
< ALL CHECKS PASS (26 checks)
---
> ALL CHECKS PASS (25 checks)
```
