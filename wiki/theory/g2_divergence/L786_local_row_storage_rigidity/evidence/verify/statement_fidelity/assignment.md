---
name: theory/g2_divergence/L786_local_row_storage_rigidity/evidence/verify/statement_fidelity/assignment
title: "Assignment: whole-statement fidelity audit of `Collatz.L786.claim` against claim L786"
desc: "The reviewer's assignment for the L786 whole-statement fidelity audit as of 2026-11-04T22:23:03Z: the refutation charge, the frozen extraction's paths, the consumed rows (none), the checks allowed, the exclusions and the report's sections."
tags: []
sources: []
created: 2026-11-04T23:07:08Z
updated: 2026-11-04T23:07:08Z
---

# Assignment: whole-statement fidelity audit of `Collatz.L786.claim` against claim L786

***

You are an independent reviewer in a fresh context. You did not author claim L786, its Lean statement, its proof or any file you will read, and you receive only this assignment.

## Charge (refutation)

Find a real defect in the claim that the Lean declaration `Collatz.L786.claim` faithfully renders the WHOLE `statement:` field of claim L786: a clause the Lean statement weakens, strengthens, drops, adds, mis-quantifies, or reads under a different convention; a definition that narrows or trivializes the statement (junk values of division, subtraction, `sInf`/`sSup`, `ncard`, casts; vacuous hypotheses; an unsatisfiable antecedent); a declaration type that is not syntactically `Collatz.L786.statement`; or an axiom outside propext, Classical.choice and Quot.sound. Agreement is not the goal: a surviving rendering needs a report that exhibits serious attacks. Proof bodies are NOT the subject: the kernel checks them; you audit types and definitions.

## Frozen subject

The repository paths below as they stood at the commit of 2026-11-04T22:23:03Z, supplied as a frozen extraction under `subject/`, a folder of the commission's scratch area (read these copies, never the live repository):

- `subject/statement_field.txt`: the `statement:` field of `wiki/theory/g2_divergence/L786_local_row_storage_rigidity/_index.md`, verbatim. This is the whole claim; the card has no separate Conventions or Scope paragraph.
- `subject/lean/Collatz/G2Divergence/L786_LocalRowStorageRigidity/Statement.lean` (whole) and `subject/lean/Collatz/G2Divergence/L786_LocalRowStorageRigidity/Proof.lean` (the `claim` declaration and its type; read the header and declaration names, not the proof bodies).
- `subject/lean/Collatz/Core.lean` and `subject/lean/Collatz/Core/*.lean` (corpus vocabulary the statement may use).
- `subject/lean/Manifest_excerpt.json` (the claim's manifest row, its `pretty` statement and digests, and the pretty-printer options), `subject/lean/lean-toolchain`, `subject/lean/lake-manifest.json`.
- Contract and law: `subject/docs/verification.md` (whole: Report contract, Audit checklist, Independence) and `subject/docs/anatomy_Tiers.md`.

Dependency rows consumed: none. The card declares no `depends_on`, and the statement module imports only `Collatz.Core` and Mathlib.

## Checks you may run

You may elaborate scratch Lean files to probe definitions, e.g. `#check`, `#print`, `#print axioms Collatz.L786.claim`, small `example`s: put them in the reviewer's scratch folder and run `cd lean && lake env lean <file>` in the frozen checkout. That checkout's HEAD is the frozen commit and it holds the built `.lake`; running `lake env lean` on a file outside it writes nothing there. Never run `lake build`, never edit or create any file inside that checkout, never run git commands that change it.

## Exclusions

Do not read anything else: not the card body (Significance, Proof, Standing, Roadmap, How to verify), not `_proof.md`, not `evidence/` (including `evidence/verify/`), not research pages, ledger or standing views, other reviews or grades, git history, other folders of the commission's scratch area, or the web. Do not use language-server tools. If any excluded material reaches you, stop reading it and disclose exactly what reached you in the report.

## Report

Write `report.md` in the commission's scratch area, following the Report contract in `subject/docs/verification.md` ("void if any part is missing"), with these sections: **Subject** (reviewer role and independence facts, frozen subject paths and date, Lean identity: toolchain, Mathlib pin, declaration names), **Paths read, with depth**, **Not read**, **Independence**, **(a) Restatement** (in your own words, all quantifiers and conventions), **Attacks run** (at least: clause-by-clause mapping in both directions; strengthening/weakening; junk-value and vacuity probes; declaration type and axiom set; auxiliary-definition narrowing), **Findings**, **(b) Checklist verdicts** (every canonical failure mode and named pattern of the Audit checklist, each with an explicit verdict or an explicit "not applicable" with the reason), **(c) Weakest steps** (up to three, re-derived), **(d) Strongest attack**, **(e) Dependencies** (state the reading: no consumed claims), **Verdict** (exactly one of **refutation-failed** or **refuted-as-stated**, written in full; or **proof defective; statement unresolved** if that is what you find), **Limitations**, **Independence facts**. Identify yourself only by role ("fresh-context reviewer") and model; never name a person, agent, session or tool harness. Quote the Lean code you rely on. Keep it precise; length is not a goal.

Final message: the verdict line and a two-sentence summary.
