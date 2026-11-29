---
name: theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/verify/refutation_review/grade
title: "Grade: refutation review of claim L13483 (equal-run cycle occupancy floor)"
desc: |
  Grade of the refutation-charge review of L13483, by a separately started
  fresh-context grader (Claude Opus 5.5): assignment and contract checks, a
  re-derivation of the proof, reruns of the frozen evidence and the
  reviewer's programs, a third census, rulings on the six findings with four
  required and four optional corrections word for word. Grade pass;
  accepted verdict refutation-failed; tier 1 asserted as of 2026-11-29 on
  the conditions it lists.
tags: []
sources: []
created: 2026-11-29T08:20:00Z
updated: 2026-11-29T08:20:00Z
---

# Grade: refutation review of claim L13483 (equal-run cycle occupancy floor)

***

## Grader, independence, and what was read and run

- **Role.** I am a fresh-context grader. I am not the author and not the reviewer, and I was given only the grading assignment for this review. Model: Claude Opus 5.5. I had no part in the claim, its proof, its evidence or the report.
- **Read.** I read exactly nine files in the review folder: `grading_assignment.md`, `assignment.md`, `contract.md`, `independence.md`, `subject/statement.md`, `subject/_proof.md`, `subject/evidence/_index.md`, `subject/evidence/main.py` and `report.md`. I opened nothing else on the machine. I did not use the web or search. I did not open the frozen checkout's files.
- **Ran.** Everything ran at `nice -n 19`, one program at a time, with the frozen checkout's interpreter:
  - the frozen evidence in the frozen checkout, full and with `--quick`;
  - the reviewer's three programs, copied byte for byte from the report's fenced blocks into one folder inside the grader's scratch folder;
  - the extracted `subject/evidence/main.py`, run beside a stand-in for the repository's `tools` module, full and with `--quick`, to compare with the checkout's run;
  - six programs of my own (Section 8).
- **Exposure.** The runtime environment showed me, without my asking, an org-wide agent instruction file about workflow and writing style. It says nothing about this claim or its mathematics, and I used nothing from it for the mathematics. The hand-off message gave commands and the checkout's location. It gave no mathematics.
- **A shared temporary area.** The report's "Command used" lines show that the reviewer's scratch folder was in the same temporary area as the grader's scratch folder. So the review and this grading were started from the same commissioning context.
  - `independence.md` allows an author or commissioner to request a review and assemble its inputs.
  - It requires that the review and the grading each run in a fresh context, given only their own assignment, and that the grader is distinct from the author and the reviewer.
  - Both requirements hold on the record.
  - I did not open the reviewer's scratch folder. Everything of the reviewer's that this grade uses is in the filed report.

## 1. The assignment, checked against `independence.md`

| Item | What the assignment contains | Ruling |
|---|---|---|
| 1. Refutation charge | §1 states the charge in the required terms. The closing paragraph names attack surfaces. | Met. |
| 2. Statement, convention, consumed rows | The `statement:` field is copied whole at the head of `subject/statement.md`. The convention is `[map: T]`, with `log2` defined. Consumed rows: none. | Met. I derived the list from the frozen bytes myself. The statement, the Statement section (including its "Size of the bound" consequence), the proof and the evidence cite no other claim and no published result. They link only to the claim's own pages. The elementary facts used are proved or checkable inline: 3^k ≠ 2^n, 3 is a unit modulo 2^M, a concavity, and 3^5 < 2^8. "None" is correct. |
| 3. Exact subject and cut | Four repository-relative paths, frozen 2026-11-29 at 07:20:36Z, read through the extraction in `subject/`. | Met, apart from the missing revision identifier below. The cut is correct. It holds the `statement:` field, the card's Statement section (conventions, the claim, and the "Size of the bound" consequence), the whole proof, and the evidence index and program. It holds nothing more. The proof and evidence front matter carry no tier or standing. No sentence recounts an earlier review. The preparer's two framing sentences carry no mathematics. No premise rows are needed. |
| 4. Contract and checklist | `contract.md` holds the report contract, the routes, the grading rules, the seven canonical modes, the twelve named patterns and the repository's addition. | Met. Its links to other pages (the tier law, the evidence contract, the approach-vetting page) were not supplied. Item 4 does not require them, and this review did not need them. Section 7 states the one consequence for the tier. |
| 5. Verification home and preservation | §5 names `evidence/verify/refutation_review/` and asks for code, commands and outputs in the report. | Met. |
| 6. Dependency standing | §6 says no claim is consumed and makes part (e) the check of that. | Met. |
| 7. Batch or second cycle | Single claim, first cycle. | Not applicable. |

**Defect: no revision identifier.** The assignment gives the freeze time but names no repository revision. The hand-off said only that the checkout "stands at the frozen revision". Item 3 asks a private commission to name the pinned revision. Whether or not this commission is private, the gap does not matter, for two reasons:

- The verdict rests on the statement and the proof. The reviewer and I both read them from the extraction.
- The extraction's evidence behaves exactly like the checkout's. I ran the extracted `main.py` beside a stand-in `tools` module, and it printed output identical to the checkout's run, full and `--quick` (Section 3.3). This is not a byte comparison, but it is the strongest check possible without opening the checkout.

The filed record should add the revision.

**Exclusions.** Nothing excluded reached the reviewer through the assignment or the hand-off. The assignment's list of attack surfaces names parts of the proof to attack and claims nothing about them. It sharpens the charge and is not verification content. The checkout's directory name names only the topic.

**The reviewer's disclosed exposure.** The reviewer disclosed the same automatically shown instruction file.

- My ruling: it is not excluded material under `independence.md`, because it holds no author plan, narrative, advocacy, sibling verdict or approach information.
- It is also immaterial by the content test. Nothing in the report could only have come from it. No attack, and not the strength of the charge, follows from it.
- So no Standing disclosure is needed. If the integrator records it anyway, this is the ruling.

## 2. The report, checked against the report contract

