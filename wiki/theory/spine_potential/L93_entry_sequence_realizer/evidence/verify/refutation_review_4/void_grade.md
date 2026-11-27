---
name: theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_4/void_grade
title: 'L93 Grade: Refutation-Charge Whole-Claim Review'
desc: |
  Earlier VOID grade of the same review record, made before report.md was
  filed, by a fresh-context session (Claude Opus 5.5): the record then
  held three programs and their outputs but no report, so every contract
  part was missing; no verdict warranted and no tier asserted; the
  assignment passed, and the grader's own checks found no counterexample
  (its programs not filed).
tags: []
sources: []
created: 2026-11-11T02:59:51Z
updated: 2026-11-11T02:59:51Z
---

# L93 Grade: Refutation-Charge Whole-Claim Review

**Grade: VOID. Verdict: none filed.** The review record holds no report. It
has three programs and their printed outputs, but no subject block, no
independence section, none of parts (a) to (e) and no verdict. The report
contract in `docs/verification.md` is "void if any part is missing", and every
part is missing. This grade asserts no tier and is not a tier-1 acceptance.
The record warrants no verdict on the frozen statement: it is neither
refutation-failed, nor refuted-as-stated, nor proof defective; statement
unresolved. A tier needs a new, valid review (section 8).

## 1. Grader and what was read

- **Role and independence.** The grader is a fresh-context session (Claude
  Opus 5.5). It is distinct from the claim's author, the preparer and the
  reviewer, and it was given only its own task. It exchanged nothing with
  any of them.
- **Graded record.** The reviewer's durable home for this review,
  `review/` in the commissioning folder (not filed), to be filed as
  `wiki/theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_4/`.
  It holds `independent_check.py`, `negative_controls.py`,
  `author_mutation_probe.py` and one `.out` file for each. It holds no
  `report.md` and no other Markdown file. The record's last write was
  2026-11-11T01:30:20Z. The grader confirmed the absence on 2026-11-11 at
  01:32Z, at 01:41Z and again after a further 15-minute watch that ended at
  01:56:40Z (section 7).
- **Subject.** The frozen extraction the assignment names, at these
  repository paths, frozen at 2026-11-11T00:49:26Z (UTC):
  `wiki/theory/spine_potential/L93_entry_sequence_realizer/_index.md`
  (excerpt), `.../_proof.md`, `.../evidence/_index.md` (excerpt),
  `.../evidence/main.py`, `tools/core/harness.py`, the `statement:` excerpts
  of `wiki/theory/spine_potential/L26_schema_v1_reduction/_index.md`,
  `wiki/theory/spine_potential/L37_vt_transition_structure/_index.md` and
  `wiki/theory/spine_potential/L62_t_gauge_capstone/_index.md`, and the
  premise rows of `wiki/standing.md`.
- **Contract.** `docs/verification.md`, `docs/anatomy.md` and (to check
  Appendix D) `docs/approach_vetting.md`, read with `git show` at the
  pinned revision. The live premise rows of `wiki/standing.md` were read on
  the default branch at 2026-11-11T01:41:14Z.
- **Not read.** Earlier reviews or grades of L93, the card's Standing,
  Status, History and Roadmap text, L93's own ledger row, and the contents
  of the reviewer's `review_scratch/` (its file names were listed, nothing
  more). The preparer's `prep/` scripts were read to understand the
  extraction. They carry no claim content.

## 2. The assignment

The assignment passes. It meets every item of "Independence and the
assignment" and the exclusions.

- **Items 1 to 7.** Section 1 states the refutation charge and gives the
  three verdicts verbatim. Section 2 gives the statement, the convention
  and a ledger list derived from the frozen bytes. Section 3 names the
  subject by path, revision and freeze time, with the cut rule. Appendices
  A and B hold the full report contract and checklist, with the
  Collatz-specific item. Section 5 gives the durable home and the
  preservation rules. Section 6 gives the live-standing commands. Section 7
  correctly says item 7 does not apply.
- **Extraction fidelity.** `assignment_audit.py` re-cuts every manifest row
  from `git show` at the pinned revision with its own parser, not the
  preparer's. Every extracted file equals its cut byte for byte and is
  unchanged since extraction. The card excerpt's three ranges sit on whole
  front-matter keys and whole paragraphs. The body is exactly the
  Conventions, infinite-boundary and Scope paragraphs. The audit printed no
  excluded card text.
- **Verbatim blocks.** The report contract, the checklist and Collatz
  item, the assignment rule, the exclusions, the three-verdict paragraphs,
  the evidence contract and the computations rule all occur verbatim, after
  joining wrapped lines, in the docs at the pinned revision.
- **Ledger list.** The frozen card, proof, evidence index and evidence
  program cite exactly L26, L37 and L62 (besides L93 itself), as section 2
  says.
