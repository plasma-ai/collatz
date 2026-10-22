---
desc: "Retained inputs, finite rerun commands, and the boundary of the mathematical review"
---

# Reconstructing this examination

The mathematical review is the derivation and attacks in `report.md`,
`source_check.md`, and `finite_controls.md`. No executable program decides
irrationality here. The commands below reproduce the finite convention
checks and the independent check of failure signaling.

The examined subject was frozen on 2026-10-20 at 10:24:14 UTC and examined
on 2026-10-20. Retain this package together when filing the review.
Paths within it are relative to this directory; moving the whole directory
does not change its mathematical inputs.

## Exact retained inputs

All files in the following mapping are byte-exact copies of the supplied
extraction. The extraction markers remain part of those copies. They do
not authorize filling cuts from a newer source.

| Retained path | Source and scope |
| --- | --- |
| `assets/subject/statement.md` | `wiki/theory/g1_tower/L822_cascade_tower_seed_irrationality/_index.md`, statement lines 11–23 and scope lines 65–68. |
| `assets/subject/proof.md` | The same claim's `_proof.md`, supplied heading, input declaration, and complete mathematical sections 1–5. |
| `assets/subject/evidence/description.md` | The same claim's `evidence/_index.md`, supplied lines 21–43. |
| `assets/subject/evidence/main.py` | The same claim's complete, unchanged `evidence/main.py`. |
| `assets/subject/dependencies/L823_statement.md` | `wiki/theory/g1_tower/L823_lacunary_run_seed_transcendence/_index.md`, supplied statement only, for context. |
| `assets/subject/dependencies/L823_interface.md` | That claim's `_proof.md`, supplied sections 1 and 4 only, for context. |
| `assets/subject/sources/cz2002_exact_unit_specialization.md` | `library/corvaja_zannier_2002_subspace_applications/theorem_4.md`, supplied mathematical formulation and mechanism, excluding standing. |
| `assets/subject/sources/cz2002_bibliography.md` | That source's supplied edition and page mapping. |
| `assets/runtime/` | The 25 exact frozen repository modules named in `assets/runtime_manifest.json`; execution inputs, not separately audited mathematical source. |
| `assets/environment/pyproject.toml` | Exact supplied environment specification. |
| `assets/environment/uv.lock.txt` | Byte-exact text copy of the supplied lockfile. |

The reviewer wrote `checks/harness_control.py` and
`assets/runtime_manifest.json`. The latter is the original runtime file
list with its common `runtime/` prefix removed, so each entry resolves
under `assets/runtime/`. It carries paths, not computed mathematical
results.

The subject program has no external mathematical data inputs, creates no
output files, and does not read cached success. Its declared parameters
are constants in the retained source: 128 compressed blocks, the first
nine literal blocks, and precision 16384 bits. `--quick` uses the same
domain. The installed environment must provide the dependencies declared
by the retained environment files. No installation or synchronization was
performed during this review.

## Executed review route

During the examination, supplied evidence was executed only through the
commissioned current `run_packet.py`. The older direct-run commands in
the preserved subject description and extraction README were superseded
by that commission.

The historical permitted launcher ran `evidence/main.py` in isolated
mode, and `evidence/main.py --quick` in isolated optimized mode.
The launcher transport remains private; the ordinary-clone recipe
below uses the same retained mathematical entry and runtime.

Each command rebuilt its finite sample and returned exit 0 with 15 checks
passing. The actual installed paths and operational
receipts are retained separately in the private isolation account.

The current launcher validates its input inventory, removes editable
repository paths, imports exactly the declared frozen runtime, and
checks the import closure. Python `-I` alone does not remove an editable
installation and is not an alternative to that isolation.

## Independent failure control

Run these from the retained review directory using the already prepared
interpreter. They import only the exact retained runtime after removing
editable repository roots:

```sh
"$PYTHON" -I checks/harness_control.py --pass
"$PYTHON" -I checks/harness_control.py
"$PYTHON" -I -O checks/harness_control.py
```

Expected exit codes, respectively, are **0, 1, 1**. These outcomes were
observed in the review. The last two commands deliberately fail the
Boolean check; an exit of zero would invalidate this control. They do
not test a different cascade or assert any infinite mathematical fact.
Use any resource wrapper required by the execution environment.

The helper also rejects a tools import performed before isolation, a
missing declared runtime module, a runtime path escaping its declared
root, an undeclared repository execution, or an observed tools import
closure different from the retained list.

## Portable finite replay after filing

The administrative review launcher is tied to its original installed
location. It is not necessary to preserve that location in a public
record. The following mechanical replay recipe uses the exact retained
author program and runtime from an ordinary clone containing this
package. It changes only their directory placement:

```sh
"$PYTHON" -I - <<'PY'
from pathlib import Path
import runpy
import sys

review = Path.cwd().resolve()
helper = runpy.run_path(str(review / "checks/harness_control.py"))
entry = review / "assets/subject/evidence/main.py"
helper["isolate"](
    review / "assets/runtime",
    review / "assets/runtime_manifest.json",
    (entry,),
)
sys.argv = [str(entry)]
runpy.run_path(str(entry), run_name="__main__")
PY
```

The expected finite result is the same 15 checks and exit 0. To request
the identical quick domain, append `"--quick"` to `sys.argv`; to check
optimized execution, also give the interpreter `-O`.

This direct, relocated recipe was **not executed during the sealed
review**, because the commission required supplied-program execution
through its installed launcher. What was executed additionally was the
same isolation helper on the original frozen runtime, followed by the
authorized launcher and the unchanged author entry point: all 15 checks
passed. The copied program and all 25 runtime files were compared
byte-for-byte with those executed inputs. The post-filing recipe is
provided for reconstruction, not represented as another observed run or
an independent mathematical calculation.

## Source reconstruction and read depth

The published input is Corvaja and Zannier, *Some New Applications of the
Subspace Theorem*, Compositio Mathematica 131 (2002), 319–340,
DOI 10.1023/A:1015594913393. The supplied bibliography identifies the
journal PDF. Its 22 PDF pages correspond to printed pages 319–340,
so one-based PDF page number is printed page number minus 318.

The retained review requires only these source regions:

1. Printed page 320: Notation and Statements, stopping before “By Laurent
   series”.
2. Printed pages 324–330: Section 1, through the complete Theorem 4 proof,
   stopping before Section 2.
3. Printed page 340: bibliography entry [Sc] only.

The complete source container and its exact transport remain in the
private frozen packet for grading. The report does not require a reader
to execute a private decoder, follow a private reference, or consult a
standing label to understand its mathematics. The published theorem is
identified by edition and sections; its exact consumed interface and
the inspected proof mechanism are in `source_check.md`. No claim is made
to have read the remaining paper or the separately cited Schmidt book.

The operational record preserves the crop coordinates, the bounded
diagnostic exposure, and the disclosure receipt. A separate grader must
rule on that exposure before this report can serve as an independent
warrant.