| Contract part | Where in the report | Ruling |
|---|---|---|
| Subject block | "Subject" | Present: role, model, frozen paths and time, convention, independent reasoning, code location and rerun commands. |
| Independence section | "Independence" | Present: separation from authorship, the six files read, what was run, and the exposure. It answers the unchanged-subject question honestly: no byte comparison was possible. |
| (a) Restatement | "(a) Restatement" | Present and faithful. It keeps the quantifier over j, the least period, positivity, the arbitrary gap order, the unbounded m, both inequalities, the Statement section's consequence, and the conditional scope. |
| (b) Checklist verdicts | "(b) Checklist verdicts" | Complete. It gives a verdict for all seven canonical modes, the repository's addition, and all twelve named patterns. It marks the inapplicable ones and addresses both neighbouring disciplines. |
| (c) Weakest steps | W1–W3 | Present and re-derived in the reviewer's own words. I checked each step (Section 3.1). |
| (d) Strongest attack | "(d) Strongest attack" | Present: boundary cases, the cap, transport to the 3x+q maps, and two search populations, each with the reason it failed. |
| (e) Dependencies | "(e) Dependencies" | Present and correct. |
| Findings and verdict | F1–F6; "Verdict" | Numbered, with witnesses. The verdict is written in full: **refutation-failed**. |
| Code retained | Three programs in fenced blocks, with commands and outputs | Present. I reran all three, and each output equals the report's byte for byte. The report names a route structurally different from the author's and discusses its bug classes. That is not required for a single claim, but it is there. |

The report meets every part of the contract. It is not void.

Notes that do not affect the grade:

- **N1.** The "Command used" lines quote paths that begin outside the repository. They contain a user name and a temporary directory tied to the commissioning context. They do not identify the reviewer and have no bearing on independence. The "Command once filed" lines are the rerun instructions that count.
- **N2.** The report checks the "less than one bit" sentence in proof §5 only for k ≤ 3000. That sentence holds for every k (Section 3.2).
- **N3.** I measured about 6 s, 3 s and 25 s for the three programs. The report states 4, 3 and 23 s.

## 3. The grader's own re-derivations and checks

### 3.1 The proof, re-derived

**Recurrence.** Take x = 2^t a − 1 odd, with a odd. Then T(x) = 3·2^(t−1) a − 1. So the odd run that starts at x has length exactly t = v2(x+1), and it ends at the even value 3^t a − 1.

A circuit start has an even predecessor, because l ≥ 1, and exactly k odd steps. So x_i = 2^k a_i − 1 with a_i odd. Halving 3^k a_i − 1 exactly l + ζ_i times gives x_(i+1). Substituting gives (R):

    2^(lam+ζ_i) a_(i+1) = 3^k a_i + 2^(l+ζ_i) − 1.

**Least element.** Let x be the least element.

- x is odd. Otherwise x/2 < x, using x > 0.
- Its predecessor y is even. Otherwise x = (3y+1)/2 > y, using y > 0.
- So x is a circuit start. Since x_i increases with a_i, x_min = 2^k a_min − 1.

One least period visits each element once, so the a_i are distinct.

**Lemma 1.** Multiply (R) at index i+j by 2^M. This carries 2^M a_(i+j) = 3^(kj) a_i + C to j+1, with C' = 3^k C + 2^M (2^(l+ζ) − 1). C' depends only on k and the letters. Since 3 is a unit modulo 2^M, a_i is fixed modulo 2^M, and so modulo 2^(j lam).

**Lemma 2.** Take two indices whose a-values lie below 2^(j lam) and which are followed by the same j letters. Their a-values are congruent modulo 2^(j lam), so they are equal, so the indices are equal. So these indices map one-to-one onto the length-j factors of the gap word, and there are at most 2^j such factors.

**Lemma 3.**

- Backward: 2^(lam+ζ) a_i = 3^k a_(i−1) + (2^(l+ζ) − 1) > 3^k a_(i−1). Also 2^(lam+ζ) a_i ≤ 2^(lam+1) a_i, because a_i > 0. So a_(i−1) < 2^(1−eps) a_i.
- Forward: a_(i+1) = 2^(eps−ζ) a_i + (2^(l+ζ) − 1)/2^(lam+ζ) < 2^eps a_i + 2^(−k). The induction step uses 2^(eps(t+1)) ≥ 1.

Both bounds are correct and strict.

**The count.** Put s = j lam − log2(a_min + 1).

- If s ≤ 0, inequality (I) holds at once.
- If s > 0, every index in the window i_0 − B, …, i_0 + F carries a < 2^(j lam). The backward half follows from Lemma 3 and t(1 − eps) ≤ s. The forward half holds because t·2^(−k) ≤ 1 while t ≤ 2^k, and eps·t ≤ s.
- If N ≥ m, the window covers every index. Lemma 2 then gives m ≤ 2^j, which contradicts 2^j < m. So N < m, the N indices are distinct, and N ≤ 2^j.
- If ⌊s/eps⌋ ≥ 2^k, the cap gives N ≥ 2^k + 1 > 2^j, because j ≤ k. That contradicts N ≤ 2^j, so F = ⌊s/eps⌋.
- Applying ⌊u⌋ > u − 1 to both floors gives s/(1−eps) + s/eps < 2^j + 1. That is s < eps(1−eps)(2^j + 1), which is inequality (I), strictly.
- Inequality (II) follows from x_min + 1 = 2^k a_min, a_min ≥ (a_min + 1)/2 and eps(1−eps) ≤ 1/4.

The weakest point is the one the reviewer chose. The forward walk adds a term 2^(−k) at each step, and the "+1" in a_min + 1 absorbs it only while t ≤ 2^k. The cap argument closes this gap, using j ≤ k and q = 1.

**Size of the bound.** Assume m > 8 lam and k ≥ 6.

- Exactly one j satisfies 4 lam ≤ 2^j < 8 lam. For it, 2^j < m.
- j ≤ k holds: for k ≥ 7, 2^j < 12.8k < 2^k; for k = 6, lam = 9 and j = 6.
- Put u = 2^j/lam, so 4 ≤ u < 8. The gap between the two right-hand sides is exactly D(k) = lam (log2 u − u/4 − 1).
- log2 u − u/4 is concave and equals 1 at u = 4 and at u = 8. So D(k) ≥ 0, with equality exactly when u = 4, that is, when lam is a power of 2.

This proves the step for every k. The reviewer's computation for k ≤ 3000 agrees with it, with equality at k = 41, 81 and 162.

**Conclusion.** Every step of the statement and the proof holds. I found no counterexample, no invalid inference and no unstated hypothesis.

### 3.2 Two facts the findings rest on

