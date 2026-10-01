---
name: theory/wall/foundations/L586_recorded_transport_pair_form/evidence/verify/grading_record
title: Commissioning-manager grading record
desc: |
  The commissioning chain's report-contract grading record for the
  fresh-context pass covering the five cyclic component claims:
  per-claim contract verdicts, the mechanical checker's rerun command
  against the committed report, and the verdict inventory.
tags: []
sources: []
created: 2026-07-29T23:28:42Z
updated: 2026-09-05T00:54:50Z
---

# Commissioning-manager grading record

***

**Ladder label:** computational evidence for report-contract compliance
(tier 0).  This is a grade of the report, not a mathematical re-verification
and not a tier move.

Source report, adopted beside this record:
`evidence/verify/component_report.md`.

## Contract verdict

**Pass, all ten claims.**  For each of 1a--1f and 2a--2d, the report contains:

1. a substantive restatement;
2. checklist verdicts item by item, including the commissioned additions;
3. an independent weakest-step derivation;
4. a strongest refutation attempt;
5. a live dependency/tier check; and
6. a full verdict word.

Both subjects name structurally disjoint reproduction routes and failing
mutations.  The independence section records the original pin, the moved
merge-base and its pre-adjudication disposition, clean extraction by
`git archive`, communication isolation, and batch ordering.  Both verdict
tables and the failed-attack inventory are present.

The mathematical verdict inventory is:

- 1a--1e: **refutation-failed**;
- 1f: **refuted-as-stated**;
- 2a--2d: **refutation-failed**.

The grade on 1f is a pass because the commissioned report successfully
refuted the exact claim it was charged to test.  This grading does not repair
1f or extend the five component verdicts to L586's new pair-form assembly.

## Promotion-blocking findings and repairs

1. Subject 1's frozen scope note promised exact scripts absent from the pinned
   tree.  L586's self-contained committed `evidence/main.py` replaces that
   unsupported surface; its independent integer-orbit leg is adopted under
   `evidence/verify/`.
2. Subject 2's N9 norm/identity paragraph was mutation-insensitive decoration.
   L585's committed `evidence/util/resolvent_assertion.py` asserts the exact
   finite-tail identity, the infinite norm formula, and rejects both the
   false denominator and duplicated-image mutations.

## Executed mechanical check

```sh
python grading_contract_check.py \
  --report component_report.md \
  --output-dir <caller-chosen>
```

(`grading_contract_check.py` is adopted beside this record; run from this
directory. The adjacent committed `component_report.md` is also the script's
default report, so the explicit `--report` option may be omitted.) The
script checks structure and verdict vocabulary only; mathematical
correctness remains represented by the report's candidate verdicts and the
separate proof/evidence artifacts.
