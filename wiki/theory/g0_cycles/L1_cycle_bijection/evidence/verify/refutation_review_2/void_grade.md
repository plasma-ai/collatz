---
name: theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review_2/void_grade
title: 'Grade: refutation-charge review of L1 (cycle bijection)'
desc: |
  Earlier grade of the same review folder by a fresh-context session
  (Claude Opus 5.5), made before report.md was filed: grade VOID, no
  verdict and no tier, every report-contract part missing; the reviewer's
  two legs rerun with identical output and the assignment found complete.
  Superseded by the PASS grade beside it, made once the report was filed.
tags: []
sources: []
created: 2026-11-11T03:01:24Z
updated: 2026-11-11T03:24:20Z
---

# Grade: refutation-charge review of L1 (cycle bijection)

**Grade: VOID.**

**Verdict: none.** The review record holds no report, so it states none of
the three verdicts: refutation-failed; refuted-as-stated; proof defective,
statement unresolved.

**Tier: tier 1 is not accepted.** A void record warrants no tier and supports
no promotion. The reviewer recorded no defect, so there is nothing to record
against the statement or the proof.

Graded on 2026-11-11 (UTC). The review folder was last checked at
2026-11-11T01:38:55Z.

## Grader

The grader: a fresh-context session (Claude Opus 5.5) given only this grading
task. It is distinct from the author of L1, from the preparer who built the
assignment and extraction, and from the reviewer. It did not help build L1 or
review it, and it has no earlier context on it. It did not read earlier
reviews or grades of L1, the card's standing text, or anything under
`evidence/verify/`.

## What was graded

- **Review record.** The reviewer's folder, to be filed as
  `wiki/theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review_2/`.
  At grading it held exactly four files:
  - `cycle_bijection_check.py` and `cycle_bijection_check_output.txt`;
  - `author_harness_audit.py` and `author_harness_audit_output.txt`.

  It holds no `report.md` and no other prose. The reviewer's scratch folder is
  empty. The folder was checked at 01:27Z, 01:33Z and 01:38:55Z on
  2026-11-11. It had not changed since 01:23:12Z, when
  `author_harness_audit.py` was last edited.

- **Assignment.** The commission's assignment for this review, the
  `assignment.md` beside the review folder. It is not filed.
- **Subject.** The subject as the assignment names it, frozen on 2026-11-11
  (the files as they stood at 2026-11-11T00:19:14Z):
  - `wiki/theory/g0_cycles/L1_cycle_bijection/_index.md`: the `statement:`
    field only;
  - `wiki/theory/g0_cycles/L1_cycle_bijection/_proof.md`: whole;
  - `wiki/theory/g0_cycles/L1_cycle_bijection/evidence/_index.md`: whole,
    less the link row to `evidence/verify/`;
  - `wiki/theory/g0_cycles/L1_cycle_bijection/evidence/main.py`: whole;
  - `tools/core/harness.py`, `tools/core/maps.py`, `tools/core/dyadic.py`:
    whole, as required inputs of `main.py`.

## Ruling on the report contract

The contract's heading is "Report contract — void if any part is missing"
(`docs/verification.md`). Every part is missing:

| Contract part | In the record? |
| --- | --- |
| subject block | no |
| independence section | no |
| (a) restatement | no |
| (b) checklist verdicts | no |
| (c) weakest steps | no |
| (d) strongest attack | no |
| (e) dependencies | no |
| verdict, spelled in full | no |

The two legs are sound and rerun exactly (see Reruns), but they are not a
report. Passing code does not supply the restatement, the item-by-item
checklist verdicts, the re-derived weakest steps, the strongest attack, the
dependency reading or the verdict. The contract says that a conclusion needs
more than agreement with an author's output. "Grading and claim standing" says
that missing attacks cannot be cured by agreement with the author. The grade
is therefore VOID.

## Ruling on the independence record