**The next j letters fix l more bits than Lemma 1 states (the basis of F3).** For the map x ↦ (3x+q)/2, (R) reads 2^(lam+ζ) a_(i+j+1) = 3^k a_(i+j) + q(2^(l+ζ) − 1).

- Read it modulo 2^l. Both 2^(lam+ζ) and 2^(l+ζ) vanish, so 3^k a_(i+j) ≡ q (mod 2^l), whatever the (j+1)-th letter is.
- Substitute this into 2^M a_(i+j) = 3^(kj) a_i + C. The next j letters then fix a_i modulo 2^(M+l).
- l = 1 exactly for k = 2 and 3, and l ≥ 2 for k ≥ 4.

So the evidence's control, which looks for separation modulo 2^(M+2), can succeed only at k = 2 and 3. F3 is correct.

**The "less than one bit" sentence in proof §5 holds for every k.**

- Forward: a_(i+1) < 2^eps a_i + 2^(−k) < 2a_i + 1, so a_(i+1) ≤ 2a_i. Since a_(i+1) is odd and 2a_i is even, a_(i+1) < 2a_i.
- Backward: a_(i−1) < 2^(1−eps) a_i < 2a_i.

No bound on k is needed.

### 3.3 Reruns

- **Frozen evidence, full run.** Exit 0, nine `[ok]` lines, `ALL CHECKS PASS (9 checks)`, 71293 words, control 16640, q = 1 count 0, about 5.5 s. The output is byte-identical to the output printed in the report.
- **Frozen evidence, `--quick`.** Exit 0, 3619 words, control 2043, about 0.3 s.
- **Extracted `main.py` with a stand-in `tools` module.** Its output is identical to the checkout's run, full and `--quick`.
- **The reviewer's three programs.** Each exits 0, and each output equals the report's printed output byte for byte.

### 3.4 The grader's own census (a third route)

`grader_census.py` takes a different route from both the author and the reviewer:

- it enumerates gap words as least rotations of bitmasks;
- it composes the circuit recurrence over the rationals in a-space to get the rational cycle;
- it scales by the cycle's denominator q;
- it follows the integer map step by step through one period.

It shares no code or formula with the author's closed form or with the reviewer's step-level composition of T in x-space.

Results in the author's range (k = 2..9, m = 3..13):

- **Census size.** 6031 cycles, 71293 words, none with q = 1. This matches the author's census.
- **F1.** There are 211808 count pairs (2^j < m), counted per word as the author's run counts them. None has a_min + 1 ≤ 2^(j lam). The nearest case is still 3 bits away: floor(log2(a_min+1)) − j lam ≥ 3, with the least value at k = 2, m = 3, j = 1, q = 59, a_min = 69. That is the report's hand-derived instance. For k = 10..16 the least margin is 26 bits.
- **F2.** 372 pairs have two or more a_i below 2^(j lam). In every one of them, all m circuit starts have different next j letters. In 340 of them, all m values lie below 2^(j lam).
- **F3.**
  - Lemma 1 modulo 2^(M+1) and the wider address modulo 2^(M+l) hold with no failing group.
  - Separation modulo 2^(M+2) happens at k = 2 (16004 words) and k = 3 (636 words) only. It never happens for k = 4..9 or k = 10..16.
  - Separation modulo 2^(M+l+1) happens in every word of every k in the census.
- **Per-k word counts (`per_k_words.py`).**
  - The 16004 and 636 words are all the census words for k = 2 and 3.
  - The census has no word at all for k = 5. There eps ≈ 0.925, so a positive cycle needs more than 0.925·m long gaps. For m ≤ 13 that forces the all-long word, which is not primitive.
  - This is not a defect of the evidence page, which describes a scan of run lengths 2 to 9. It is a fact about what that scan covers.

## 4. Ruling on each finding

**F1: accepted.**

- `count_holds` returns at once when a_min + 1 > 2^(j lam). My own route confirms this happens at all 211808 count pairs, with at least 3 bits to spare. So on this census the leg names no position, and it would pass with any bound in place of 2^j.
- Two sentences are true only vacuously, yet present the leg as a check with content: the evidence page's "The count is checked directly: …" and the proof's "The evidence checks this form on integer cycles of those maps …".
- The decoration pattern's preferred remedy is a leg that can fail. That remedy is not available here, because no census and no map-side search reached a cycle with s > 0. Disclosure is the remedy.
- Required corrections: R1 and R3.

**F2: accepted.**

- The Lemma 2 leg (`below <= len(groups)`) can fail only when two circuit starts below 2^(j lam) share their next j letters. I confirmed that this never happens in the census.
- The address leg (Lemma 1), which is exercised, carries what the Lemma 2 leg would test.
- Required correction: R1, in the same paragraph as F1.

**F3: accepted, with a second site that the report does not name.**

- Section 3.2 proves that the next j letters fix a_i modulo 2^(M+l). The control passes only through k = 2 and 3, and the 16640 separating words are exactly the words for those run lengths.
- Evidence page item 3 states as general a fact that holds only when l = 1.
- The `main.py` docstring makes the same false statement ("Control: the address stops there."), and so does the code comment above the control line.
- Lemma 1 and the proof's Remark are correct, just not sharp. They need no change.
- Required corrections: R2 and R4. Optional: O4 (the comment).
- A control with content at every run length exists: check agreement modulo 2^(M+l) and separation modulo 2^(M+l+1). In my census that control separates every word. Adopting it would be a further change to reviewed bytes and is outside this grade.

**F4: accepted.**

- For a given primitive word, the integer cycles are exactly the rational cycle multiplied by an odd multiple of its denominator. Only the reduced cycle, whose elements are prime to q, is unique.
- So the sentence is literally false. It is true of the reduced cycle that the code builds.
- I confirmed the witness by hand: 217 → 355 → 562 → 281 → 451 → 706 → 353 → 559 → 868 → 434 → 217 under q = 59, with a = (69, 85, 103), and three times that cycle under q = 177.
- Optional correction: O1 (two sites).

**F5: accepted.**

- The cap step and the last two inequalities of proof §3 do not carry over when ⌊2^k/q⌋ < 2^j. Proof §5 itself correctly stops at the min-form count.
- The evidence page's "Every step of the proof holds" overstates this.
- Optional correction: O2.

**F6: accepted in substance.**

