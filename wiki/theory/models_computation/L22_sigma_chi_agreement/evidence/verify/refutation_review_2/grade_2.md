---
name: theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review_2/grade_2
title: L22 grade of the filed second-cycle report
desc: |
  Second grade of the L22 refutation-charge review by a separately spawned
  fresh-context grader (Claude Opus 5.5): filed report confirmed verbatim,
  assignment and independence checked, author evidence, reviewer leg and
  a grader lift leg rerun, load-bearing steps re-derived; grade PASS on
  verdict refutation-failed, tier 1 asserted for the statement as frozen
  on 2026-10-07.
tags: []
sources: []
created: 2026-10-07T20:36:09Z
updated: 2026-10-07T20:36:09Z
---

# L22 grade of the filed second-cycle report

***

- **Grader:** separately spawned fresh-context session, Claude Opus 5.5; not
  the author of L22, L20 or L21, not a collaborator on them, not the
  reviewer, and not the first grader of this cycle; given only this grading
  assignment.
- **Report graded:**
  `wiki/theory/models_computation/L22_sigma_chi_agreement/evidence/verify/refutation_review_2/report.md`
  (front matter dated 2026-10-07T20:25:00Z), with the reviewer's retained leg
  `whole_number_route.py` in the same folder.
- **Filing facts:** the reviewer could not write `report.md` because the tool
  harness blocked report-file writes from its session, so it returned the
  report's full text, wrapped in a one-line filing note and begin and end
  markers. The commissioner filed that text as `report.md` on 2026-10-07 at
  20:31Z, after the first grade of this cycle (`grade.md`, 20:30:26Z) had
  graded the cycle VOID because no report was filed. I compared the filed
  file with the returned text, which the commissioner keeps outside the
  repository: the 18,647 bytes between the markers are byte-identical to
  `report.md`. The only differences are the filing note and the two marker
  lines, which are not report content.
- **Subject:** L22 as frozen on 2026-10-07: the `statement:` field of
  `wiki/theory/models_computation/L22_sigma_chi_agreement/_index.md`,
  `wiki/theory/models_computation/L22_sigma_chi_agreement/_proof.md`, the
  evidence program
  `wiki/theory/models_computation/L22_sigma_chi_agreement/evidence/main.py`
  (its `_index.md` and `evidence/verify/` excluded), the statement fields of
  L20 and L21 and their `wiki/standing.md` rows, and no library sources;
  carried in the commissioner's extraction `tmp/review_L22/subject.md`
  (ignored scratch, not a durable citation).
- **Review kind:** refutation-charge whole-claim review seeking tier 1, a
  fresh blind cycle on a repaired statement. No Lean declaration is in
  question.

## Grade: PASS

## Tier asserted: 1

For the statement of L22 as frozen on 2026-10-07: for every n > 1 with
chi(n) <= 30, sigma(n) = chi(n), with the statement's count, level, margin,
tight-point and context sentences. The reviewer's verdict is
**refutation-failed**. The report meets every part of the contract in
`docs/verification.md` "Report contract — void if any part is missing", its
independence record holds, and the dependencies stand at tier 1 at filing.

## 1. Ruling on the late filing

A report written during the blind cycle and filed verbatim afterwards meets
the contract. The contract governs what the report contains and records,
not who performs the file write. The facts that bear on this:

- **The text is the reviewer's.** The filed bytes equal the returned body
  exactly. The commissioner added nothing and changed nothing. Copying text
  into the durable home is a mechanical act and contributes no review
  content.
- **The text was fixed before the first grade.** The report is dated
  2026-10-07T20:25:00Z, and its leg `whole_number_route.py` was written at
  20:23Z. The first grade was written at 20:30:26Z and found the folder held
  only the stub index and that leg. The report mentions neither the first
  grade nor `grader_check.py`.