The record has no independence section. It does not say how the reviewer was
separated from authorship, what it read, whether the subject stayed unchanged,
or whether any exposure occurred. That is a missing contract part in its own
right.

These are the facts the grader could check:

- **The frozen subject is unchanged.** Every extracted file still has the bytes
  and size the manifest records. Nothing was written into `subject/` or
  `runner/`, and neither holds a `__pycache__` folder.
- **The legs follow the record rules.** They name the subject by
  repository-relative path, freeze date and UTC time. They carry no commit,
  tree or blob id and no hash. They carry no home-folder path and do not depend
  on `subject/` or `runner/`. They name no person, agent, session or tool
  harness.
- **Content test.** Nothing in the legs could only have come from excluded
  material. Their attacks use only the statement, the proof, `main.py` and
  general knowledge of the 3x + k maps.

No exposure is shown, so no materiality ruling is needed for the legs. This
does not cure the missing section.

## Assignment check

The assignment contains every item that a tier-1 assignment needs, and it
respects the exclusions:

1. **Refutation charge.** Present, with the three verdicts spelled in full.
2. **Statement, convention and consumed rows.** The statement equals lines
   13-32 of the card at the pinned revision byte for byte. Those lines are
   the whole `statement:` field. The convention is given. The consumed-row
   list ("None") is correct. Neither the statement nor the proof cites
   another claim or a library result. The only claim id and wikilinks in the
   extraction point to L1's own pages.
3. **Exact subject.** The extraction matches the cut. Each whole file is
   byte-identical to the pinned revision. The card extraction is exactly its
   `statement:` field. The evidence index is the pinned file less lines 19-25,
   which are one link row to `evidence/verify/` and a blank line. The
   extraction holds no standing, tier or review text. In the repository, the
   `tools` package resolves the four imported names to `tools/core/harness.py`
   and `tools/core/maps.py` alone, so the preparer's shim exposes the same
   functions.
4. **Contract and checklist.** All eleven verbatim blocks equal the cited
   lines of `docs/verification.md`, `docs/anatomy.md` and
   `docs/approach_vetting.md` at the pinned revision. The report contract and
   the audit checklist are quoted whole, with the Collatz-specific checklist
   item.
5. **Durable home and preservation instructions.** Present.
6. **Dependency standing at filing.** Present.
7. **Batch and second-cycle items.** Correctly marked not applicable.

The assignment supplies no author plans, narrative, advocacy, sibling verdicts
or unrelated approach material.

There is one observation, and it is immaterial. The filing name
`refutation_review_2` and the manifest's note that the removed index row
"recounts an earlier review" tell the reviewer that an earlier review exists.
Neither gives that review's content, attacks or verdict, and nothing in the
record follows from it. Future assignments could name the durable home
without an ordinal.

## Dependency reading

L1 consumes no claim as a premise (assignment section 2c, confirmed above).
The live ledger, `wiki/standing.md` on the default branch, was fetched and read
for its header only at 2026-11-11T01:35:59Z. No row needed reading, and L1's
own row was not read. Part (e) would hold vacuously. This does not change the
grade.

## Reruns

Every program ran at nice 10 inside the grade folder. The author's program
ran with the preparer's shim on `PYTHONPATH`. The reviewer's legs ran from
byte-identical copies.

| Program | Result | Agreement |
| --- | --- | --- |
| `main.py --quick` (author) | 23 checks pass, exit 0, 0.12 s | the "< 1 s" runtime note holds |
| `main.py` full (author) | 23 checks pass, exit 0, 0.49 s | the "< 1 s" runtime note holds |
| `cycle_bijection_check.py` (reviewer) | 39 checks pass, exit 0, 7.9 s | output identical to the record; "about 8 s" holds |
| `author_harness_audit.py` (reviewer) | 10 checks pass, exit 0, 31 s | output identical to the record; "about 35 s" holds |
| `enumerator_coverage_check.py` (grader) | 2,097,151 shortcut vectors to depth 20 and 514,227 charter vectors to depth 25, the exact totals | supports the leg's completeness claim |