- The constant 1.7 matches lam(log2 lam + 1) alone. The proved bound is 1.585 k (log2 k + c(k)), where c(k) tends to about 2.295.
- For small k, c(k) moves around: 1.86 at k = 6, 2.13 at k = 7, 1.87 at k = 10. Every value for 6 ≤ k ≤ 3000 is above 1.7.
- So the sentence is informal and errs on the safe side, and 2.3 is the correct constant for large k.
- The report also remarks that k ≥ 6 could be k ≥ 5. That is correct (k = 5 gives lam = 7, j = 5) and calls for no change.
- Optional correction: O3.

## 5. Corrections, word for word

Every correction below lies **outside the `statement:` field**. Each old text occurs exactly once in its frozen file. I applied all of them to copies of the extraction, and the corrected `main.py` prints exactly what the frozen one prints (`apply_corrections.py`, Section 8).

**Required corrections: R1–R4.**

**R1** (F1, F2). File `wiki/theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/_index.md`, item 2. Outside the `statement:` field. Old:

```text
   section gives for odd q. The count is checked directly: the
   positions it names all lie below `2^(j lam)`, and there are at most
   `2^j` of them whenever `2^j < m`.
```

New:

```text
   section gives for odd q. The count is checked directly: the
   positions it names all lie below `2^(j lam)`, and there are at most
   `2^j` of them whenever `2^j < m`. On this census neither the count
   check nor the Lemma 2 check meets a case in which it could fail. At
   every level j with `2^j < m`, every cycle has
   `a_min + 1 > 2^(j lam)`, so the count names no position. Wherever two
   or more `a_i` lie below `2^(j lam)`, no two circuit starts are
   followed by the same j letters, so the Lemma 2 bound holds whatever
   the values are.
```

**R2** (F3). Same file, item 3. Outside the `statement:` field. Old:

```text
3. A control: two bits beyond the exponent of Lemma 1 are not fixed by
   the next j letters. Some pairs of circuit starts with the same next j
   letters differ there, so the address check is not vacuous.
```

New:

```text
3. A control, with content for run lengths 2 and 3 only, where `l = 1`:
   two bits beyond the exponent of Lemma 1 are not fixed by the next j
   letters. Some pairs of circuit starts with the same next j letters
   differ there, so for those run lengths the address check is sharp.
   For `k >= 4` the control separates nothing: the recurrence at index
   `i + j` gives `3^k a_(i+j) = q` modulo `2^l`, so the next j letters
   fix `l >= 2` bits of `a_i` beyond the exponent of Lemma 1.
```

**R3** (F1). File `wiki/theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/_proof.md`, the last sentence of §5. Outside the `statement:` field. Old:

```text
whenever `2^j < m`. The evidence checks this form on integer cycles of
those maps, where cycles of this shape exist.
```

New:

```text
whenever `2^j < m`. The evidence checks this form on integer cycles of
those maps, where cycles of this shape exist, but only vacuously: in
its census every cycle has `a_min + 1 > 2^(j lam)` at every level j
with `2^j < m`, so `s < 0` and the count names no position.
```

**R4** (F3, second site). File `wiki/theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/main.py`, docstring item 3. Outside the `statement:` field. This changes the docstring only. The changed program must print exactly what it prints now, and it does. Old:

```text
3. Control: the address stops there. Some pair of circuit starts
   followed by the same j letters differs modulo 2^(M + 2), so the
   address check would fail against a larger modulus.
```

New:

```text
3. Control, with content for k = 2, 3 only, where l = 1: some pair of
   circuit starts followed by the same j letters differs modulo
   2^(M + 2), so there the address check is sharp. For k >= 4 the next
   j letters fix a_i modulo 2^(M + l), l >= 2, and the control
   separates nothing.
```

**Optional corrections: O1–O4.**

**O1** (F4), two sites. Both are outside the `statement:` field.

O1a. File `.../evidence/_index.md`. Old:

```text
cycle is positive has exactly one such cycle, for one q. The run checks
```

New:

```text
cycle is positive has exactly one such cycle with elements prime to q,
for one q. The run checks
```

O1b. File `.../evidence/main.py`, module docstring. This changes the docstring only, and the output is unchanged. Old:

```text
Every primitive gap word with a positive cycle has exactly one such cycle,
for one odd q. All arithmetic is exact integer arithmetic.
```

New:

```text
Every primitive gap word with a positive cycle has exactly one such cycle
with elements prime to q, for one odd q. All arithmetic is exact integer
arithmetic.
```

**O2** (F5). File `.../evidence/_index.md`, paragraph "Why the maps `3x+q`". Outside the `statement:` field. Old:

```text
tested on an instance. Every step of
[the proof](../_proof.md) holds, with q in the places its last section
names, for the maps `x -> (3x+q)/2` on odd x with q odd and positive,
and those maps have integer cycles with the same circuit structure: k
```

New:

```text
tested on an instance. Every step of
[the proof](../_proof.md) up to the bound `N <= 2^j` of its section 3
holds, with q in the places its last section names, for the maps
`x -> (3x+q)/2` on odd x with q odd and positive; the later steps,
which show that the cap `2^k` is not active and derive the two
inequalities, use `q = 1`. Those maps have integer cycles with the
same circuit structure: k
```

**O3** (F6). File `wiki/theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/_index.md`, the card's Statement section, the "Size of the bound" paragraph. This lies outside the `statement:` field, which does not contain this text. I verified the old text against the extraction's copy of the Statement section. Old:

```text
`1.585 k (log2 k + 1.7)` bits. The [proof](_proof.md) derives this.
```

New:

```text
`1.585 k (log2 k + 2.3)` bits for large k. The [proof](_proof.md)
derives this.
```

**O4** (F3, third site). File `.../evidence/main.py`, the comment above the control line. This changes a comment only, and the output is unchanged. Outside the `statement:` field. Old:

```text
            # two bits beyond 2^M are not: they separate some pair
```

New:

```text
            # for l = 1 (k = 2, 3) two bits beyond 2^M are not fixed
```

## 6. Grade and accepted verdict

- **Grade: pass.**
- **Accepted verdict: refutation-failed.** The statement and its proof survive every commissioned attack under the full contract, and my own re-derivation agrees.
- The grade and the verdict depend on none of the corrections. The tier assertion depends on R1–R4. O1–O4 are optional.

## 7. Tier

