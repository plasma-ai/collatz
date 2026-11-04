---
name: theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/statement_fidelity/grade_assignment
title: "Assignment: grade the whole-statement fidelity audit of `Collatz.L12.claim`"
desc: "The grader's assignment for the L12 whole-statement fidelity audit: the inputs, the checks and the grade's sections."
tags: []
sources: []
created: 2026-11-04T23:07:08Z
updated: 2026-11-04T23:07:08Z
---

# Assignment: grade the whole-statement fidelity audit of `Collatz.L12.claim`

***

You are the grader, in a fresh context, distinct from the claim's author and from the reviewer. You receive only this assignment.

## Inputs (read these and nothing else)

- The reviewer's assignment: `assignment.md` in the commission's scratch area.
- The reviewer's report: `report.md` in the commission's scratch area. (The filer replaced machine-local scratch paths and a tool-harness name in it with neutral descriptions before you received it; nothing else was changed.)
- The frozen subject extraction the reviewer used: `subject/`, a folder of the commission's scratch area (the claim's statement field, Statement.lean, Proof.lean, Core modules, manifest excerpt, toolchain files, `docs/verification.md`, `docs/anatomy_Tiers.md`).

You may elaborate scratch Lean files for your own spot-check in the grader's scratch folder with `cd lean && lake env lean <file>` in the frozen checkout (that checkout's HEAD is the frozen commit; never build, edit, or run git there). Do not read the card body, `_proof.md`, `evidence/`, other reviews or grades, other folders of the commission's scratch area, git history, or the web. Do not use language-server tools.

## Task

Per `subject/docs/verification.md` ("Independence and the assignment", "Report contract — void if any part is missing", "Grading and claim standing") and `subject/docs/anatomy_Tiers.md` (tier 2):

1. **Assignment check:** does the assignment meet the exclusions and supply the exact subject, convention, consumed rows and contract?
2. **Contract check:** is every report part present and substantive — Subject block with independence facts and frozen paths/date, Independence section, (a) restatement, attacks, (b) a verdict for every canonical failure mode and named pattern of the Audit checklist, (c) weakest steps, (d) strongest attack, (e) dependency reading, verdict word in full?
3. **Independence check:** any exposure the report discloses, and your materiality ruling on it by the content test.
4. **Mathematical spot-check:** independently re-map at least the clauses you judge riskiest from the statement field to the Lean definitions, and check the declaration type and axiom set yourself (`#print axioms Collatz.L12.claim`). Say what you checked and how.
5. **Grade:** **PASS** or **void** for this claim, with reasons. If PASS with verdict refutation-failed, state whether you assert **tier 2** for L12 as of 2026-11-04T22:23:03Z, and list the conditions the assertion rests on (at least: a non-author clean-checkout Lean gate of the frozen commit passing; citation of report and grade by role, model, date and paths on the card; reconciliation of the card's standing prose, which was outside the review's read set, in the same change).

Identify yourself only by role ("fresh-context grader") and model; never name a person, agent, session or harness. Return the complete grade as your final message, in Markdown with sections: Grade, Contract check, Independence check, Mathematical spot-check, Tier assertion and conditions, Grader independence facts. (Do not try to write it to a file; the filer saves your message verbatim.)
