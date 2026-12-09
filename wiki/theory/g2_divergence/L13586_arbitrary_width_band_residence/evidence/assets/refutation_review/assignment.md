# Assignment: refutation review of claim L13586

You are the independent reviewer of one mathematical claim. You are not its author and you had no part in constructing it. This assignment, `contract.md` beside it, and the frozen extraction in `subject/` are everything you are given.

## 1. The charge

Refute the claim. Find a real error, a counterexample, an unproved step that the proof's validity rests on, or a failure from the audit checklist. Agreement is not the goal. If the claim survives, your report must exhibit serious attacks and say why each failed.

## 2. The claim, its convention, and the ledger rows it consumes

- The exact claim statement is the `statement:` field copied at the head of `subject/statement.md`, followed by its Statement section.
- Declared ledger rows consumed:
- **None.** The statement and proof claim to be self-contained (check whether any undeclared premise is consumed; if so, disclose it as an assignment defect).
- If you find that the proof rests on any undeclared claim, external theorem, or finite computation outside `subject/`, disclose it explicitly as an assignment defect.

## 3. The exact subject

Frozen on 2026-12-09T05:47:22Z (repository-relative paths):
- `wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/_index.md` (`statement:` field and Statement section only, extracted to `subject/statement.md`);
- `wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/_proof.md` (extracted to `subject/_proof.md`, if present);
- `wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/` excluding `evidence/verify/` (extracted to `subject/evidence/`, files: _index.md, harness.py, main.py).
The card's Standing, Significance, Roadmap, and front-matter tier are outside your subject and excluded.

## 4. The contract

`contract.md`, beside this file, holds the complete report contract, independent-route rules, grading rules with exact verdict words (`refutation-failed`, `refuted-as-stated`, `proof defective; statement unresolved`), and the full audit checklist including the Collatz-specific 2-adic conjugacy mode. Every required part (subject block, independence section, (a)-(e), item-by-item verdict on EVERY canonical failure mode and named pattern) must be present or the report is void.

## 5. Where your work is kept

Write your complete Markdown report to `report_draft.md` inside this folder (`L13586/`), starting with a `# ` title line. Include any independent verification program you rely on in its own fenced Python code block under a line giving its filename (e.g. `independent_check.py`) with the exact rerun command and observed output. Keep temporary scratch in `scratch/`.

## 6. Dependencies at verdict filing

Check under part (e) that every consumed premise is declared and stands at tier >= 1 with no stale mark.

## 7. Batch and cycle

Single claim, fresh independent review cycle.

## What you may read and run

- Read ONLY `assignment.md`, `contract.md`, and `subject/` in this review folder.
- Open NO other file in the frozen checkout or anywhere else on this machine, and do NOT search the web.
- You may run the frozen evidence program `subject/evidence/main.py` (with `PYTHONPATH` set to the frozen checkout or by copying `subject/evidence/` into `scratch/`) and your own independent Python scripts inside `scratch/` using the frozen checkout's `.venv/bin/python -O` at low priority (`nice -n 15`, `OPENBLAS_NUM_THREADS=1`).
- Name no person, session, or tool harness, and quote no absolute machine-local paths inside your report (refer to the frozen extraction as `subject/` and your scratch folder as `the reviewer's scratch folder`).