I assert **tier 1** for claim L13483 as of **2026-11-29**, on these conditions:

1. The `statement:` field is unchanged from the frozen subject (frozen 2026-11-29 at 07:20:36Z). Any change to it makes a new subject, and this grade warrants no tier for that subject.
2. R1–R4 are applied word for word as given in Section 5. The card discloses each one as a place where the current text differs from the reviewed text. Any of O1–O4 that is applied is applied word for word and disclosed the same way. No other reviewed byte changes.
3. The claim consumes no ledger row. I confirmed this from the frozen bytes. This assertion covers no premise added later.
4. The filed record cites the frozen subject and keeps, at the claim's verification home, the report with its three programs and this grade with its programs.
5. Any gate of the tier law that was not supplied to this grading, such as a clean-checkout run of the evidence, is met. On the date of this grade the frozen evidence passed in the frozen checkout, full and `--quick`, with exit 0.
6. The card's acceptance prose writes the verdict as **refutation-failed** and describes this grade accurately. The card's Standing text was not supplied to me, so this check falls to the integrator.

The tier covers the claim as stated: a conditional lower bound for positive T-cycles of this shape. It says nothing about whether such cycles exist.

## 8. Programs the grade relies on

All commands run from any directory. Placeholders stand for the frozen checkout, the grader's scratch folder and the review folder.

**Frozen evidence.** Commands:

```
nice -n 19 uv run --no-sync --directory <the frozen checkout> python wiki/theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/main.py
nice -n 19 uv run --no-sync --directory <the frozen checkout> python wiki/theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/main.py --quick
```

Full output relied on (exit 0):

```
  [ok] recurrence follows T on 4000 random windows
  [ok] census is not empty (71293 words, k = 2..9, m = 3..13)
  [ok] circuit recurrence with q, on all 71293 words
  [ok] circuit starts are distinct, on all 71293 words
  [ok] Lemma 1: next j letters fix a_i modulo 2^(M + 1), on all 71293 words
  [ok] Lemma 2: occupancy below 2^(j lam), on all 71293 words
  [ok] Lemma 3: backward and forward walk, on all 71293 words
  [ok] the count: named positions lie below 2^(j lam), at most 2^j, on all 71293 words
  [ok] control: modulo 2^(M + 2) the address fails (16640 words separate)
  words whose cycle is a cycle of T itself (q = 1): 0
ALL CHECKS PASS (9 checks)
```

The `--quick` run (exit 0) prints the same lines with 3619 words, k = 2..5, m = 3..10, and control 2043.

**extract.py** copies the reviewer's three programs out of the report. Command:

```
nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/extract.py <the review folder>/report.md <the grader's scratch folder>/reviewer
```

```python
"""Copy the reviewer's three python blocks out of report.md, in order."""

import sys
from pathlib import Path

report = Path(sys.argv[1]).read_text().splitlines()
out_dir = Path(sys.argv[2])
names = ["indep_census.py", "map_search.py", "aux_checks.py"]
blocks = []
inside = False
for line in report:
    if not inside and line == "```python":
        inside = True
        current = []
    elif inside and line == "```":
        inside = False
        blocks.append("\n".join(current) + "\n")
    elif inside:
        current.append(line)
assert len(blocks) == 3, len(blocks)
for name, text in zip(names, blocks):
    (out_dir / name).write_text(text)
    print(name, len(text.splitlines()), "lines")
```

Output: `indep_census.py 399 lines`, `map_search.py 114 lines`, `aux_checks.py 137 lines`. Each copied program was then run as `nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/reviewer/<file>`, with its output saved to a file. All three exited 0.

**compare_outputs.py** compares my reruns with the report's printed outputs. Command:

```
nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/compare_outputs.py <the review folder>/report.md <frozen full output> <indep_census output> <map_search output> <aux_checks output>
```

```python
#!/usr/bin/env python3
"""Compare the grader's reruns with the outputs printed in report.md.

The report prints each program's output in the plain fenced block that
follows the line "Output relied on (exit 0):", in the order indep_census.py,
map_search.py, aux_checks.py; the frozen full run is the plain block after
"Full run output". Usage:
    compare_outputs.py <report.md> <frozen full output> <indep> <map> <aux>
"""

import sys
from pathlib import Path


def block_after(lines, marker, start=0):
    """Return (text, end) of the first fenced block after a marker line."""
    i = next(n for n in range(start, len(lines)) if lines[n].startswith(marker))
    i = next(n for n in range(i, len(lines)) if lines[n].startswith("```"))
    j = next(n for n in range(i + 1, len(lines)) if lines[n] == "```")
    return "\n".join(lines[i + 1:j]) + "\n", j