The reviewer's audit script was edited after its captured output was written.
The rerun of its final bytes reproduces that output exactly, so the capture
matches the filed code.

## Grader's tests of the attacks and weakest steps

There is no report, so it states no attacks or weakest steps to test. Instead,
the grader tested the attacks that the legs carry and the proof's three
weakest steps. These results cannot rescue a void record. They show what a
valid review will have to meet. **Do not give this section to a blind
reviewer.**

### Weakest steps, re-derived

1. **Step (1): T cyclically permutes Phi(G).** Let G be a C-cycle in orbit
   order. Each element of G has exactly one C-preimage in G. D is the set of
   C-images of the odd elements, so D lies in G, is all even, and has w
   elements. Suppose x is even and x/2 were in D. Then x/2 would have two
   preimages in G: x and an odd u. Now suppose x is odd. Its successor 3x + 1
   is in D. The element after that is (3x + 1)/2 = T(x). If T(x) were in D, it
   would have the two preimages 3x + 1 and an odd u. So D is exactly the set
   of successors of odd elements, and no two consecutive elements both lie in
   D. Each survivor's T-image is therefore the next survivor in C-order: one
   C-step for an even survivor, two for an odd one. One trip round G visits
   every survivor once. So T is a single cycle of length p - w on G \ D. G
   has an odd element, since otherwise x_0 = x_0 / 2^p with x_0 nonzero.
2. **Step (2): E misses H, and C walks H with detours.** Let H be a T-cycle.
   Suppose 3u + 1 were in H for some odd u in H. Then T(3u + 1) = T(u) with
   3u + 1 different from u, so T would not be injective on H. So E and H are
   disjoint. E has w' elements because u -> 3u + 1 is injective. From an even
   y, the C-walk goes to T(y). From an odd y, it goes to 3y + 1 and then to
   T(y). So it follows H's T-order with one inserted element after each odd
   one. The walk's p' + w' elements are distinct, so C is one cycle on
   H union E.
3. **Step (4): consequences and the parenthetical.** Phi({1, 4, 2}) =
   {1, 2}. So the bijection, restricted to the nontrivial cycles, is still a
   bijection, and it preserves the set of odd elements. That carries both "no
   nontrivial cycles" and "every nontrivial cycle has at least B odd
   elements". The parenthetical is a "need not" hedge. Corresponding lengths
   differ by w >= 1, so the correspondence does not carry a length threshold.
   For the maps x/2, 5x + 1 on the positive integers, a length threshold of 8
   holds for every other C-cycle and fails for their T-partners. For the real
   maps on Z+, no such failure can be exhibited while no nontrivial cycle is
   known, and the parenthetical asserts none.

### The grader's leg

`grade_check.py` passes all 21 checks. It checks the proof's intermediate
assertions in C-orbit order on every cycle it meets. It also checks, start by
start, that the T-cycle reached from a start is Phi of the C-cycle reached
from that start. Neither the author's program nor the reviewer's legs use
either route. The leg covers the maps x/2 and m x + b for 13 odd pairs (m, b),
including m = 1, 5 and 7, which lie outside the reviewer's 3x + k family.

- **Proof steps.** Steps (1)-(3) hold on every cycle met. Per start, the
  T-cycle reached equals Phi of the C-cycle reached for every start that
  closes. For L1 itself, that is all 40,000 starts in [-20000, 20000] \ {0}.
  Starts that do not close within the caps are counted and printed, not
  hidden.
- **Negative control.** On the forward-closed non-cycle
  {3, 10, 5, 16, 8, 4, 2, 1}, the step-(1) checker fails, and T(8) = 4 leaves
  Phi of the set. So the proof's single fact, unique preimages inside a cycle,
  is load-bearing, and the checker can fail.
- **Mutants.** Three wrong versions of D or E are all caught.

### The reviewer's attacks, assessed

