---
name: theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/verify/refutation_review/grade
title: "Grade of the refutation review of L13499, few-circuit cycle finiteness (first cycle)"
desc: |
  Grade of the refutation-charge review of L13499, by a separately
  started fresh-context grader (Claude Opus 5.5): assignment and contract
  checks, a re-derivation of the weakest steps, reruns of the frozen
  evidence and the reviewer's programs, checks by routes of its own,
  rulings from two texts the reviewer did not have, three texts for the
  card, four required and six optional corrections word for word, and a
  ruling that the statement field stays as frozen. Grade pass; accepted
  verdict refutation-failed; tier 1 asserted as of 2026-11-29, as a
  theorem conditional on the published theorem read with its constant
  positive, on the conditions it lists.
tags: []
sources: []
created: 2026-11-29T12:39:37Z
updated: 2026-11-29T12:39:37Z
---

# Grade of the refutation review of L13499, few-circuit cycle finiteness (first cycle)

***

## Grader and independence

- **Role.** A fresh-context grader, not the author and not the reviewer, given only this grading assignment. Model: Claude Opus 5.5. I had no part in the claim, its proof, its evidence, the reviewer's assignment or the report.
- **Read.** Every file of the review folder: `grading_assignment.md`, `assignment.md`, `contract.md`, `independence.md`, `report.md`, and the six files of `subject/` (`statement.md`, `_proof.md`, `evidence/_index.md`, `evidence/main.py`, `premises/evertse_theorem_2.md`, `premises/L328.md`).
- **Material the reviewer did not have.** I also had the folder `grader_only/`: `L13501.md`, the `statement:` field and standing row of L13501, and `simons_de_weger_card.md`, the library's card of the Simons–de Weger source, whole, as held at the frozen revision. The reviewer was not given them. I used them only to rule on F3 (the "Reading" paragraph) and on what the effectivity sentences say beside it.
- **Not read.** No other file on this machine. No file of the frozen checkout was opened. No web search, no network access, no git command.
- **Run.** Each program ran at `nice -n 19`, one at a time, and wrote nothing outside the grader's scratch folder:
  - the frozen evidence in the frozen checkout, with exactly the authorized command, full and with `--quick`;
  - the reviewer's four programs, copied from the report's fenced blocks; `compare_copies.py` confirms each copy is identical to its block;
  - my own `grader_checks.py`, and `check_corrections.py` run on this grade;
  - one short timing script, not relied on, confirming that the brute-force loop of `grader_checks.py` visits all 2^23 odd z below 2^24.

  I also ran shell commands that only listed or searched files of the review folder. One of them changed directory inside a compound command, against the hand-off's rules. It read files only and changed nothing.

- **Exposure.** Organization-wide working instructions (command conduct, writing style) were present at the start. They say nothing about this claim. Nothing else reached me.

## Outcome

- **Grade: pass.**
- **Verdict accepted: refutation-failed.**
- **Tier 1, asserted as of 2026-11-29,** under the conditions in section 6.
- The `statement:` field stays as frozen. The grade depends on card texts D1, D2 and D3 and on corrections C1 to C4, which all lie outside the `statement:` field. Corrections O1 to O6 and the field sentence FS are optional.

## 1. The assignment against `independence.md`

- **Item 1, the charge.** Present: section 1 and the attack list at the end of `assignment.md`. Met.
- **Item 2, statement, convention and consumed rows.** The field is copied whole and the convention `[map: T]` is stated. The list (one ledger row, L328, and one published theorem, Evertse (1984), Theorem 2) is right for the field, the proof and the evidence: I searched the frozen bytes, and they name no other claim or source as a premise. Section 6 of the proof names Schlickewei's theorem only as the source of Evertse's proof, and Section 8 uses Euler's theorem in a remark.
- **Defect A1.** The Statement section's "Reading" paragraph states facts from L13501 (a ledger claim; the grader-only row puts it at tier 0) and from Simons and de Weger. Item 2 asks for the rows consumed by consequence sentences too. The assignment named both as context and supplied neither, so the reviewer could not check those sentences, and said so (R1, R4). **Ruling:** a defect of the assignment, immaterial to the verdict on (i) and (ii), because the proof uses neither source. I resolve it here with the grader-only files (F3; C4, D3).
- **Item 3, the subject.** Paths and freeze time (2026-11-29, 11:40:30Z) are given. **Defect A2:** no revision identifier, by the convention the assignment states; the hand-off named the frozen checkout. **Ruling:** immaterial. The reviewer read only the extraction, and the frozen evidence, rerun in the checkout by the reviewer and by me, prints the extraction's own check strings and the index's count of 73,532 blocks.
- **The cut.** The field, proof, evidence (no `evidence/verify/`, and no sentence recounting a review, since this is the first cycle) and premise fields with standing rows are as item 3 requires. **Defect A3:** the extraction carries the whole Statement section, including its "Ineffective" and "Reading" paragraphs, which go beyond the literal "Conventions and Scope paragraphs". **Ruling:** right to include. They are claim-page consequence sentences, which the checklist makes claim surfaces, and they carry no standing, tier, verdict or advocacy.
- **Defect A4.** The last lines of the Evertse page say of L13499 that "its proof page checks each hypothesis against this statement". That characterizes the subject. **Ruling (content test):** immaterial. The assignment marked these lines as no evidence; nothing in the report rests on them; and the reviewer's own clause-by-clause audit found the gap (F1) that the sentence would have hidden.
- **Items 4 to 7.** The contract and checklist are copied whole with the repository's addition (item 4). The durable home and the duty to keep code are given (item 5). The L328 row is supplied, and the live ledger was readable neither by the reviewer nor by me; that check falls to filing (item 6, see section 6). Item 7 does not apply: one claim, first cycle.
- **Exclusions.** Neither the assignment nor the hand-off, as described to me, carried private plans, motivating narrative, encouragement, sibling verdicts or reconciliation content. The hand-off gave the charge, the read set and the command rules.

## 2. The report against the contract