def main():
    """Print, for each output, whether the rerun equals the report."""
    lines = Path(sys.argv[1]).read_text().splitlines()
    frozen, _ = block_after(lines, "Full run output")
    outputs = [frozen]
    pos = 0
    for _ in range(3):
        text, pos = block_after(lines, "Output relied on", pos)
        outputs.append(text)
    names = ["frozen main.py (full)", "indep_census.py", "map_search.py",
             "aux_checks.py"]
    ok = True
    for name, printed, path in zip(names, outputs, sys.argv[2:]):
        same = printed == Path(path).read_text()
        ok &= same
        print(f"{name}: rerun output equals the report's: {same}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output relied on (exit 0):

```
frozen main.py (full): rerun output equals the report's: True
indep_census.py: rerun output equals the report's: True
map_search.py: rerun output equals the report's: True
aux_checks.py: rerun output equals the report's: True
```

**tools.py** is a stand-in for the repository's `tools` module. It sits in `extraction_run/` beside a copy of `subject/evidence/main.py`. Commands:

```
nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/extraction_run/main.py
nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/extraction_run/main.py --quick
```

```python
"""Minimal stand-in for the repository's tools module (grader's shim).

Used only to run the extracted subject/evidence/main.py outside the frozen
checkout, so that its output can be compared with the checkout's run.
"""

import argparse


def evidence_parser(description):
    """Return a parser with the --quick flag."""
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--quick", action="store_true")
    return parser


class Checker:
    """Record named checks and print them as the frozen run does."""

    def __init__(self):
        self.failed = 0
        self.count = 0

    def check(self, label, ok, detail=""):
        self.count += 1
        if ok:
            print(f"  [ok] {label}")
        else:
            self.failed += 1
            print(f"  [FAIL] {label}: {detail}")

    def finish(self):
        if self.failed:
            print(f"{self.failed} OF {self.count} CHECKS FAIL")
            return 1
        print(f"ALL CHECKS PASS ({self.count} checks)")
        return 0
```

Result relied on: both runs exit 0, and `diff` against the frozen checkout's output for the same mode prints nothing, full and `--quick`.

**grader_census.py** is the third census route. Command:

```
nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/grader_census.py
```

```python
#!/usr/bin/env python3
"""Grader's census for the L13483 review: findings F1, F2 and F3.

Route. Gap words are enumerated as necklace representatives: every bitmask
of length m is kept when it is the least of its rotations and no proper
rotation equals it. For each run length k and each kept word, the circuit
recurrence is composed in a-space over the rationals,

    a -> (3^k a + 2^(l + zeta) - 1) / 2^(lam + zeta),

and the fixed point of the composition over the whole word is the rational
cycle alpha_0; alpha_1, ..., alpha_(m-1) follow by stepping. q is their common
denominator and a_i = q alpha_i. The integer cycle of x -> (3x + q)/2 (x odd),
x/2 (x even) through x_0 = 2^k a_0 - q is then followed step by step and its
parities are compared with the word, and closure is checked. This route uses
neither the author's integer closed form with a gcd nor the reviewer's
step-level composition of T in x-space or its Lyndon generator.

Each word stands for its m rotations; every statistic below is counted per
word (per rotation), as the author's run counts, at the levels the author's
run checks: 1 <= j <= min(m, 6), and for the count also 2^j < m.

Printed:
  F1  count pairs (2^j < m) and how many have a_min + 1 <= 2^(j lam), the only
      case in which the author's count leg names any position; and the least
      margin floor(log2(a_min + 1)) - j lam over all count pairs.
  F2  occupancy pairs with two or more a_i below 2^(j lam), and how many of
      them have two such indices followed by the same j letters, the only
      case in which the author's Lemma 2 leg could fail; and how many have
      any two circuit starts followed by the same j letters.
  F3  for each k: whether some group of circuit starts with the same next j
      letters separates modulo 2^(M + 2) (the author's control), whether all
      groups agree modulo 2^(M + l) (the wider address), and whether some
      group separates modulo 2^(M + l + 1).

Run, with the frozen checkout's interpreter:
    nice -n 19 uv run --no-sync --directory <frozen checkout> python \
        <grader's scratch folder>/grader_census.py
"""

import sys
from fractions import Fraction


def lam_of(k):
    """Return floor(k log2 3) as the bit length of 3^k minus one."""
    return (3**k).bit_length() - 1


def necklace_words(m):
    """Yield the primitive binary words of length m that are least rotations."""
    for code in range(1 << m):
        word = tuple((code >> (m - 1 - i)) & 1 for i in range(m))
        rotations = [word[d:] + word[:d] for d in range(1, m)]
        if all(word < r for r in rotations):
            yield word


def cycle_of(k, word):
    """Return (q, a) for the reduced integer cycle of the gap word, or None."""
    lam = lam_of(k)
    ell = lam - k
    m = len(word)
    total = sum(lam + z for z in word)
    if (1 << total) <= 3 ** (k * m):
        return None
    # compose a -> (3^k a + 2^(l+z) - 1) / 2^(lam+z) as a -> P a + Q
    p_coef, q_coef = Fraction(1), Fraction(0)
    for z in word:
        scale = Fraction(1, 1 << (lam + z))
        p_coef, q_coef = (3**k * p_coef * scale,
                          (3**k * q_coef + (1 << (ell + z)) - 1) * scale)
    alpha = [q_coef / (1 - p_coef)]
    for z in word[:-1]:
        alpha.append((3**k * alpha[-1] + (1 << (ell + z)) - 1)
                     / (1 << (lam + z)))
    q = alpha[0].denominator
    assert all(x.denominator == q for x in alpha)
    a = [int(x * q) for x in alpha]
    assert all(v > 0 and v % 2 == 1 for v in a)
    # follow the integer map step by step through one period
    x = (a[0] << k) - q
    for i, z in enumerate(word):
        assert x == (a[i] << k) - q
        for _ in range(k):
            assert x % 2 == 1
            x = (3 * x + q) // 2
        for _ in range(ell + z):
            assert x % 2 == 0
            x //= 2
    assert x == (a[0] << k) - q
    assert len(set(a)) == m
    return q, a


def run(ks, ms):
    """Run the census and return its statistics."""
    st = {"cycles": 0, "words": 0, "q1": 0, "cnt_pairs": 0, "cnt_entered": 0,
          "margin": None, "occ_two": 0, "occ_shared": 0, "occ_two_all_m": 0,
          "occ_any_repeat": 0,
          "fail_m1": 0, "fail_ml": 0, "sep_m2": {}, "sep_ml1": {}}
    for k in ks:
        lam = lam_of(k)
        ell = lam - k
        st["sep_m2"].setdefault(k, 0)
        st["sep_ml1"].setdefault(k, 0)
        for m in ms:
            for word in necklace_words(m):
                got = cycle_of(k, word)
                if got is None:
                    continue
                q, a = got
                st["cycles"] += 1
                st["words"] += m
                st["q1"] += q == 1
                a_min = min(a)
                sep2 = sepl1 = False
                for j in range(1, min(m, 6) + 1):
                    top = 1 << (j * lam)
                    groups = {}
                    for i in range(m):
                        factor = tuple(word[(i + t) % m] for t in range(j))
                        groups.setdefault(factor, []).append(a[i])
                    for factor, members in groups.items():
                        expo = j * lam + sum(factor)
                        if len({v % (1 << (expo + 1)) for v in members}) > 1:
                            st["fail_m1"] += m
                        if len({v % (1 << (expo + ell)) for v in members}) > 1:
                            st["fail_ml"] += m
                        sep2 |= len({v % (1 << (expo + 2))
                                     for v in members}) > 1
                        sepl1 |= len({v % (1 << (expo + ell + 1))
                                      for v in members}) > 1
                    below = [i for i in range(m) if a[i] < top]
                    if len(below) >= 2:
                        st["occ_two"] += m
                        st["occ_two_all_m"] += m * (len(below) == m)
                        st["occ_any_repeat"] += m * (len(groups) < m)
                        seen = set()
                        shared = False
                        for i in below:
                            factor = tuple(word[(i + t) % m] for t in range(j))
                            shared |= factor in seen
                            seen.add(factor)
                        st["occ_shared"] += m * shared
                    if (1 << j) < m:
                        st["cnt_pairs"] += m
                        st["cnt_entered"] += m * (a_min + 1 <= top)
                        margin = (a_min + 1).bit_length() - 1 - j * lam
                        if st["margin"] is None or margin < st["margin"][0]:
                            st["margin"] = (margin, k, m, j, q, a_min)
                st["sep_m2"][k] += m * sep2
                st["sep_ml1"][k] += m * sepl1
    return st


def show(label, st):
    """Print one census."""
    print(f"[{label}]")
    print(f"  cycles {st['cycles']}, words {st['words']}, q = 1: {st['q1']}")
    print(f"  F1: count pairs {st['cnt_pairs']}, with a_min + 1 <= 2^(j lam) "
          f"{st['cnt_entered']}; least floor(log2(a_min+1)) - j lam "
          f"(margin, k, m, j, q, a_min): {st['margin']}")
    print(f"  F2: pairs with two or more a_i below 2^(j lam) {st['occ_two']}, "
          f"of these with all m below {st['occ_two_all_m']}, with two below "
          f"sharing their next j letters {st['occ_shared']}, with any two "
          f"circuit starts sharing their next j letters "
          f"{st['occ_any_repeat']}")
    print(f"  F3: Lemma 1 mod 2^(M+1) failures {st['fail_m1']}, wider address "
          f"mod 2^(M+l) failures {st['fail_ml']}")
    print(f"      words separating mod 2^(M+2), by k: {st['sep_m2']}")
    print(f"      words separating mod 2^(M+l+1), by k: {st['sep_ml1']}")


def main():
    """Run the author's range and a longer-run range."""
    st = run(range(2, 10), range(3, 14))
    show("author's range: k = 2..9, m = 3..13", st)
    ok = (st["words"] == 71293 and st["cycles"] == 6031 and st["q1"] == 0
          and st["cnt_pairs"] == 211808 and st["cnt_entered"] == 0
          and st["occ_two"] == 372 and st["occ_shared"] == 0
          and st["occ_any_repeat"] == 0
          and st["fail_m1"] == 0 and st["fail_ml"] == 0
          and sum(st["sep_m2"].values()) == 16640
          and all(st["sep_m2"][k] == 0 for k in range(4, 10)))
    st2 = run(range(10, 17), range(3, 13))
    show("longer runs: k = 10..16, m = 3..12", st2)
    ok &= (st2["cnt_entered"] == 0 and st2["occ_shared"] == 0
           and st2["fail_m1"] == 0 and st2["fail_ml"] == 0
           and sum(st2["sep_m2"].values()) == 0)
    print("ALL AS STATED IN THE REPORT" if ok else "MISMATCH WITH THE REPORT")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output relied on (exit 0, about 1.5 s):

```
[author's range: k = 2..9, m = 3..13]
  cycles 6031, words 71293, q = 1: 0
  F1: count pairs 211808, with a_min + 1 <= 2^(j lam) 0; least floor(log2(a_min+1)) - j lam (margin, k, m, j, q, a_min): (3, 2, 3, 1, 59, 69)
  F2: pairs with two or more a_i below 2^(j lam) 372, of these with all m below 340, with two below sharing their next j letters 0, with any two circuit starts sharing their next j letters 0
  F3: Lemma 1 mod 2^(M+1) failures 0, wider address mod 2^(M+l) failures 0
      words separating mod 2^(M+2), by k: {2: 16004, 3: 636, 4: 0, 5: 0, 6: 0, 7: 0, 8: 0, 9: 0}
      words separating mod 2^(M+l+1), by k: {2: 16004, 3: 636, 4: 13741, 5: 0, 6: 7491, 7: 16182, 8: 1901, 9: 15338}
[longer runs: k = 10..16, m = 3..12]
  cycles 2768, words 29828, q = 1: 0
  F1: count pairs 87662, with a_min + 1 <= 2^(j lam) 0; least floor(log2(a_min+1)) - j lam (margin, k, m, j, q, a_min): (26, 11, 3, 1, 3448138688185469, 9289507999271)
  F2: pairs with two or more a_i below 2^(j lam) 468, of these with all m below 468, with two below sharing their next j letters 0, with any two circuit starts sharing their next j letters 0
  F3: Lemma 1 mod 2^(M+1) failures 0, wider address mod 2^(M+l) failures 0
      words separating mod 2^(M+2), by k: {10: 0, 11: 0, 12: 0, 13: 0, 14: 0, 15: 0, 16: 0}
      words separating mod 2^(M+l+1), by k: {10: 57, 11: 5220, 12: 8028, 13: 1771, 14: 7850, 15: 259, 16: 6643}
ALL AS STATED IN THE REPORT
```

**per_k_words.py** counts census words per run length. Command:

```
nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/per_k_words.py
```

```python
#!/usr/bin/env python3
"""Count census words per run length k in the author's full range.

A primitive gap word of length m has a positive cycle exactly when
2^(sum of (lam + zeta)) > 3^(k m). Words are counted with all rotations,
as the author's run counts them.
"""

import sys


def main():
    """Print words per k for k = 2..9, m = 3..13."""
    total = 0
    for k in range(2, 10):
        lam = (3**k).bit_length() - 1
        count = 0
        for m in range(3, 14):
            for code in range(1, (1 << m) - 1):
                word = [(code >> i) & 1 for i in range(m)]
                if any(m % d == 0 and word == word[d:] + word[:d]
                       for d in range(1, m)):
                    continue
                if (1 << (lam * m + sum(word))) > 3 ** (k * m):
                    count += 1
        total += count
        print(f"k = {k}: lam = {lam}, l = {lam - k}, words {count}")
    print(f"total {total}")
    return 0 if total == 71293 else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output relied on (exit 0):

```
k = 2: lam = 3, l = 1, words 16004
k = 3: lam = 4, l = 1, words 636
k = 4: lam = 6, l = 2, words 13741
k = 5: lam = 7, l = 2, words 0
k = 6: lam = 9, l = 3, words 7491
k = 7: lam = 11, l = 4, words 16182
k = 8: lam = 12, l = 4, words 1901
k = 9: lam = 14, l = 5, words 15338
total 71293
```

**apply_corrections.py** checks that each correction's old text occurs exactly once and applies every correction to copies. Command:

```
nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/apply_corrections.py <the review folder>/subject <the grader's scratch folder>/corrected
```

The corrected `main.py` was then run beside the stand-in `tools.py` as `nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/corrected/evidence/main.py`. It exited 0, and `diff` against the unchanged run prints nothing.

```python
#!/usr/bin/env python3
"""Apply the grade's corrections to copies of the frozen extraction.

Each old text must occur exactly once in its file. The corrected copies are
written to the output folder; the corrected main.py is then run by the caller
to show that its output is unchanged.

Usage: apply_corrections.py <subject folder> <output folder>
"""

import sys
from pathlib import Path

R1 = ("evidence/_index.md",
      """   section gives for odd q. The count is checked directly: the
   positions it names all lie below `2^(j lam)`, and there are at most
   `2^j` of them whenever `2^j < m`.
""",
      """   section gives for odd q. The count is checked directly: the
   positions it names all lie below `2^(j lam)`, and there are at most
   `2^j` of them whenever `2^j < m`. On this census neither the count
   check nor the Lemma 2 check meets a case in which it could fail. At
   every level j with `2^j < m`, every cycle has
   `a_min + 1 > 2^(j lam)`, so the count names no position. Wherever two
   or more `a_i` lie below `2^(j lam)`, no two circuit starts are
   followed by the same j letters, so the Lemma 2 bound holds whatever
   the values are.
""")

R2 = ("evidence/_index.md",
      """3. A control: two bits beyond the exponent of Lemma 1 are not fixed by
   the next j letters. Some pairs of circuit starts with the same next j
   letters differ there, so the address check is not vacuous.
""",
      """3. A control, with content for run lengths 2 and 3 only, where `l = 1`:
   two bits beyond the exponent of Lemma 1 are not fixed by the next j
   letters. Some pairs of circuit starts with the same next j letters
   differ there, so for those run lengths the address check is sharp.
   For `k >= 4` the control separates nothing: the recurrence at index
   `i + j` gives `3^k a_(i+j) = q` modulo `2^l`, so the next j letters
   fix `l >= 2` bits of `a_i` beyond the exponent of Lemma 1.
""")

R3 = ("_proof.md",
      """whenever `2^j < m`. The evidence checks this form on integer cycles of
those maps, where cycles of this shape exist.
""",
      """whenever `2^j < m`. The evidence checks this form on integer cycles of
those maps, where cycles of this shape exist, but only vacuously: in
its census every cycle has `a_min + 1 > 2^(j lam)` at every level j
with `2^j < m`, so `s < 0` and the count names no position.
""")

R4 = ("evidence/main.py",
      """3. Control: the address stops there. Some pair of circuit starts
   followed by the same j letters differs modulo 2^(M + 2), so the
   address check would fail against a larger modulus.
""",
      """3. Control, with content for k = 2, 3 only, where l = 1: some pair of
   circuit starts followed by the same j letters differs modulo
   2^(M + 2), so there the address check is sharp. For k >= 4 the next
   j letters fix a_i modulo 2^(M + l), l >= 2, and the control
   separates nothing.
""")

O1A = ("evidence/_index.md",
       """cycle is positive has exactly one such cycle, for one q. The run checks
""",
       """cycle is positive has exactly one such cycle with elements prime to q,
for one q. The run checks
""")

O1B = ("evidence/main.py",
       """Every primitive gap word with a positive cycle has exactly one such cycle,
for one odd q. All arithmetic is exact integer arithmetic.
""",
       """Every primitive gap word with a positive cycle has exactly one such cycle
with elements prime to q, for one odd q. All arithmetic is exact integer
arithmetic.
""")

O2 = ("evidence/_index.md",
      """tested on an instance. Every step of
[the proof](../_proof.md) holds, with q in the places its last section
names, for the maps `x -> (3x+q)/2` on odd x with q odd and positive,
and those maps have integer cycles with the same circuit structure: k
""",
      """tested on an instance. Every step of
[the proof](../_proof.md) up to the bound `N <= 2^j` of its section 3
holds, with q in the places its last section names, for the maps
`x -> (3x+q)/2` on odd x with q odd and positive; the later steps,
which show that the cap `2^k` is not active and derive the two
inequalities, use `q = 1`. Those maps have integer cycles with the
same circuit structure: k
""")

O3 = ("statement.md",
      """`1.585 k (log2 k + 1.7)` bits. The [proof](_proof.md) derives this.
""",
      """`1.585 k (log2 k + 2.3)` bits for large k. The [proof](_proof.md)
derives this.
""")

O4 = ("evidence/main.py",
      """            # two bits beyond 2^M are not: they separate some pair
""",
      """            # for l = 1 (k = 2, 3) two bits beyond 2^M are not fixed
""")

CORRECTIONS = {"R1": R1, "R2": R2, "R3": R3, "R4": R4, "O1A": O1A,
               "O1B": O1B, "O2": O2, "O3": O3, "O4": O4}


def main():
    """Apply every correction once and report."""
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    texts = {}
    for name, (rel, old, new) in CORRECTIONS.items():
        if rel not in texts:
            texts[rel] = (src / rel).read_text()
        count = texts[rel].count(old)
        print(f"{name}: {rel}: old text occurs {count} time(s)")
        assert count == 1
        texts[rel] = texts[rel].replace(old, new)
    for rel, text in texts.items():
        out = dst / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text)
    print("all corrections apply")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

Output relied on (exit 0):

```
R1: evidence/_index.md: old text occurs 1 time(s)
R2: evidence/_index.md: old text occurs 1 time(s)
R3: _proof.md: old text occurs 1 time(s)
R4: evidence/main.py: old text occurs 1 time(s)
O1A: evidence/_index.md: old text occurs 1 time(s)
O1B: evidence/main.py: old text occurs 1 time(s)
O2: evidence/_index.md: old text occurs 1 time(s)
O3: statement.md: old text occurs 1 time(s)
O4: evidence/main.py: old text occurs 1 time(s)
all corrections apply
```

In this program, `statement.md` is the extraction's copy of the card's Statement section. In the repository, O3 applies to the Statement section of the card's `_index.md`.