- **Exclusions.** The assignment carries no author plans, narrative,
  advocacy, sibling verdicts or earlier-review content. One observation,
  not a defect: it names the repair branch and the home
  `refutation_review_4`. Together these reveal that earlier reviews exist
  and that the subject sits on a repair branch. Neither carries a verdict
  or any mathematical content, and the rule requires naming the home and,
  for a private commission, the revision. Future assignments could omit the
  branch name.

## 3. The report contract and the independence record

| Contract part | Present in the record |
| --- | --- |
| Subject block (role, independence facts, paths and freeze date, claim scope and convention, reasoning, code location and rerun) | No. Program docstrings give rerun lines, but no subject block exists. |
| Independence section | No. Nothing records what was read, whether the subject stayed unchanged, or whether any exposure occurred. |
| (a) Restatement | No |
| (b) Checklist verdicts, item by item | No |
| (c) Weakest steps re-derived | No |
| (d) Strongest attack | No. The programs contain attacks, but no part explains which was strongest or why it failed. |
| (e) Dependencies, with the frozen and live readings | No |
| Verdict written in full | No |

Programs cannot stand in for the report. The contract requires
"independent mathematical attacks and reasoning", and a "scratch-only" or
code-only record does not meet it. Without the independence section, the
review cannot be shown to qualify as independent. The programs cite only
subject material, and nothing in them suggests exposure, but the contract
needs the record, not an inference from its absence.

The grade is therefore **VOID**.

## 4. Reruns

All reruns ran at nice 10 inside the grader's folder.

- **Reviewer programs.** Byte-identical copies sit in `rerun_review/`.
  `independent_check.py` gives 34 of 34 checks pass, exit 0.
  `negative_controls.py` gives 4 of 4 controls caught, exit 0.
  `author_mutation_probe.py` (with this folder's `rerun_review/work/` as its
  work directory) gives all probes as expected, exit 0. Each output equals
  the reviewer's `.out` file exactly. These programs are standard library
  only, exact, deterministic, and exit nonzero on failure.
- **Author evidence.** `main.py` was run against the extraction through the
  assignment's two-line stand-in for the `tools` package, built in
  `author_rerun/shim/`. The `--quick` run, the full run and the full run
  under `python -O` each give 19 of 19 checks pass, exit 0. The `-O` output
  equals the full output. Outputs are in `author_rerun/`.

## 5. The grader's own tests of the attacks and weakest steps

The grader tested the claim independently so that the next review's
assignment can be judged sound. These tests do not replace a report, and
they carry no verdict. `grader_checks.py` gives 20 of 20 checks pass, exit 0
(`grader_checks.out`). Its routes differ from both the author's and the
reviewer's: a residue sweep with a lift test for (V1), all pairs in a
window for (V3), non-integral 2-adic rationals for (V4), and single-bit
2-adic lifting plus a full scan for realizer members.

**Weakest steps, re-derived.**