- **Subject block.** Complete: role and independence facts, the four paths with the freeze time, scope and convention, the independent reasoning, code location and rerun commands.
- **Independence section.** Complete. Its read list is exactly the set the assignment allowed. Its argument that the read text is the frozen text (the evidence prints the extraction's strings and counts) is sound, and my rerun agrees.
- **(a) Restatement.** Faithful. It keeps the quantifiers of (i) (C depends on r and lam only), the definitions of runs, h, `D_r`, K, m and circuits, and both forms of (ii).
- **(b) Checklist.** A verdict is given for all seven canonical modes, the repository's addition (2-adic conjugacy misuse) and all twelve named patterns, and both disciplines are reported. I agree with each verdict. The "harness leg" pass is right because no conclusion rides on the sub-leg that cannot fail (F6(c)).
- **(c) Weakest steps.** Three, re-derived in the reviewer's own words (W1 to W3).
- **(d) Strongest attack.** Exhibited with witnesses: the clause-by-clause audit, the complete r = 2 scan, and the models where the conclusion fails, with the failing step named in each.
- **(e) Dependencies.** The reading used (the supplied row) is stated, and the live check is handed to filing.
- **Verifier quotations.** This pattern falls to the grader or the integrator. The card's standing text was not given to me, so I could not check it. Any card sentence that characterizes this review or this grade must match the filed report and this grade.
- **Attacks commissioned.** Every attack surface listed in the assignment is covered.
- **Code.** Four programs with commands and outputs. All four rerun to the printed output.
- **Slips, none affecting anything.** F6(c) says that for K >= 2 the ceiling of check 3 "exceeds 3.5·10^6 q". In fact `(120/ln 2) 2^(143/10)` lies between 3.4·10^6 and 3.5·10^6 (my check 3); the point, that the sub-leg cannot fail, stands. Leg 2's suprema use one float `log2` per candidate, as the report says; they are numerical evidence, not certified bounds, and nothing rides on them.

No part is missing. The report is not void.

## 3. My own checks

### 3.1 The weakest steps, re-derived

**G1. Evertse's display (14) at the proof's parameters.** Over Q every exponent `[K_v : Q_p]` is 1, so the absolute values are the ordinary one and the p-adic ones, with `|p|_p = 1/p` forced by the product formula. For a nonzero integer t, `|t| |t|_2 |t|_3` is the part of t prime to 6. Take `S = {inf, 2, 3}`, `T = {2}`, `x = Z`, `n = r - 1 >= 1` (so the norm of display (2), introduced for n >= 1, is defined). Every hypothesis holds: the field is Q, S is finite and contains the infinite place, T is a nonempty subset, the coordinates are integers, and (13) holds because every `Z_k` is positive. The left side of (14) is the product of the prime-to-6 parts times `|sum Z|_2 = 2^(-N)` (by (P), with `a_(r-1)` odd). The right side is `C (max Z)^(-eps)`, since `Z_0` is odd. The prime-to-6 parts are at most `a_0` and the `B_i`. Taking `log2` gives (E), **but only if C > 0.** The printed statement gives C no sign. With `C <= 0`, (14) follows from (13) alone, because (13) makes the left side positive. So positivity is not a consequence of the printed clauses. It is the only reading in which (14) says anything, and the claim is conditional on the theorem read that way. This is the substance of F1.

**G2. From (E) to claim (i).** From `z + 1 = 2^(d_0) a_0`, `log2 a_0 = h - d_0`. Each toll `2^(G_i) - 1` is below `2^(G_i)`. And `N = sum (G_i + d_(i+1)) = sum G + D - d_0`. Put into (E), the gap lengths and `d_0` cancel, leaving `D < h + eps log2 max Z + c_0`. For (M): each `Z_k` is at most the total `2^N a_(r-1)`. The walk from z to the last exit (even, at least 2) gives `sum G <= D + log2 z - 1` by fact (F5), so `N < 2D + h`. Fact (F2) gives `log2 a_(r-1) <= h + bD`. So `log2 max Z < 2h + (2 + b) D`. With `eps = (lam - 1)/(2 + (2 + b) lam)`, `1 - (2 + b) eps = (4 + b)/(2 + (2 + b) lam) > 0` and `1 + 2 eps = lam (1 - (2 + b) eps)`, which gives `D_r(z) < lam h + C(r, lam)` with C depending on r and lam only. The case r = 1 is fact (F3).

**G3. Claim (ii).** The least element is odd and has an even predecessor, so it starts a circuit. The cycle identity gives `0 < n - K log2 3 <= K/(3 x_min ln 2)`. L328 at `p = n`, `q = K >= 1` is an instance of its field; with the sign known, it gives `n - K log2 3 > 1/(360 K^(133/10))`, hence (L): `x_min < (120/ln 2) K^(143/10)`. I rechecked the constants 175, 77/10, 22 and 7/2 exactly, with a ln 2 bracket of my own. Claim (i) with lam = 2 at each circuit start (its first r runs are circuits i to i + r - 1, read around the cycle) and fact (F2) give `h_(i+j) <= Q h_i + b C_r` for `j <= r`. The shift `w = C_r/2` turns this into `H_(t+1) + w <= Q (H_t + w)`. Every index below m is `tr + j` with `t <= B - 1` and `j < r`, which covers the last short block and the case r > m. Then `h_max <= Q^B (1 + w) h_0` (using `h_0 >= 1`), `K <= m h_max` by fact (F3), and (R) follows with `ln ln K <= (ln K)/2`. With `r >= 4c ln Q`, `m < c ln K` forces `m < 4c ln m + 4c g_r`: a finite, possibly empty, set of m. Then K is bounded, then `x_min` by (L), and distinct cycles have distinct least elements. The two forms of (ii) are equivalent; the strict inequality is had by shrinking delta.

**G4, my own observation on F2.** For `c < 1/(2 ln log2 3)`, about 1.086, the proof's own elementary steps already give explicit bounds. Chain with r = 1: fact (F3) gives `d_i <= h_i`, so fact (F2) gives `h_(i+1) <= (log2 3) h_i`, and `h_max <= (log2 3)^(m-1) h_0`. Then, for K >= 2, `ln K < 2 ln m + 2 (m - 1) ln(log2 3) + 7`, and `m < c ln K` bounds m, and then K, explicitly whenever `1/c > 2 ln(log2 3)`. So ineffectivity belongs to the proof as written, which always takes r >= 2, and not to statement (ii) at every c. This supports D1.

### 3.2 Reruns

- **The frozen evidence**, full run: exit status 0 and ten checks passing, with output identical to the report's ("73532 blocks", "18 cycles", "40 rational cycles"). With `--quick`: "4892 blocks", exit status 0.
- **The reviewer's programs**, byte-identical copies: outputs identical to the report. Leg 1: 16482 blocks, 0 failed, negative control 0, 38 rational cycles, 0 bad. Leg 2: every line identical. Leg 3: 169 cycles, 0 failed, 0 cut off, the same m list, -7.44, family failures 0. Leg 4: all ten checks pass.

### 3.3 Checks by my own routes (`grader_checks.py`)

1. **Claim (i) at r = 2 and r = 3, by brute force.** I read every odd z below `2^24` (r = 2) and `2^22` (r = 3) in closed form from `v2`, a different primitive from both the author's forward parsing and the reviewer's 2-adic zero-run reading. At r = 2 the largest `D_2 - lam h` is 4.8000, 5.8800 and 5.9880 for lam = 1.1, 1.01 and 1.001, each at z = 4095. Every z below `2^24` has first depth at most 24, so it lies inside the reviewer's region (first depth at most 26). The maxima do not exceed the reviewer's suprema, and they equal it at lam = 1.1, at the same witness. At r = 3 the maxima are 7.8, 8.88 and 8.988, also at z = 4095. Stepping T term by term at each witness gives the same `D_r`.
2. **The reviewer's witness for lam = 1.01 and 1.001**, stepped by T: `d_0 = 12`, `G = 1`, `d_1 = 270`, and exactly `12.66 < D_2 - h < 12.67` and `269.33 < h < 269.34`.
3. **The constants**, with ln 2 from the series `2 atanh(1/3)` and e from its Taylor sum, in rationals: `120/ln 2 + 1 < 175`, `175^10 < 2^77`, `ln(22/ln 2) < 7/2`, `ln 2 < 1` and `3^5 < 2^8` all hold. The ceiling `(120/ln 2) 2^(143/10)` lies between 3.4·10^6 and 3.5·10^6.
4. **The cycles behind evidence check 3**, found by Brent's algorithm. There are 22 cycles from starts below 4000; 4 have an element divisible by q and are skipped by the evidence; 18 are kept, the evidence's count. The longest walk from a start through one period is 165 steps, far below the evidence's cap of 2000, so no start was dropped. Cycles with K = 1 have `x_min <= q`. Every kept least element lies at least a factor `2^7.44` below the bound (L).

## 4. Rulings on the findings

**F1, the constant's sign. Accepted.** Section 3 of the proof writes "there is C > 0", and (E) takes `log2(1/C)`. The page prints no sign, and Section 7's audit has no positivity item. As G1 shows, positivity is neither printed nor a consequence of the print; it is the reading under which (14) has content. The claim is a theorem conditional on Theorem 2 read with C > 0, and the tier states that condition. **Required:** C3, the proof's own audit item, and D2 on the card. **Recommended, and the grade does not depend on it:** O1, the sentence for the library page. That sentence is marked as a reading, not a printed clause and not a consequence.

**F2, the effectivity sentences. Accepted in all four parts.**

- (a) The field's "gives no value of C(r, lam)", read for every r, fails at r = 1, where Section 4 gives `C(1, lam) = 0`. It holds for every r >= 2.
- (b) "The statement is ineffective" describes the proof. The reviewer's algebra is right: if L13501's field holds, then `m < c ln K < 1070 c m / ln(2 + m)` gives `ln(2 + m) < 1070 c`, an explicit bound. And G4 shows that for c below about 1.086 the proof's own steps at r = 1 already give explicit bounds.
- (c) The Statement section's "The constant C(r, lam) is the constant of Evertse's Theorem 2" is false as an identity. `C(r, lam)` is computed from Evertse's constant at `n = r - 1` and an eps fixed by lam, and `C(1, lam) = 0`.
- (d) "which its proof does not compute", said of Evertse's proof, goes beyond the page, which records only that the print gives no value and no effectivity remark and that the proof was not checked. The same assertion stands in Section 6 of the proof ("whose proof, through Schlickewei's p-adic Subspace Theorem, does not compute"), which the report did not list; I extend the finding to that site. The proof's ineffectivity does not depend on it: the proof uses only the statement, which gives no value.

**Ruling on the field.** The field **must stay as frozen** for the tier asserted here. It does not need to change. Its mathematical content, (i), (ii) and the equivalence, is verified. Its last sentence is about the proof, is true of it for every r >= 2, and is inexact only at r = 1 and in calling the statement, rather than the proof, ineffective. Card text D1, beside the field, states exactly that. The author may instead repair the field, for example with sentence FS below, but a repaired field is a new frozen subject. My tier assertion covers **only the frozen field** read with D1. It does **not** cover the field with FS in place; that would take a fresh blind review. **Required:** D1, C1 (the Statement section) and C2 (Section 6), the last two outside the field.

**F3, the "Reading" paragraph. Accepted, ruled with the grader-only files.**

- **R1.** The library card says that Theorem 3(d) has "four range ceilings and floors". It records the ceiling `1.4784 m delta^m`, with the printed range `91 <= m <= 515619` for the constant 1.4784. Its instantiation of the companion `x_min` ceiling at m = 92 reads `delta^92` as `(log2 3)^92`. Its comparison with L13501 (weaker wherever `ln(2 + m) <= 2323`, that is, where `1070 / ln(2 + m) >= ln(log2 3)`) confirms that this is a ceiling on K of size `m (log2 3)^m`. So the form is right for that range, and k is 1.4784 there. But the published result is a set of ceilings over ranges of m, and the card gives no other range's constant. The sentence's singular "the published ceiling" and its undefined k are defects. **Required:** C4.
- **R2.** Correct: apply (ii) with `c = 2/delta`.
- **R3.** Correct.
- **R4.** L13501's field states, for every positive T-cycle with K odd elements and m circuits (with the same definitions of K, m and circuit), `ln K < 1070 m / ln(2 + m)`. So the sentence quotes it correctly. But the supplied row puts L13501 at tier 0 (status proved): the ceiling is author-recorded, not verified. The proof does not use it. Neither grader-only file names L13501's published theorem, so "through a different and much longer published theorem" is unchecked by me. **Required:** D3 on the card. **Optional:** O6.
- **Outside the subject.** The library card says the L13499 card "states what Theorem 3(d) with Theorem 3(a) already gives of its conclusion, finiteness of the cycles with m < c ln K for every c below 1 / ln(log2 3)", and evidence check 4 checks a value `1 / ln(log2 3)` "that the card prints". No such sentence is in the reviewed subject. Wherever it stands on the card, it was not reviewed, and the tier does not cover it.

**F4, every orbit has at least r runs. Accepted.** The step is true (fact (F1), and even terms strictly decrease) and unstated. **Optional:** O2.

**F5, Section 9's sentences. Accepted.** The "three places" list omits integrality in (14), positivity of `a_0`, and positivity in fact (F5). The mod-30 sentence "for every k" is true by the reviewer's explicit orbit, which I checked by hand. **Optional:** O3.

**F6, evidence notes. Accepted (a) to (e)**, with the 3.5·10^6 slip corrected as above. My Brent count confirms (b), and it confirms (d) for check 3: nothing was skipped. None of these touches the verdict, because (L) is proved from L328, not tested. **Optional:** O4 (index wording and the docstring) and O5 (fail loudly at the step caps).

**F7, overloaded notation. Accepted as an observation.** I also found no slip caused by it. No change.

**F8, sharpness of Section 8. Accepted.** I re-derived the ceiling `D_2 - h < log2(3^(d_0)/2 + 1)` from `a_1 >= 1`. No change.

**F9, the complete r = 2 attack. Accepted as an attack record.** My brute force agrees with it on the region they share. No change.

**F10, models where the conclusion fails. Accepted.** I re-derived the family `q = 2^n - 3^K`, `z = 3^K - 2^K` by hand: the run from z has depth K and its exit is `2^(n-K) z`. No change.

## 5. Corrections, word for word

Every correction below lies **outside** the `statement:` field, except FS, which is optional and not covered by the tier. Each old text is copied from the frozen extraction and occurs exactly once in it; applied in the order given, every one applies (see `check_corrections.py`). Every line of new text and card text is at most 72 characters long.

### Required card texts (the grade depends on them)

These are new text for the card, written where the card records its standing.

Card text (D1), beside the `statement:` field:

```text
The last sentence of the statement field describes the proof, not a
property of the statement. Its words "gives no value of C(r, lam)"
hold for every r >= 2; for r = 1 the proof gives C(1, lam) = 0
without Evertse's theorem. "Ineffective" means only that the proof as
written gives no value of these constants and no bound on the
exceptional cycles. It does not say that no effective bound exists by
other means.
```

Card text (D2), in the standing:

```text
Claims (i) and (ii) are theorems conditional on Evertse (1984),
Theorem 2, as published, read with its constant C positive, which the
print does not state. The library has compared that theorem's
statement with the print and has not verified its proof. The proof
also consumes L328, at tier 1 in the standing row read for the grade.
```

Card text (D3), beside the Statement section:

```text
The Reading paragraph's sentences on Simons and de Weger and on L13501
report what those sources state. This claim's proof uses neither, and
its tier does not cover those sentences; L13501's standing is on its
own card.
```

### Required corrections (the grade depends on them)

**C1 (F2 (a), (c), (d)).** The Statement section, paragraph "Ineffective". Outside the field.

File: `wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index.md`, Statement section (extraction: `subject/statement.md`).

Old text:

```text
**Ineffective.** The constant `C(r, lam)` is the constant of
Evertse's Theorem 2, which that theorem asserts to exist and which its
proof does not compute. So the proof gives no value of `C(r, lam)`,
and for a given c it gives no bound on K or m for the finitely many
cycles with `m < c ln K`, and no way to list them.
```

New text:

```text
**Ineffective.** For `r >= 2` the constant `C(r, lam)` is computed
from the constant of Evertse's Theorem 2 at `n = r - 1` and at an eps
fixed by lam. That theorem asserts its constant to exist and gives no
value of it. So the proof gives no value of `C(r, lam)` for `r >= 2`
(for `r = 1` it gives `C(1, lam) = 0`), and for a given c it gives no
bound on K or m for the finitely many cycles with `m < c ln K`, and no
way to list them. This describes the proof; it does not say that no
bound can be found by other means.
```

**C2 (F2 (a), (d), extended to Section 6).** The proof, Section 6. Outside the field.

File: `wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_proof.md` (extraction: `subject/_proof.md`).

Old text:

```text
Every constant above is explicit except `C(eps, r)` of Evertse's
Theorem 2, which the theorem asserts to exist and whose proof, through
Schlickewei's p-adic Subspace Theorem, does not compute. It enters
`c_0(r, eps)`, hence `C(r, lam)`, `g_r` and `M_c`. So the proof gives no
value of `C(r, lam)`, and for each c no bound on K or m for the cycles
with `m < c ln K`.
```

New text:

```text
Every constant above is explicit except `C(eps, r)` of Evertse's
Theorem 2, which the theorem asserts to exist and of which its
statement gives no value. This proof uses only that statement; the
theorem's own proof is not verified here. `C(eps, r)` enters
`c_0(r, eps)`, hence `C(r, lam)` for `r >= 2`, `g_r` and `M_c`. So the
proof gives no value of `C(r, lam)` for `r >= 2` (Section 4 gives
`C(1, lam) = 0`), and for each c no bound on K or m for the cycles
with `m < c ln K`.
```

**C3 (F1).** The proof, Section 7, item "The constant". Outside the field.

File: `wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_proof.md` (extraction: `subject/_proof.md`).

Old text:

```text
- **The constant.** C depends only on eps, S, K and n, so here on eps
  and r, and through `eps(lam)` on r and lam. It is the same for every
  T, though only `T = {2}` is used. Its value is not given; Section 6
  records what that leaves unknown.
```

New text:

```text
- **The constant.** C depends only on eps, S, K and n, so here on eps
  and r, and through `eps(lam)` on r and lam. It is the same for every
  T, though only `T = {2}` is used. Its value is not given; Section 6
  records what that leaves unknown. The print does not say that C is
  positive. The proof reads it with `C > 0`, as Section 3 states it:
  with `C <= 0`, (14) would hold for every x satisfying (13) and say
  nothing. This positivity is a reading of the print, neither a
  printed clause nor a consequence of one, and the claim is
  conditional on the theorem so read.
```

**C4 (F3, R1).** The Statement section, paragraph "Reading", first sentence. Outside the field.

File: `wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index.md`, Statement section (extraction: `subject/statement.md`).

Old text:

```text
**Reading.** The published ceiling of Simons and de Weger has the form
`K < k m (log2 3)^m`, exponential in m. Claim (ii) says that no fixed
```

New text:

```text
**Reading.** Simons and de Weger, Theorem 3(d), give ceilings on K for
ranges of m; for `91 <= m <= 515619` it is `K < 1.4784 m (log2 3)^m`,
exponential in m. Claim (ii) says that no fixed
```

### Optional corrections (the grade does not depend on them)

**O1 (F1), recommended.** The library page of the theorem, after its normalization sentence. This file is a premise page, not part of L13499's subject. The added sentences are a reading of the print, not a printed clause and not a consequence of the printed clauses, and they say so.

File: `library/evertse_1984_sums_of_s_units/theorem_2.md` (extraction: `subject/premises/evertse_theorem_2.md`).

Old text:

```text
this is a consequence of display (1), not a printed clause.
```

New text:

```text
this is a consequence of display (1), not a printed clause. The print
does not say that C is positive, and positivity is not a consequence
of the printed clauses: with C = 0, (14) holds for every x satisfying
(13), since (13) makes its left side positive. A consumer reads the
theorem with C > 0, the only reading in which (14) says anything; this
is a reading of the print, not a printed clause.
```

**O2 (F4).** The proof, Section 2. Outside the field.

File: `wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_proof.md` (extraction: `subject/_proof.md`).

Old text:

```text
`z_i + 1 = 2^(d_i) a_i`. Between the exit of run i and the start
```

New text:

```text
`z_i + 1 = 2^(d_i) a_i`. These runs exist: by (F1) a run from an odd x
has `v2(x + 1)` terms, and a stretch of even terms ends, since an even
step strictly decreases x. Between the exit of run i and the start
```

**O3 (F5, F6(c)).** The proof, Section 9, in three places. Outside the field.

File: `wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_proof.md` (extraction: `subject/_proof.md`).

Old text:

```text
Integrality and positivity enter in three places: the depth of a run is
at most the bit height of its start (F3), the tolls are positive so no
subsum vanishes, and the least element of a cycle is at least 1. The
```

New text:

```text
Integrality and positivity enter in several places: the depth of a run
is at most the bit height of its start (F3); Evertse's theorem needs
integer coordinates; the bank `a_0` and the tolls are positive, so no
subsum vanishes; an odd step at most doubles a positive integer (F5);
and the least element of a cycle is at least 1. The
```

Old text:

```text
cycle with one circuit and `k + 1` odd elements for every k.
```

New text:

```text
cycle with one circuit and `k + 1` odd elements for every k: from
`3^k` it multiplies by 5/3 k times to `5^k`, doubles to `2 * 5^k`,
multiplies by 3/5 k times to `2 * 3^k`, and halves back to `3^k`.
```

Old text:

```text
the maps `3x + q`; and the constants of (L'). It does not rerun
```

New text:

```text
the maps `3x + q`, where it cannot fail, since their least elements lie
far below it; and the constants of (L'). Logarithms are compared in
ball arithmetic, not exactly. It does not rerun
```

**O4 (F6 (a), (b), (c), (e)).** The evidence index, three items, and the matching docstring lines of `main.py`. Outside the field.

File: `wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/_index.md` (extraction: `subject/evidence/_index.md`).

Old text:

```text
   start below `2^15` and from 2000 random odd starts of 20 to 200 bits,
```

New text:

```text
   start from 3 to `2^15 - 1` and from 2000 random odd starts of 20 to
   200 bits,
```

Old text:

```text
   `x -> (3x + q)/2` for q in 1, 5, 7, 11, 13 through starts below 4000.
```

New text:

```text
   `x -> (3x + q)/2` for q in 1, 5, 7, 11, 13 through starts below 4000
   whose elements are prime to q. The bound cannot fail on these cycles,
   whose least elements lie at least a factor `2^7` below it, so it
   checks the direction of the formula, not (L), which the proof
   derives from L328.
```

Old text:

```text
   `1 / ln(log2 3)` that [the claim](../_index.md) prints.
```

New text:

```text
   `1 / ln(log2 3)` that [the card](../_index.md) prints outside the
   claim's statement.
```

File: `wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/main.py` (extraction: `subject/evidence/main.py`).

Old text:

```text
   start below 2^15 and from 2000 random odd starts of 20 to 200 bits
   (below 2^11 and 200 random starts with --quick): every stretch between
   runs is a pure even gap with toll 2^G - 1; the hop identity; the
```

New text:

```text
   start from 3 to 2^15 - 1 and from 2000 random odd starts of 20 to 200
   bits (3 to 2^11 - 1 and 200 random starts with --quick): every
   stretch between runs is a pure even gap with toll 2^G - 1; the hop
   identity; the
```

**O5 (F6(d)).** `main.py`, failing loudly at the step caps. Outside the field. After this change, check 1 must count a start whose block passes `MAX_STEPS` as a failed block, and check 3 must stop with an error naming any start whose orbit does not repeat within `CYCLE_STEPS`. The printed lines of a passing run are unchanged.

File: `wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/main.py` (extraction: `subject/evidence/main.py`).

Old text:

```text
            if got is None:
                continue
```

New text:

```text
            if got is None:
                bad += 1
                continue
```

Old text:

```text
            x = (3 * x + q) // 2 if x & 1 else x // 2
    return [found[key] for key in sorted(found)]
```

New text:

```text
            x = (3 * x + q) // 2 if x & 1 else x // 2
        else:
            raise RuntimeError(
                f"no cycle within {CYCLE_STEPS} steps from {start}")
    return [found[key] for key in sorted(found)]
```

**O6 (F3, R4).** The Statement section, paragraph "Reading", last line. Outside the field. D3 already discloses what this says.

File: `wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index.md`, Statement section (extraction: `subject/statement.md`).

Old text:

```text
through a different and much longer published theorem.
```

New text:

```text
through a different and much longer published theorem. This proof does
not use L13501.
```

### Field sentence FS (F2), optional and not covered by the tier

This is **inside** the `statement:` field. My tier assertion covers only the frozen field, with D1 beside it; it does **not** cover the field with this sentence in place. A field changed this way is a new frozen subject: the card would stay author-recorded, disclose the repair, and take a tier only from a fresh blind review. In the card file the field's lines carry the indentation of its block; the extraction shows them without it, so apply this with the field's own indentation.

File: `wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index.md`, `statement:` field (extraction: `subject/statement.md`).

Old text:

```text
distinct positive T-cycles. The statement is ineffective: the proof
uses Evertse (1984), Theorem 2, whose constant it does not compute,
and gives no value of C(r, lam) and, for each c, no bound on K or m
for the finitely many cycles with m < c ln K. [map: T]
```

New text:

```text
distinct positive T-cycles. The proof is ineffective: for r >= 2 it
uses Evertse (1984), Theorem 2, whose constant it does not compute,
and gives no value of C(r, lam), and for each c it gives no bound on
K or m for the finitely many cycles with m < c ln K. [map: T]
```

## 6. Grade, verdict and tier

**Grade: pass.** The assignment's defects (A1 to A4) are immaterial and resolved above. The report meets the contract in every part, its attacks are serious and cover the commissioned surface, and its findings hold.

**Verdict accepted: refutation-failed.** Claims (i) and (ii), and the equivalence of the two forms of (ii), survived every attack, the reviewer's and mine. The defects found are in sentences about the proof and about outside sources, not in the mathematics.

**Tier 1 for L13499, asserted as of 2026-11-29.** It covers claims (i) and (ii) and the equivalence of the two forms of (ii), as stated in the frozen `statement:` field. Its conditions:

1. **Conditional on the published theorem.** The claim is a theorem conditional on Evertse (1984), Theorem 2, as published, read with its constant C positive. The print does not state the sign (F1, G1). The library holds the theorem at "claims checked; proof not verified": it compared the statement with the print and has not verified the proof. Nothing in this grade verifies that proof, and the card must not present the claim as unconditional (D2).
2. **L328.** The supplied row gives L328 at **tier 1**, status proved, with no stale mark (`| L328 | rhin87 effective measure | g1_tower | proved | 1 | Collatz.L328.claim |`). The proof uses it exactly as its field states, at `p = n`, `q = K`. I did not read the live ledger. At filing, the integrator confirms that L328's live row still shows tier at least 1 and no stale mark. If it does not, this tier is not asserted.
3. **The field stays as frozen**, with D1 beside it. A changed field is a new frozen subject, and this grade warrants no tier for it.
4. **The required corrections** C1 to C4 are made exactly as given, and the card discloses them as the places where the current text differs from the reviewed text. D2 and D3 are on the card.
5. **What the tier does not cover:** the Reading paragraph's statements about Simons and de Weger and about L13501; any card text outside the reviewed subject, including the sentence that the library card attributes to this card on what Simons and de Weger give for c below `1 / ln(log2 3)`; and Evertse's proof and L328's proof.

## Programs

All three use only the Python standard library. As run, each was invoked as

`PYTHONDONTWRITEBYTECODE=1 nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the grader's scratch folder>/<file> [arguments]`

Once filed beside this grade, from the repository root:

`PYTHONDONTWRITEBYTECODE=1 nice -n 19 uv run --no-sync python wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/verify/refutation_review/<file> [arguments]`

`grader_checks.py` (no arguments; runtime about 4 s):

```python
#!/usr/bin/env python3
"""Grader's checks for the review of L13499, by routes other than the author's and the reviewer's.

1. Claim (i) at r = 2 and r = 3 by brute force over every odd z below 2^BITS[r]:
   the largest D_r(z) - lam h(z) for lam = 1.1, 1.01, 1.001. Each run is read
   in closed form (depth v2(z + 1), exit 3^d a - 1, next start the exit with
   its factors 2 removed); each maximizing z is then recomputed by stepping T
   one term at a time. Every z below 2^24 has first depth at most 24, so for
   r = 2 the maxima may not exceed the suprema that the reviewer reports over
   all z of first depth at most 26.
2. The reviewer's witness for lam = 1.01 and 1.001, z = 2^12 a - 1 with
   a = -3^(-12) mod 2^271: its runs by stepping T, and D_2 - h bracketed in
   exact integers.
3. The constants of (L) and (L') in rationals, with ln 2 bracketed by the
   series 2 atanh(1/3) and e bounded below by its Taylor sum; and the ceiling
   q (120/ln 2) K^(143/10) at K = 2 placed between 3.4e6 q and 3.5e6 q.
4. The cycles of x -> (3x + q)/2 (x odd), x/2 (x even) for q in 1, 5, 7, 11, 13
   met from starts below 4000, found by Brent's algorithm: how many there are,
   how many have an element divisible by q (the frozen evidence skips these),
   the longest walk from a start through one period (the frozen evidence stops
   at 2000 steps), and the least margin log2(ceiling / x_min) of the bound (L).
"""

import math
import sys
from fractions import Fraction as F
from math import factorial

BITS = {2: 24, 3: 22}
LAMS = (1.1, 1.01, 1.001)
# reviewer's suprema for r = 2 over all z of first depth <= 26 (report, leg 2)
REVIEWER_SUP = {1.1: 4.8000, 1.01: 9.9686, 1.001: 12.3927}
CYCLE_Q = (1, 5, 7, 11, 13)
CYCLE_STARTS = 4000
EVIDENCE_STEP_CAP = 2000
BRENT_CAP = 10**6
P3 = [3**d for d in range(400)]


def v2(n: int) -> int:
    """Return the 2-adic order of the nonzero integer n."""
    return (n & -n).bit_length() - 1


def step(x: int) -> int:
    """Return T(x)."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


def depth_sum_closed(z: int, r: int) -> int:
    """Return D_r(z), each run read in closed form from v2."""
    total, x = 0, z
    for i in range(r):
        y = x + 1
        d = v2(y)
        total += d
        if i == r - 1:
            return total
        e = P3[d] * (y >> d) - 1
        x = e >> v2(e)
    return total


def depth_sum_stepped(z: int, r: int) -> int:
    """Return D_r(z) by stepping T one term at a time."""
    total, runs, x, prev_odd = 0, 0, z, False
    while True:
        odd = bool(x & 1)
        if odd and not prev_odd:
            runs += 1
            if runs > r:
                return total
        total += odd
        prev_odd = odd
        x = step(x)


def brute_force(r: int) -> bool:
    """Part 1 for one r; return whether it passed."""
    best = {lam: (-math.inf, 0) for lam in LAMS}
    l0, l1, l2 = LAMS
    for z in range(1, 1 << BITS[r], 2):
        dsum = depth_sum_closed(z, r)
        h = math.log2(z + 1)
        if dsum - l0 * h > best[l0][0]:
            best[l0] = (dsum - l0 * h, z)
        if dsum - l1 * h > best[l1][0]:
            best[l1] = (dsum - l1 * h, z)
        if dsum - l2 * h > best[l2][0]:
            best[l2] = (dsum - l2 * h, z)
    ok = True
    for lam in LAMS:
        val, z = best[lam]
        stepped = depth_sum_stepped(z, r)
        same = stepped == depth_sum_closed(z, r)
        within = r != 2 or val <= REVIEWER_SUP[lam] + 1e-6
        ok &= same and within
        print(f"r={r}, odd z < 2^{BITS[r]}, lam={lam}: max D_r - lam h = {val:.4f} at z={z}"
              f" (D_r={stepped}, h={math.log2(z + 1):.3f}); stepped equals closed form: {same}"
              + (f"; at most the reviewer's {REVIEWER_SUP[lam]}: {within}" if r == 2 else ""))
    return ok


def reviewer_witness() -> bool:
    """Part 2: the reviewer's witness z = 2^12 a - 1, a = -3^(-12) mod 2^271."""
    mod = 1 << 271
    a = (-pow(3**12, -1, mod)) % mod
    z = (a << 12) - 1
    x, runs = z, []
    while len(runs) < 3:
        d = 0
        while x & 1:
            x, d = step(x), d + 1
        g = 0
        while not x & 1:
            x, g = step(x), g + 1
        runs.append((d, g))
    d0, g0 = runs[0]
    d1 = runs[1][0]
    dsum = d0 + d1
    # 12.66 < D_2 - h < 12.67  <=>  2^(100 D_2 - 1267) < (z + 1)^100 < 2^(100 D_2 - 1266)
    lo_ok = (1 << (100 * dsum - 1267)) < (z + 1) ** 100
    hi_ok = (z + 1) ** 100 < (1 << (100 * dsum - 1266))
    # 269.33 < h < 269.34
    h_ok = (1 << 26933) < (z + 1) ** 100 < (1 << 26934)
    ok = (d0, g0, d1) == (12, 1, 270) and lo_ok and hi_ok and h_ok
    print(f"reviewer's witness: d_0={d0}, G={g0}, d_1={d1}, D_2={dsum};"
          f" exactly 12.66 < D_2 - h < 12.67 and 269.33 < h < 269.34: {lo_ok and hi_ok and h_ok}")
    return ok


def constants() -> bool:
    """Part 3: the constants in rationals."""
    n = 30
    s = 2 * sum(F(1, (2 * k + 1) * 3 ** (2 * k + 1)) for k in range(n + 1))
    lo2, hi2 = s, s + F(9, 4 * (2 * n + 3) * 3 ** (2 * n + 3))
    e_lo = sum(F(1, factorial(k)) for k in range(13))
    sqrt_e_lo = F(16487, 10000)
    checks = [
        ("ln 2 bracket from 2 atanh(1/3) has width < 1e-25", hi2 - lo2 < F(1, 10**25)),
        ("e^(1/2) > 1.6487, since 1.6487^2 < e", sqrt_e_lo**2 < e_lo),
        ("b < 3/5: 3^5 < 2^8", 3**5 < 2**8),
        ("120/ln 2 + 1 < 175: 120 < 174 ln 2", 120 < 174 * lo2),
        ("log2 175 < 77/10: 175^10 < 2^77", 175**10 < 2**77),
        ("ln(22/ln 2) < 7/2: 22 < ln 2 e^3 e^(1/2)", 22 < lo2 * e_lo**3 * sqrt_e_lo),
        ("ln 2 - 1 < 0", hi2 < 1),
        ("(120/ln 2) 2^(143/10) < 3.5e6", 120**10 * 2**143 < (F(35 * 10**5) * lo2) ** 10),
        ("(120/ln 2) 2^(143/10) > 3.4e6", 120**10 * 2**143 > (F(34 * 10**5) * hi2) ** 10),
    ]
    for name, good in checks:
        print(f"  [{'ok' if good else 'FAIL'}] {name}")
    return all(good for _, good in checks)


def brent(q: int, x0: int) -> tuple[int, int, int]:
    """Return (period, tail, an element of the cycle) of the orbit of x0; raise at the cap."""
    def f(x: int) -> int:
        return (3 * x + q) // 2 if x & 1 else x // 2
    power = period = 1
    tortoise, hare = x0, f(x0)
    steps = 0
    while tortoise != hare:
        if power == period:
            tortoise, power, period = hare, power * 2, 0
        hare = f(hare)
        period += 1
        steps += 1
        if steps > BRENT_CAP:
            raise RuntimeError(f"no cycle within {BRENT_CAP} steps from {x0} at q={q}")
    tortoise = hare = x0
    for _ in range(period):
        hare = f(hare)
    tail = 0
    while tortoise != hare:
        tortoise, hare, tail = f(tortoise), f(hare), tail + 1
    return period, tail, tortoise


def cycles_by_brent() -> bool:
    """Part 4: the cycles behind the frozen evidence's check 3."""
    ln2 = math.log(2)
    total = skipped = 0
    longest = 0
    least_margin = math.inf
    k1_ok = True
    for q in CYCLE_Q:
        found: dict[int, list[int]] = {}
        for start in range(1, CYCLE_STARTS):
            period, tail, entry = brent(q, start)
            longest = max(longest, tail + period)
            cyc, x = [], entry
            for _ in range(period):
                cyc.append(x)
                x = (3 * x + q) // 2 if x & 1 else x // 2
            found.setdefault(min(cyc), cyc)
        for low, cyc in found.items():
            total += 1
            if q > 1 and any(x % q == 0 for x in cyc):
                skipped += 1
                continue
            K = sum(x & 1 for x in cyc)
            if K == 1:
                k1_ok &= low <= q
            margin = math.log2(q * 120 / ln2) + 14.3 * math.log2(K) - math.log2(low)
            least_margin = min(least_margin, margin)
    kept = total - skipped
    ok = kept == 18 and longest < EVIDENCE_STEP_CAP and k1_ok and least_margin > 0
    print(f"cycles from starts < {CYCLE_STARTS}, q in {CYCLE_Q}: {total} in all, {skipped} with an"
          f" element divisible by q, {kept} kept (the frozen evidence prints 18)")
    print(f"longest walk from a start through one period: {longest} steps"
          f" (the frozen evidence's cap is {EVIDENCE_STEP_CAP})")
    print(f"K = 1 cycles have x_min <= q: {k1_ok};"
          f" least log2(q (120/ln 2) K^14.3 / x_min) over kept cycles: {least_margin:.2f}")
    return ok


def main() -> int:
    ok = True
    for r in (2, 3):
        ok &= brute_force(r)
    ok &= reviewer_witness()
    ok &= constants()
    ok &= cycles_by_brent()
    print("ALL PASS" if ok else "SOME CHECK FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output (exit status 0):

```
r=2, odd z < 2^24, lam=1.1: max D_r - lam h = 4.8000 at z=4095 (D_r=18, h=12.000); stepped equals closed form: True; at most the reviewer's 4.8: True
r=2, odd z < 2^24, lam=1.01: max D_r - lam h = 5.8800 at z=4095 (D_r=18, h=12.000); stepped equals closed form: True; at most the reviewer's 9.9686: True
r=2, odd z < 2^24, lam=1.001: max D_r - lam h = 5.9880 at z=4095 (D_r=18, h=12.000); stepped equals closed form: True; at most the reviewer's 12.3927: True
r=3, odd z < 2^22, lam=1.1: max D_r - lam h = 7.8000 at z=4095 (D_r=21, h=12.000); stepped equals closed form: True
r=3, odd z < 2^22, lam=1.01: max D_r - lam h = 8.8800 at z=4095 (D_r=21, h=12.000); stepped equals closed form: True
r=3, odd z < 2^22, lam=1.001: max D_r - lam h = 8.9880 at z=4095 (D_r=21, h=12.000); stepped equals closed form: True
reviewer's witness: d_0=12, G=1, d_1=270, D_2=282; exactly 12.66 < D_2 - h < 12.67 and 269.33 < h < 269.34: True
  [ok] ln 2 bracket from 2 atanh(1/3) has width < 1e-25
  [ok] e^(1/2) > 1.6487, since 1.6487^2 < e
  [ok] b < 3/5: 3^5 < 2^8
  [ok] 120/ln 2 + 1 < 175: 120 < 174 ln 2
  [ok] log2 175 < 77/10: 175^10 < 2^77
  [ok] ln(22/ln 2) < 7/2: 22 < ln 2 e^3 e^(1/2)
  [ok] ln 2 - 1 < 0
  [ok] (120/ln 2) 2^(143/10) < 3.5e6
  [ok] (120/ln 2) 2^(143/10) > 3.4e6
cycles from starts < 4000, q in (1, 5, 7, 11, 13): 22 in all, 4 with an element divisible by q, 18 kept (the frozen evidence prints 18)
longest walk from a start through one period: 165 steps (the frozen evidence's cap is 2000)
K = 1 cycles have x_min <= q: True; least log2(q (120/ln 2) K^14.3 / x_min) over kept cycles: 7.44
ALL PASS
```

`check_corrections.py` (arguments: this grade file, then the review folder that holds the frozen extraction `subject/`; it checks against the frozen text, so it is run before the corrections are applied; runtime well under 1 s):

```python
#!/usr/bin/env python3
"""Check the word-for-word corrections of a grade against the frozen extraction.

Usage: check_corrections.py GRADE_FILE FOLDER

GRADE_FILE is the grade in Markdown. FOLDER holds the frozen extraction under
subject/. In the grade, each correction names its extracted file as
"(extraction: `subject/...`)" and then gives an "Old text:" and a "New text:"
block fenced as text; each "Card text" block is new text for the card.

For each extracted file the corrections are applied in the order the grade
gives them. The check fails unless every old text occurs exactly once in the
file as it stands when the correction is applied, every line of every new
text and card text is at most 72 characters long, and every corrected Python
file still compiles.
"""

import re
import sys
from pathlib import Path

WIDTH = 72


def blocks(grade: str) -> list[tuple[str, str, str]]:
    """Return (kind, extraction, body) for each Old, New and Card block, in order."""
    out = []
    extraction = ""
    lines = grade.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i]
        found = re.search(r"\(extraction: `(subject/[^`]+)`\)", line)
        if found:
            extraction = found.group(1)
        kind = next((k for k in ("Old text", "New text", "Card text") if line.startswith(k)), None)
        if kind:
            j = i + 1
            while lines[j].strip() == "":
                j += 1
            if lines[j] != "```text":
                raise ValueError(f"line {j + 1}: expected a text fence after {kind!r}")
            k = j + 1
            while lines[k] != "```":
                k += 1
            out.append((kind, extraction, "\n".join(lines[j + 1 : k])))
            i = k
        i += 1
    return out


def main() -> int:
    grade = Path(sys.argv[1]).read_text()
    folder = Path(sys.argv[2])
    texts: dict[str, str] = {}
    bad = 0
    pending = None
    count = {"Old text": 0, "New text": 0, "Card text": 0}
    for kind, extraction, body in blocks(grade):
        count[kind] += 1
        if kind != "Old text":
            long = [line for line in body.split("\n") if len(line) > WIDTH]
            if long:
                bad += 1
                print(f"{kind} for {extraction or 'the card'}: {len(long)} line(s) over {WIDTH}:")
                for line in long:
                    print(f"    {len(line)}: {line}")
        if kind == "Old text":
            pending = (extraction, body)
        elif kind == "New text":
            source, old = pending
            if source not in texts:
                texts[source] = (folder / source).read_text()
            hits = texts[source].count(old)
            if hits != 1:
                bad += 1
                print(f"old text in {source} occurs {hits} times: {old[:60]!r}...")
            else:
                texts[source] = texts[source].replace(old, body)
                print(f"applied to {source}: {old.split(chr(10))[0][:56]!r}")
            pending = None
    for source, text in texts.items():
        if source.endswith(".py"):
            try:
                compile(text, source, "exec")
                print(f"{source} after the corrections compiles")
            except SyntaxError as err:
                bad += 1
                print(f"{source} after the corrections does not compile: {err}")
    print(f"old texts: {count['Old text']}, new texts: {count['New text']},"
          f" card texts: {count['Card text']}, failures: {bad}")
    return 0 if bad == 0 and count["Old text"] == count["New text"] else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output (exit status 0):

```
applied to subject/statement.md: '**Ineffective.** The constant `C(r, lam)` is the constan'
applied to subject/_proof.md: 'Every constant above is explicit except `C(eps, r)` of E'
applied to subject/_proof.md: '- **The constant.** C depends only on eps, S, K and n, s'
applied to subject/statement.md: '**Reading.** The published ceiling of Simons and de Wege'
applied to subject/premises/evertse_theorem_2.md: 'this is a consequence of display (1), not a printed clau'
applied to subject/_proof.md: '`z_i + 1 = 2^(d_i) a_i`. Between the exit of run i and t'
applied to subject/_proof.md: 'Integrality and positivity enter in three places: the de'
applied to subject/_proof.md: 'cycle with one circuit and `k + 1` odd elements for ever'
applied to subject/_proof.md: "the maps `3x + q`; and the constants of (L'). It does no"
applied to subject/evidence/_index.md: '   start below `2^15` and from 2000 random odd starts of'
applied to subject/evidence/_index.md: '   `x -> (3x + q)/2` for q in 1, 5, 7, 11, 13 through st'
applied to subject/evidence/_index.md: '   `1 / ln(log2 3)` that [the claim](../_index.md) print'
applied to subject/evidence/main.py: '   start below 2^15 and from 2000 random odd starts of 2'
applied to subject/evidence/main.py: '            if got is None:'
applied to subject/evidence/main.py: '            x = (3 * x + q) // 2 if x & 1 else x // 2'
applied to subject/statement.md: 'through a different and much longer published theorem.'
applied to subject/statement.md: 'distinct positive T-cycles. The statement is ineffective'
subject/evidence/main.py after the corrections compiles
old texts: 17, new texts: 17, card texts: 3, failures: 0
```

`compare_copies.py` (arguments: `report.md`, then the folder that holds the four copies; runtime well under 1 s):

```python
#!/usr/bin/env python3
"""Compare the reviewer's programs as copied with the fenced blocks of the report."""

import sys
from pathlib import Path

NAMES = ("review_blocks.py", "review_r2_sup.py", "review_cycles.py", "review_constants.py")


def main() -> int:
    report = Path(sys.argv[1]).read_text()
    here = Path(sys.argv[2])
    blocks = []
    for chunk in report.split("```python\n")[1:]:
        blocks.append(chunk.split("\n```", 1)[0] + "\n")
    print(f"python blocks in the report: {len(blocks)}")
    bad = 0
    for name, block in zip(NAMES, blocks):
        same = (here / name).read_text() == block
        bad += not same
        print(f"{name}: {'identical' if same else 'DIFFERS'}")
    return 0 if bad == 0 and len(blocks) == len(NAMES) else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output (exit status 0):

```
python blocks in the report: 4
review_blocks.py: identical
review_r2_sup.py: identical
review_cycles.py: identical
review_constants.py: identical
```
