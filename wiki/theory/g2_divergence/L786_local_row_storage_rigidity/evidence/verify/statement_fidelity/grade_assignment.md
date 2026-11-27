---
name: theory/g2_divergence/L786_local_row_storage_rigidity/evidence/verify/statement_fidelity/grade_assignment
title: "Assignment: grade the whole-statement fidelity audit of `Collatz.L786.claim`"
desc: "The grader's assignment for the L786 whole-statement fidelity audit: the inputs, the assignment defect to resolve (the omitted definition section \"The exact class\" of the proof), the checks and the grade's sections."
tags: []
sources: []
created: 2026-11-04T23:07:08Z
updated: 2026-11-04T23:07:08Z
---

# Assignment: grade the whole-statement fidelity audit of `Collatz.L786.claim`

***

You are the grader, in a fresh context, distinct from the claim's author and from the reviewer. You receive only this assignment.

## Inputs (read these and nothing else)

- The reviewer's assignment: `assignment.md` in the commission's scratch area.
- The reviewer's report: `report.md` in the commission's scratch area. (The filer replaced machine-local scratch paths and a tool-harness name in it with neutral descriptions before you received it; nothing else was changed.)
- The frozen subject extraction the reviewer used: `subject/`, a folder of the commission's scratch area (the claim's statement field, Statement.lean, Proof.lean, Core modules, manifest excerpt, toolchain files, `docs/verification.md`, `docs/anatomy_Tiers.md`).

You may elaborate scratch Lean files for your own spot-check in the grader's scratch folder with `cd lean && lake env lean <file>` in the frozen checkout (that checkout's HEAD is the frozen commit; never build, edit, or run git there). Do not read the card body, `_proof.md`, `evidence/`, other reviews or grades, other folders of the commission's scratch area, git history, or the web. Do not use language-server tools.

## Assignment defect to resolve (L786 only)

The L786 statement field defines the column pattern "as defined in the proof", so the definition section of the claim's prose proof is part of the statement's meaning. The reviewer's extraction omitted it, and the report discloses this as its one unresolved point (window shape, carry index convention, top-marker index). Resolve it: the definition section of `wiki/theory/g2_divergence/L786_local_row_storage_rigidity/_proof.md` at the frozen commit ("The exact class", up to the next section heading) is supplied as `subject/proof_exact_class_section.md`. Read it (and no other part of `_proof.md`), check every convention it fixes against `Statement.lean` (window `[i-r, i+r]`, carry definition and index, marker indices, coefficient form, column range, hypotheses (2) and the lower bound), and rule whether the omission is a material defect that voids the report or is resolved by your check.

## Task

Per `subject/docs/verification.md` ("Independence and the assignment", "Report contract — void if any part is missing", "Grading and claim standing") and `subject/docs/anatomy_Tiers.md` (tier 2):

1. **Assignment check:** does the assignment meet the exclusions and supply the exact subject, convention, consumed rows and contract?
2. **Contract check:** is every report part present and substantive — Subject block with independence facts and frozen paths/date, Independence section, (a) restatement, attacks, (b) a verdict for every canonical failure mode and named pattern of the Audit checklist, (c) weakest steps, (d) strongest attack, (e) dependency reading, verdict word in full?
3. **Independence check:** any exposure the report discloses, and your materiality ruling on it by the content test.
4. **Mathematical spot-check:** independently re-map at least the clauses you judge riskiest from the statement field to the Lean definitions, and check the declaration type and axiom set yourself (`#print axioms Collatz.L786.claim`). Say what you checked and how.
5. **Grade:** **PASS** or **void** for this claim, with reasons. If PASS with verdict refutation-failed, state whether you assert **tier 2** for L786 as of 2026-11-04T22:23:03Z, and list the conditions the assertion rests on (at least: a non-author clean-checkout Lean gate of the frozen commit passing; citation of report and grade by role, model, date and paths on the card; reconciliation of the card's standing prose, which was outside the review's read set, in the same change).

Identify yourself only by role ("fresh-context grader") and model; never name a person, agent, session or harness. Return the complete grade as your final message, in Markdown with sections: Grade, Contract check, Independence check, Mathematical spot-check, Tier assertion and conditions, Grader independence facts. (Do not try to write it to a file; the filer saves your message verbatim.)