- **Content test against the first grade.** Nothing in the report could
  only have come from the first grade. The report's three findings (the
  author's mutation leg has no failing input, the clauses cited from L20's
  proof page, and the wording "to every member") are absent from the first
  grade. The figures both share, such as the non-monotone minima at levels
  26 and 27, are direct outputs of the reviewer's own leg.
- **The first grade's condition 2 is met.** It required a fresh grade by a
  grader distinct from author and reviewer if the report were filed later,
  with a fresh blind reviewer only if the reviewer's context could not be
  accounted for. The report's independence section accounts for it, and
  this is that fresh grade. The first grade stays as filed. It graded the
  folder as it then stood and does not carry over to this report.

## 2. Contract check

| Contract part | Present | Note |
| --- | --- | --- |
| Subject block | Yes | Role, model, frozen paths and date, scope and convention, the leg's path and rerun lines. |
| Independence section | Yes | Separation, material read and not read, the frozen subject unchanged, no exposure. |
| (a) Restatement | Yes | Own words, all quantifiers, chi undefined allowed, bound 30 explicit, each consequence sentence listed. |
| (b) Checklist verdicts | Yes | All seven canonical modes, all twelve named patterns, the Collatz 2-adic item, and both disciplines. Inapplicable items are marked. |
| (c) Weakest steps | Yes | Three, re-derived: the affine form and descent equivalence, sigma >= chi with class completeness, and the cycle context sentence. |
| (d) Strongest attack | Yes | A whole-number counterexample search over [1, 2^30] by a different primitive, with why it would catch the bug classes. |
| (e) Dependencies | Yes | L20 and L21 derived from the frozen bytes, the standing reading dated 2026-10-07, both at tier 1. |
| Verdict in full | Yes | refutation-failed. |
| Retained code | Yes | `whole_number_route.py`, exact integers, rerun lines, exit status. |

The report also attacks every consequence sentence separately. It reruns the
author's stated lines verbatim and records three findings. None of them is a
counterexample or a gap in a load-bearing step. I checked each:

- **Finding 1 (the mutation leg has no failing input) is correct.** At levels
  1 to 10 the shifted terms are 0, 0, -96, -128, -5,760, -3,072 and
  -218,112. Multiplying every minimum at levels >= 2 by 1,000 still passes
  the leg. The main audit and two other routes check the margins directly,
  so the claim does not rest on this leg.
- **Finding 2 (premise clauses taken from L20's proof page) leaves no gap.**
  The clauses are elementary and re-derived in the report's (c) and in my
  section 5.
- **Finding 3 ("propagates it to every member") is harmless.** The next
  sentence carves out n = 1, and the THEOREM quantifies over n > 1. Any
  rewording would change the `statement:` field and need a fresh review.

## 3. Assignment and independence check

- **Assignment against the exclusions.** The assignment carries the refutation
  charge. It gives the exact statement with its in-statement convention
  (`[map: shortcut T]`) and the consumed rows L20 and L21. It names the
  frozen subject by path and date, the whole contract, the durable home and
  the dependency check at filing. It states that this is a single claim and
  a fresh blind cycle on a repaired statement. A repaired `statement:` field
  is a new frozen subject, so this is a first cycle for it, and no prior
  attacks were owed. The assignment excludes the card's Standing, Status,
  History and Roadmap text, its tier, the evidence index and every earlier
  review. I found no excluded material in it.
- **Extraction against the tree.** As of 2026-10-07, the extraction's
  statement field equals the card's `statement:` field (whitespace
  normalized). Its proof section equals the body of `_proof.md`
  byte for byte (3,423 characters). It carries the L20 and L21 statement
  fields and standing rows and nothing from the card's standing text.
- **Premise list.** I re-derived the list from the frozen bytes. The
  statement cites no claim. The proof consumes L20 (its proof page, steps 0
  to 2: the affine prefix form with rho >= 0, the Terras correspondence and
  the threshold form n d_p > rho_p) and L21 (ii) (the Beatty dip levels). The
  evidence cites L21 for the survivor dynamic program. The commissioner's
  list L20, L21 is complete.
