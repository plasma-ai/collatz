---
desc: "Reconstructing the frozen automatic review and its complete contract grade"
---

# Reconstruction and finite reruns

The grade is [report.md](report.md). Its exact subject is the complete
unchanged review package at [assets/review](assets/review/report.md).
All 42 files of that package are retained, including its original report,
three keeper programs, finite JSON specification, rerun directions,
source map and 35 mathematical/dependency/runtime assets.
The four complete grading-standard copies remain in private custody.

The only relocation is that the original delivery root is now
`assets/review/` relative to this grade. All paths inside that retained
package keep their original relative relationships. No mathematical
source, input, control, report sentence or runtime module was changed.
The omission markers in the supplied subject extraction are preserved.

The evidence is not reconstructed by reading a historical revision or
fetching an external source. The input file
[inputs.json](assets/review/inputs.json) and the
[source map](assets/review/assets/source_map.json) identify the retained
objects by path. No cached success output or per-file checksum is needed
to perform their calculations.

For an ordinary clone after this entire grade directory is filed, let
`grade_bundle` be its repository-relative path and run from the clone's
root with its already prepared Python environment:

```sh
grade_bundle="path/to/the/filed/grade"
review_bundle="$grade_bundle/assets/review"
uv run --no-sync python -I "$review_bundle/independent_check.py"
uv run --no-sync python -I -O "$review_bundle/independent_check.py"
uv run --no-sync python -I "$review_bundle/check_controls.py"
```

Replace the first assignment with the actual filed directory; it is a
placement parameter, not an omitted mathematical input. Python 3.11 or
newer suffices for these standard-library-only calculations. All three
commands should exit zero. The control driver executes two positives
and 24 negatives sequentially, checks every negative's specific reason,
and requires each negative to exit one. For an individual failing input:

```sh
uv run --no-sync python -I "$review_bundle/independent_check.py" --control completion
```

That command should exit one with error valuation 17 instead of 107 at
\(J=3\). These inputs are deliberately invalid controls, not changes to
the retained subject. The grader reran the independent route, both modes
inside the control driver, all negatives and a positive from another
working directory.

For the original subject's three entry points and the native `Checker`
failure tests, follow the explicit retained
[source replay instructions](assets/review/RERUN.md), keeping
`review_bundle` set to the relocated path above instead of its historical
example destination. Those commands select the frozen `assets/runtime`
and `assets/subject/evidence` directories. They require the ordinary
repository environment's dependencies for `tools`; the independent
arithmetic commands above do not. Run from the clone root so the retained
portable snippet's checkout removal names that root. No installation
is performed by a rerun command.

During this grading examination all supplied programs instead ran through
the commissioned safe launcher, which removed editable repository paths,
verified the declared runtime and executed the exact retained entry bytes.
The original `main.py` passed 65 checks normally and optimized, the word
wrapper passed eight, and the series wrapper passed six. The native
checker's true and false controls exited zero and one respectively in
both modes. This is the disclosed mechanical mapping of original source
paths to frozen copies. The portable shell spelling is not claimed as
an additional executed grading leg.

The finite domain is exactly: word indices below 131072; pd indices below
16384 with a complete later anchor at 32768; dyadic prefix counts through
131072; approximants \(J=1,\ldots,7\) modulo \(2^{32768}\); and
four series modulo \(2^{16384}\). These programs cannot by themselves
establish irrationality or infinite DIV*/H1 membership. The retained
review and grade give those mathematical derivations and the exact
limitations.

The approved live dependency comparison is historical evidence for the
dated grade, not a prerequisite to reproducing the arithmetic and not
permission to read a changing subject. Its five-field metadata and
definition comparison, independence ruling, complete contract table and
all 20 canonical findings are in the grade. Private runtime inventories,
hash checks and communication receipts are intentionally not arithmetic
inputs.
