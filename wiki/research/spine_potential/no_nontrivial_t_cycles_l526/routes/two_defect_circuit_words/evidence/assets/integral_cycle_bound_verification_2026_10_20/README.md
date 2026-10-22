# Rebuilding the independent grade

[report.md](report.md) is the complete grade. It covers the frozen review
and its exact qualified conclusions. [mathematical_findings.md](mathematical_findings.md)
records the grader's checks of the consequential reasoning. Neither file
asserts a tier.

## Retained inputs and paths

`frozen_review/` is a byte-preserved copy of the complete 41-file original
delivery, with all relative sibling relationships unchanged. It contains
the original report, derivations, three independent/control programs,
portable supplied-evidence launcher, exact mathematical subject, four
supplied mathematical programs, evidence index, two L328 interfaces,
source map, and 25 runtime modules. No mathematical byte was edited.

The original packet's `delivery/` prefix maps mechanically to
`frozen_review/`. Original corpus paths are identification and provenance;
the retained frozen assets supply the inputs. Neither current corpus
replacements nor an older Git object is needed to rebuild the arithmetic.
All numerical inputs are embedded exact tuples or deterministic generators.

`checks/checker_failure.py` is the grader's own small control for the
preserved Checker. It strips editable checkout paths before importing the
exact retained runtime, verifies the module closure, and supplies one
true or deliberately false obligation. It imports no mathematical
implementation from a current checkout.

Raw operational records and held primary page images remain private.
They are not mathematical rerun inputs and are not redistributed here.

## Ordinary-clone arithmetic reruns

Use the repository's prepared interpreter and locked environment. No
installation or synchronization is part of these instructions. From an
ordinary repository root, set `grade_dir` to the directory containing this
README, then run:

```sh
uv run --no-sync python -I "$grade_dir/frozen_review/independent_checks.py"
uv run --no-sync python -I "$grade_dir/frozen_review/census_checks.py"
uv run --no-sync python -I "$grade_dir/frozen_review/run_controls.py"
uv run --no-sync python -I "$grade_dir/checks/checker_failure.py"
uv run --no-sync python -I "$grade_dir/checks/checker_failure.py" --fail
uv run --no-sync python -I -O "$grade_dir/checks/checker_failure.py"
uv run --no-sync python -I -O "$grade_dir/checks/checker_failure.py" --fail
```

The independent programs require only the standard library. The last four
commands additionally use the retained runtime and the already prepared
repository dependencies. The actual interpreter used in the examination
was CPython 3.14.6.

The first two commands must end with `INDEPENDENT CHECKS PASS` and
`ALL FULL-CENSUS FIGURES REPRODUCED`, respectively. The third must report
all 30 exact failure controls rejected and all four baselines passed.
The Checker's true input must exit 0; each `--fail` invocation must
exit **1** and identify `grader deliberately false obligation`. Those
expected failures are distinct from baseline success.

The original
[README](frozen_review/README.md) supplies the exact ordinary-clone
supplied-evidence replay modes. Their mathematical entry points and
arguments were freshly rerun in this grade through the current commission's
mandatory safe launcher, rather than executing the historical portable
launcher. The original launcher is preserved as evidence and its source
was inspected; this grade does not mislabel its mathematical execution
as observed. The original review likewise distinguishes the portable
preflight/control from its mandated mathematical execution route.

The safe launcher's exact commands used here are private receipts,
including full, optimized, quick, integral-module and both tuple modes.
They returned 1770, 1770, 1739, 1539, 18 and 25 checks, respectively.
The checks themselves must rerun; matching a count or reading a stored
success summary is not evidence.

## Rebuilding the dependency and source assessment

The frozen L328 statement and consumed proof interface are in
`frozen_review/assets/premises/`. The selected historical and grading dependency snapshots and their
administrative comparison remain private. The complete reports record
the comparisons, selected interfaces, dates and limitations; no private
comparison script is required for the retained arithmetic reruns.

The mathematical report identifies the source assertion by journal,
article, printed pages, section and table row. The primary pages read during examination are identified in the reports.
Held copies remain private; they are not numerical program inputs. Only the source sections in
the original read set were examined; the supplied pages did not authorize
the rest of the paper or its references.

## Interpretation

Finite code does not establish the general height theorem by enumeration,
execute every fixed-\(r\) reduction, prove an eighteen-defect exclusion, or
verify the external cycle-floor computation. The analytic checks support
the reviewed implications at their explicit premises. Exact run receipts
and custody hashes are private administration, not mathematical warrants.
The current grade is not a second independent review cycle or a repaired
proof of a later subject.
