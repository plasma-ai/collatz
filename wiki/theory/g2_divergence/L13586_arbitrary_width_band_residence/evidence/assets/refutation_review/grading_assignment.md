# Assignment: grade the refutation review of claim L13586

You are the grader of one review report. You are not the author of the claim and not its reviewer, and you had no part in constructing either. This assignment and the files it names are everything you are given.

## What you grade

A fresh-context reviewer (Gemini 4 Neon (XHigh)) was charged to refute claim L13586 and filed `report.md`. In this folder:

- `assignment.md`: the reviewer's assignment, as the reviewer received it.
- `contract.md`: the report contract, independent-route rules, grading rules with exact verdict words, and the complete audit checklist with this repository's 2-adic conjugacy addition.
- `independence.md`: the section "Independence and the assignment" copied whole from `docs/verification.md`.
- `subject/`: the frozen extraction the reviewer read (`statement.md`, `_proof.md`, `evidence/` excluding `evidence/verify/`, and `tools/core/harness.py`).
- `report.md`: the reviewer's report, complete and unchanged, with any programs it relies on in fenced blocks.

## What you do

By the grading rules in `contract.md`:

1. **Check the assignment against `independence.md`.** Verify all seven required items, the list of consumed ledger rows, the extraction cut (no Standing/Roadmap/tier leaked), and check whether any excluded text reached the reviewer. Name any defect and rule on its materiality.
2. **Check the report against the whole report contract.** Verify Subject block, Independence section, parts (a)–(e), an explicit item-by-item verdict on EVERY canonical failure mode, EVERY named pattern, and the Collatz-specific 2-adic conjugacy mode, serious attacks exhibited, and runnable code with rerun commands. A missing required contract part makes the report void.
3. **Check the mathematics yourself.** Re-derive the weakest steps of L13586 in your own words. Rerun the frozen evidence (`subject/evidence/main.py`) and the reviewer's independent program(s) inside your scratch folder (`scratch/grader/`), and write a short independent check of your own where useful. Do not take the reviewer's word or the author's word.
4. **Rule on every finding** (`F1`, `F2`, ...) one by one: accepted or not, and why. For each accepted finding requiring an edit to the reviewed text, give the correction word for word (old text, new text, file), state whether it lies outside the `statement:` field, and state clearly whether your grade depends on it or whether it is optional.
5. **Record the grade:** **pass** or **void**, and the accepted verdict in full words: **refutation-failed**, **refuted-as-stated**, or **proof defective; statement unresolved**.
6. **Tier assertion.** If the grade is **pass** and the accepted verdict is **refutation-failed**, assert **tier 1** as of the UTC date of your grade, listing every condition on which the tier depends. Otherwise state what the record warrants.

## What you may read and run

- Read ONLY this folder (`assignment.md`, `contract.md`, `independence.md`, `subject/`, `report.md`, `grading_assignment.md`). Open NO other file in the repository or elsewhere on this machine, and do not search the web.
- You may run the frozen evidence and reviewer/grader scripts in `scratch/grader/` using the frozen checkout's `.venv/bin/python -O` at low priority (`OPENBLAS_NUM_THREADS=1 nice -n 15`), without modifying anything outside `scratch/grader/`.

## The grade output

Write your complete standalone Markdown grade to `grade_draft.md` in this folder, starting with a `# ` title line. Include your role and independence facts (fresh-context grader, not the author and not the reviewer, given only this assignment; model Gemini 4 Neon (XHigh)), any grader program in its own fenced Python block under its filename with rerun command and output, and ZERO absolute machine-local paths or session/agent/tool names (refer to the extraction as `subject/` and your scratch folder as `the grader's scratch folder`).