1. *(V1) induction step.* On the exact-u' class C mod 2^{e'+1}, the map
   n -> n_{L-1} = (a^{L-1} n + rho)/2^{e'} takes the 2^{u_L} subclasses of
   C mod 2^{e'+u_L+1} to the 2^{u_L} odd classes mod 2^{u_L+1}. Two
   subclasses differing by t 2^{e'+1+s} (t odd, s < u_L) have images
   differing by t a^{L-1} 2^{1+s}, which is nonzero mod 2^{u_L+1}. So the
   map is a bijection. The condition a n_{L-1} + b = 2^{u_L}
   (mod 2^{u_L+1}) fixes one odd class, since a is a unit. Exactly one
   subclass survives. The affine form is derived inline, so L26 is not
   consumed. Checked: leg A, 1,728 (map, word) cases on 15 maps, including
   |a| = 1 and maps with a | b.
2. *ENTRY through (V1) at the 2-adic point x_W.* x_W is an odd 2-adic
   unit whose exact word is V repeated. The (V1) induction uses only
   congruences, so it holds verbatim on odd 2-adic integers, and (V4)
   follows from it block by block. x_{p_i} and x_W both realize V^{m_i},
   so they agree mod 2^{m_i sigma + 1}. Checked: leg C on non-integral
   rationals, and leg D on 385 schedules and 1,155 members over 9 maps
   (a < 0 and |a| = 9, 11 included).
3. *Interior and exit exactness.* At an interior entry and at each exit,
   the orbit's next letter is c = v_1 + 1 and x_W's is v_1. (V3) then gives
   exactly m_i sigma + v_1 and exactly v_1. Checked: leg B (195,840 pairs,
   including steps of infinite valuation) and leg D.

**The four issues the reviewer's programs flag, and what they warrant.**

- *The proof's "p_i < q_i" is false when d_1 = 0.* Then m_1 = 0 and
  p_1 = q_1. No statement clause uses the strict order. At that block,
  entry 1 and exit 1 are the same value v_1, which agrees with both exact
  clauses (leg D, 252 members). This is a slip in proof text outside the
  `statement:` field; the correct text is "p_i <= q_i < p_{i+1} = q_i + 1,
  with p_i = q_i only when d_1 = 0". It is not a gap in the proof.
- *Syr_{a,b} is undefined at the odd integer -b/a when a divides b.* Every
  member of an exact class has finite valuations throughout its word, so
  (V1) to (V4) and every realizer clause are untouched. The positivity
  clause (a > 0, a + b > 0) excludes the point. This is a gap in the
  convention's wording, not a false clause.
- *The rationale in `main.py` for mutation (b), "which never breaks the
  match", is false* for any non-constant V. On the demo V = (1, 2), the
  exit depth is 2 (leg H). The check itself is valid. This is an error in
  the evidence description.
- *A strong reading of "INTEGRALITY ... linked to divergence".* Take the
  generalized schedule whose gap word is V on Syr_{3,-1} with V = (1, 2).
  Its limit is x_W = 5, a positive integer on a cycle (leg F). So an
  integer limit does not imply divergence for every generalized schedule.
  The card's own scope text claims only "an orbit with unbounded re-entry
  depth", which holds. With the stage-1 connector c, the interior entry
  depths are finite and strictly increase. An integer limit there has
  pairwise distinct entry values, and so an unbounded orbit (leg F). This
  is a wording risk for the next reviewer to rule on, not a counterexample
  to the claim as its scope text fixes it.

**Other attacks.**

- Leg E gives a landing witness for "finite unless x_{p_N} = x_W": on
  Syr_{3,-1}, V = (1, 2), d = (0, 4), n_0 = 7 lands on x_W = 5 at block
  p_2 = 1. All clauses hold there.
- The Conventions side clause ("expanding words exist inside every residue
  class") follows from (V1) alone. Take the class's own word u until
  e(u) >= k - 1, then append letters 1 until a^P > 2^sigma. Leg G checks
  this for k <= 9. L62 is not consumed.
- Two controls in leg I confirm the legs can fail: the realizer leg fails
  with connector c = v_1, and the (V3) leg fails with e + max(A, B).

**Dependencies (what part (e) would find).** No ledger row is consumed. The
L26 affine form is re-derived inline (step 1). The L37 text is context:
the freedom of raw valuations is (V1) itself. The L62 sentence is
existence context, provable from (V1). The rows at the pinned revision and
the live rows on the default branch (read 2026-11-11T01:41:14Z) are identical:
L26 proved, tier 1; L37 proved, tier 0; L62 proved, tier 0; no stale mark.

The grader found no counterexample and no load-bearing gap. That finding
is the grader's own and confers nothing. Only a valid report graded PASS
can warrant tier 1.

## 6. Checklist item "Verifier quotations are claims"

This item is a grader's or integrator's check. The grader's task excludes
the card's standing text, so the grader did not perform it. The integrator
checks that no card sentence describes this record as a review with a
verdict. This record has no ruling to quote.

## 7. Grader's procedural disclosures

- At the start, the grader saved copies of `docs/verification.md` and
  `docs/anatomy.md` at the pinned revision to a scratch folder outside the
  repository, outside its assigned folder. It deleted them within a minute,
  unused, and read the docs directly from `git show` from then on. The copies held only the
  contract docs. The grade does not depend on them.
- The grader watched for `review/report.md` for 15 minutes after its own
  work, at a 5-second poll, until 2026-11-11T01:56:40Z. None appeared.

## 8. What happens next

- **The record warrants no verdict and no tier.** File it, if at all, only
  with this VOID grade. No card sentence may cite it as a ruling.
- **A tier needs a new review.** The assignment passes and may be reused,
  but with a fresh-context reviewer and a new, empty durable home and
  scratch folder. The current text lets the reviewer read "your own
  `review/` and `review_scratch/`", so reusing these folders would expose
  the void attempt's code. Do not give the new reviewer this grade, the
  void record's programs or the issues in section 5. They are
  verification content under the exclusions. A distinct fresh-context
  grader then grades the new report.

## Files and rerun lines

Run each from this folder (the grader's folder in the commissioning folder,
not filed) at nice 10.

- `assignment_audit.py`, output `assignment_audit.out` (34 checks pass):
  `nice -n 10 python3 -I -B assignment_audit.py <L93 folder> <collatz repo> <pinned revision of assignment section 3>`
- `grader_checks.py`, output `grader_checks.out` (20 checks pass):
  `nice -n 10 python3 -I -B grader_checks.py`
- `rerun_review/`: byte-identical copies of the reviewer's three programs,
  with this grade's outputs. Run `python3 -B independent_check.py` and
  `python3 -B negative_controls.py` in that folder, and
  `python3 -B author_mutation_probe.py <main.py> <harness.py> rerun_review/work`.
- `author_rerun/`: the stand-in `shim/` and the outputs `main_quick.out`,
  `main_full.out` and `main_full_O.out` of
  `PYTHONPATH=author_rerun/shim python3 <subject>/.../evidence/main.py [--quick]`.

Printed outputs carry no evidentiary weight; rerun the programs.