- **Reviewer independence.** The report records a fresh session with no part
  in the subject. It lists what was read: the extraction, the contract
  pages, the evidence program and the two `tools` modules it imports, and
  the L20 and L21 rows of `wiki/standing.md` and `wiki/lemmas.md`. It lists
  what was not read: the L22 card, the evidence index, earlier L22 reviews,
  and the premises' pages and reviews. It records no broad search and no
  excluded communication. The reviewer also read the front matter and
  headings of an unrelated claim's report (L1) for format only. That report
  carries nothing about L22, L20 or L21, and by the content test nothing in
  the report could only have come from it. I rule this immaterial.

## 4. Reruns

All were run from the worktree's repository root on 2026-10-07, and each
exited 0.

- **Author evidence, quick.** `evidence/main.py --quick` ran 10 checks
  (`ALL CHECKS PASS`) in 0.2 s.
- **Author evidence, full.** 12 checks, `ALL CHECKS PASS`, in 5.7 s of CPU.
  The checks include the 1,166,059 classes with zero violations, the DP
  identity, the 19 Beatty levels, the margin anchors at j = 1, 2, 18 and 29,
  the unique tight point (2, 1 mod 4), the scan sigma = chi for
  1 < n <= 2^20, and both mutation legs. The stated runtimes hold.
- **Reviewer leg, quick.** `whole_number_route.py --quick` (J = 20) printed
  `ALL CHECKS PASS`.
- **Reviewer leg, full.** J = 30 ran in 36 s and printed `ALL CHECKS PASS`.
  Every per-level count, the total, the 19 levels and every per-level
  minimum margin match the report's attack 2 and attack 3 lists exactly.
  The only non-descending n in [1, 2^30] is n = 1, with margin 0. The count
  #{n : chi(n) > 20} equals 27,328 * 2^10.
- **First grader's leg.** `grader_check.py` (levels <= 22) printed
  `ALL CHECKS PASS`.
- **Grader lift leg (new).** `grader_2_lift.py`, retained in this folder,
  printed `ALL CHECKS PASS` in about 13 s.
  - Route: a breadth-first lift of survivor residues to level 30 in plain
    Python integers. Each survivor is carried as (r, T^j(r), a), and the
    upper lift uses T^j(r + 2^j) = T^j(r) + 3^a. It uses no rho, no
    depth-first stack and no numpy.
  - Each first-dip class is audited by literal iteration of T from its
    least member exceeding 1.
  - It reproduces every count and minimum margin above, using exact
    integers at levels 23 to 29, where the reviewer's leg relies on its
    int64 headroom argument.
  - It also finds 12,771,274 survivors past level 30.
  - Two planted controls make it fail: auditing at the literal least member
    fails at (2, 1), and a wrong upper-lift shift fails at (1, 1).
- **Figures in the report.** A survivor DP gives 13,937,332 nodes expanded at
  depths 0 to 29 and N3(20) = 27,328. The bit lengths of 3^a for a = 0..18
  are the 19 stated levels, and 3^19 has 31 bits. All match the report.

## 5. Re-derivations

- **Affine form.** Induction on j gives T^j(n) = (3^{a_j} n + rho_j)/2^j.
  Here rho_0 = 0, an even step leaves rho unchanged, and an odd step sends
  rho to 3 rho + 2^j. So rho_j >= 0, and rho_j depends only on the parity
  word.
- **Parity words and residues.** The residues r and r + 2^j share their
  first j parities, and their T^j values differ by 3^{a_j}, which is odd. So
  length-j parity words correspond one to one with residues mod 2^j.
- **Step 1 (sigma >= chi).** If chi(n) = j, then 3^{a_i} > 2^i for
  1 <= i < j, since equality is impossible for i >= 1. So T^i(n) > n, and
  sigma(n) >= chi(n).