- **Complete period-bounded census over the 3x + k family**
  (`cycle_bijection_check.py`). This is a valid attack, structurally
  different from the author's sweep. The census is complete to its period
  bounds, which `enumerator_coverage_check.py` confirms. As the leg says, it
  is finite.
- **Harness audit** (`author_harness_audit.py`). This is valid. Seven mutants
  are killed, one of them by non-termination. A budget of 20 steps survives,
  and the real budget has headroom: no start needs more than 187 shortcut or
  297 charter steps. Its findings concern the harness's coverage, not the
  claim.
- **Loose reading of "cyclic permutation."** This is correct. The statement
  uses the strict reading. On Z+ the two readings agree, because neither map
  has a fixed point there.
- **One check that cannot fail.** Check 4's k = 5 "different lengths" test
  could fail only on a cycle with no odd element, and step (1) excludes that
  for nonzero cycles. It illustrates the parenthetical but cannot fail.

### Observations for the next grader and the integrator

These observations carry no verdict.

1. **Remark 1.** It says "a C-cycle of length p with w odd elements is a
   T-cycle of length p - w". Read literally, this is false for every C-cycle:
   T is not injective on a C-cycle, since T(3u + 1) = T(u). For example,
   {1, 4, 2} is not a T-cycle (check 5 of `grade_check.py`). The statement
   says "corresponds to", which is true. The remark is not load-bearing. A
   valid review should rule on it. A fix would sit in the proof page, outside
   the `statement:` field.
2. **Uncapped cycle tracer.** `t_cycle_from` in `main.py` has no step cap.
   With a wrong map it loops instead of failing, as the reviewer's audit
   shows. It never gives a false green, but it should fail loudly.
3. **Silent skips in the sweep.** The sweep in `main.py` skips starts that do
   not close within its budget, and it does not report how many it skipped.
   At the real budget no start is skipped, so the stated checks hold.

## Filing notes for the integrator

- **The reviewed text is not yet on the default branch.** At grading, the
  pinned revision is one unmerged commit ahead of the head of the default branch.
  On the default branch, the `statement:` field and `_proof.md` differ from the
  frozen text. `main.py` and the three `tools/core` modules are the same. Any
  record about this subject needs that commit landed first, or a snapshot of
  the frozen text under `evidence/assets/`, named by path.
- **A filed void record must say so.** If this record is filed, its index
  page should state that the record is void, why, and that it warrants no
  tier.

## What a tier now needs

A valid review. The assignment needs no repair. There are two options:

- the same reviewer writes `report.md` from its own isolated context, but only
  if nothing from this grade or any other review has reached that context;
- a fresh reviewer starts again from the same assignment, in a fresh folder,
  without this record's legs.

Either way, the new report needs a fresh grade.

## Files in this folder

Run each program with Python 3 and the standard library only. Programs that
read the repository use `git show` alone.

- `grade.md`: this grade.
- `grade_check.py` and `grade_check_output.txt`: the grader's leg. Rerun:
  `python3 grade_check.py`. Exit 0 iff all checks pass; about 2 s.
- `assignment_checks/quote_check.py` and its output: the verbatim blocks and
  the completeness of the quoted sections. Rerun:
  `python3 quote_check.py <assignment.md> <repo> <pinned revision>`.
- `assignment_checks/extraction_check.py` and its output: the extraction
  against the pinned revision and the manifest. It prints no excluded text.
  Rerun: `python3 extraction_check.py <repo> <pinned revision> <L1 folder>`.
- `assignment_checks/main_drift_check.py` and its output: the frozen subject
  against the default branch. It prints only same or changed. Rerun:
  `python3 main_drift_check.py <repo> <default branch> <L1 folder>`.
- `reruns/`: byte-identical copies of the reviewer's two legs, with their
  rerun outputs; the author's `main.py` rerun output; and
  `enumerator_coverage_check.py` with its output. Rerun:
  `python3 enumerator_coverage_check.py cycle_bijection_check.py`.
