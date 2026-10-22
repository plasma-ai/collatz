---
desc: "Exact inputs, independent finite reruns and preserved-source replay"
---

# Rebuilding the finite examination

The independent finite calculations use only Python's standard library,
Python 3.11 or newer. They read [inputs.json](inputs.json) relative to
the program, write no files and use exact integers and `Fraction`.
They are not proofs of the infinite conclusions; those are in
[report.md](report.md).

After this directory has been filed at its intended repository location,
run from the repository root:

```sh
review_bundle="wiki/research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/evidence/verify/seed_irrationality"
uv run --no-sync python -I "$review_bundle/independent_check.py"
uv run --no-sync python -I -O "$review_bundle/independent_check.py"
uv run --no-sync python -I "$review_bundle/check_controls.py"
```

Each command should return zero. The first two print the finite results;
the control driver requires two successful positive runs and 24 specified
negative runs, twelve controls in each Python mode. Each negative child
must return one for its named mathematical obligation. An unrelated crash
does not count. The programs run in seconds and need far less than 1 GiB.
Their paths can equally be used with an already prepared Python interpreter;
no installation is performed by these commands.

For an individual deliberately false input:

```sh
uv run --no-sync python -I "$review_bundle/independent_check.py" --control completion
```

This command must return one and identify error valuation 17 where 107 was
required. The available controls and their intended obligations are listed
in the report and in `check_controls.py`. The control option changes
in-memory data only; it never modifies the subject or the retained inputs.

## Preserved original inputs

[assets/source_map.json](assets/source_map.json) maps the 35 retained
source/runtime files to their original repository paths and selected
sections. The six mathematical subject files, four definition/standing
extracts and 25 runtime modules are unchanged copies of the supplied
frozen inputs. Omission markers are preserved. No original corpus file was
newly extracted by the reviewer. Runtime modules were imported as executable
dependencies, not read as mathematical source.

The independent program reconstructs all word bits and arithmetic inputs
from the finite specification in `inputs.json`. It imports none of the
original mathematical code. No success output, data cache or per-file hash
is needed for its calculation.

The original entry points are retained under `assets/subject/evidence/`.
During examination they were executed with the exact frozen runtime
through the commissioned launcher, which removed the editable checkout
path before importing repository packages. The results were:

| Entry | Mode | Exit and scope |
| --- | --- | --- |
| `main.py` | ordinary | 0; 65 finite checks |
| `main.py` | optimized | 0; the same 65 checks |
| `automatic_word_probe.py` | ordinary | 0; 8 word/pd checks |
| `nu_witness_mahler.py` | ordinary | 0; 6 residue/series checks |

For later replay outside that sealed examination, the following explicit
launcher uses the preserved code and runtime. The repository environment
supplies the locked third-party dependencies needed by `tools`; the
independent arithmetic commands above do not need them.
The original review used its commissioned launcher, not this portable
shell spelling. The source and arithmetic being selected are the retained
ones. The portable snippet itself was not executed during the sealed
examination and is not counted as another verification leg.

```sh
uv run --no-sync python -I - "$review_bundle" main.py <<'PY'
import runpy
import sys
from pathlib import Path

bundle = Path(sys.argv[1]).resolve()
name = sys.argv[2]
allowed = {"main.py", "automatic_word_probe.py", "nu_witness_mahler.py"}
if name not in allowed:
    raise SystemExit("Choose a retained entry point")
runtime = bundle / "assets/runtime"
evidence = bundle / "assets/subject/evidence"
checkout = Path.cwd().resolve()
sys.dont_write_bytecode = True
sys.path[:] = [str(runtime), str(evidence)] + [
    value for value in sys.path
    if value and Path(value).resolve() not in (checkout, runtime, evidence)
]
sys.argv[:] = [str(evidence / name)]
runpy.run_path(str(evidence / name), run_name="__main__")
PY
```

Replace `main.py` by either small entry-point filename to select its scope,
or add `-O` after `-I` for optimized execution. This code neither installs
packages nor reads a current mathematical subject.

The separate native failure test uses the retained runtime as well:

```sh
uv run --no-sync python -I "$review_bundle/checker_failure_control.py" \
  --runtime "$review_bundle/assets/runtime" --checkout "$PWD"
uv run --no-sync python -I "$review_bundle/checker_failure_control.py" \
  --runtime "$review_bundle/assets/runtime" --checkout "$PWD" --reject
```

The first must return zero; the second must return one for the explicit
false obligation. Repeating both with `-O` gives the same respective exits.
These four modes were exercised against the supplied frozen runtime during
the examination. They test failure propagation, not an additional
mathematical theorem.

## Coverage boundary

Finite inputs are exactly: word indices below 131072, pd positions below
16384 with a complete later anchor at 32768, the seven specified
approximants at precision 32768, and the four series modulo \(2^{16384}\).
The same independent program also checks all dyadic prefix counts through
endpoint 131072. A finite residue error is assigned a valuation only when
it is nonzero. No recorded output is reused as a witness of a fresh run.

The report gives the separate infinite future bound for pd, all-position
DIV* argument, exact tail valuation and irrationality contradiction.
Changing these finite ranges does not change their proof scope.