- **Step 2 (descent at the dip).** On a class first dipping at j,
  T^j(n) < n holds iff n d_p > rho_p, where d_p = 2^j - 3^{a_p} > 0. The
  margin n d_p - rho_p = 2^j (n - T^j(n)) strictly increases along the
  class.
- **Step 4 (from classes to integers).** An n > 1 with chi(n) = j <= 30 lies
  in exactly one audited class. It is at least that class's least member
  exceeding 1. So T^j(n) < n and sigma(n) = chi(n).
- **Coverage of the computation.** Every such least member lies in
  [2, 2^j + 1], since residue 1 dips only at level 2, with n_min = 5. Both
  the reviewer's scan and my lift test each of them directly.
- **The tight point.** The literal least member differs from the least
  member exceeding 1 only for residue 1, which is the class 1 mod 4 at
  level 2. There d = 1 and rho = 1, so the margin at n = 1 is exactly 0.
  Since every other margin is positive, n = 1 is the unique tight point.
- **Context sentences.** Suppose a nontrivial positive cycle has least
  element m > 1, length L and a >= 1 odd steps. Then
  2^L m = 3^a m + rho_L with rho_L > 0. So 3^a < 2^L, and chi(m) <= L is
  finite, while sigma(m) is undefined. The full conjecture therefore rules
  out such cycles. A divergent orbit gives no such contradiction, which fits
  "not known to imply convergence". The full conjecture remains open.

I found no defect in the statement or the proof.

## 6. Dependency standing

As of 2026-10-07, `wiki/standing.md` reads
`| L20 | dk exactly regular | models_computation | proved | 1 |  |` and
`| L21 | fixed level obstruction | models_computation | proved | 1 |  |`.
Both premises stand at tier 1, and neither row in `wiki/standing.md` or
`wiki/lemmas.md` carries a stale mark. Part (e) is met at filing. The facts
the proof takes from the premises are elementary and are re-derived in the
report and in section 5. So this acceptance carries no condition on the
premises' tiers.

## 7. Conditions

1. **Scope of the tier.** Tier 1 holds for the `statement:` field as frozen
   on 2026-10-07. Any change to that field makes a new frozen subject, for
   which this record warrants no tier.
2. **Record index.** The record folder's `_index.md` must describe every file
   in it before the record is filed: `report.md`, `whole_number_route.py`,
   `grade.md`, `grader_check.py`, `grade_2.md` and `grader_2_lift.py`. It
   must state the filing facts above: the report was written in the blind
   cycle, returned as text, and filed verbatim on 2026-10-07 at 20:31Z after
   the first grade. It must also state that the first grade's VOID covers
   the folder as it stood before filing, and that this grade is the
   acceptance.
3. **Citations.** The card's tier 1 cites this grade, not `grade.md`, and
   names the reviewer and this grader by role and model. The parent
   `evidence/verify/_index.md` must be reconciled, because its closing
   sentence describes a single record.

The reviewer's findings 1 and 3 are not conditions. Finding 1 suggests
better evidence for the author as new work. Finding 3 would change the
`statement:` field.

## Grader independence facts

**Read:**

- the assignment;
- `docs/verification.md` in full and `docs/anatomy.md` "Tiers";
- `tmp/review_L22/subject.md`;
- the L22 card's `statement:` field and `_proof.md`, to compare with the
  extraction;
- `evidence/main.py`;
- this folder's `report.md`, `grade.md`, `_index.md`, `grader_check.py` and
  `whole_number_route.py`;
- the parent `evidence/verify/_index.md`;
- the reviewer's returned text, for the byte comparison;
- the L20, L21 and L22 rows of `wiki/standing.md` and the L20 and L21 rows
  of `wiki/lemmas.md`;
- the premises' front-matter status and tier lines.

**Not read:** the first cycle's record folder beyond its file names, and
the L22 card's standing and history text.

**Wrote:** only `grade_2.md` and `grader_2_lift.py` in this folder.

**Messages and delegation:** received no messages; delegated nothing.
