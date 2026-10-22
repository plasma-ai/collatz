# Reproduce the L781 examination

The mathematical report is [report.md](report.md). The exact reviewed extracts
and witness input are in [assets/subject](assets/subject/provenance.json).
The independent implementation is [independent.py](independent.py).
It imports only the Python standard library, reads its input relative to its
own location, and writes nothing unless an explicit `--output` is supplied.
It needs Python 3.11 or later, one thread, less than 1 GiB of memory, and
approximately one to three minutes on a typical workstation.

The directory can be moved intact. After filing at the commissioned home,
these commands run from an ordinary repository clone with its existing
environment:

```sh
l781_review=wiki/theory/g1_tower/L781_tower_mahler_linear_obstruction/evidence/verify
.venv/bin/python -I "$l781_review/independent.py"
.venv/bin/python -I -O "$l781_review/independent.py"
```

Before filing, substitute the actual directory containing this README for
`l781_review`. Both commands should exit zero, and both run the complete
finite domain and all 18 negative controls. The output gives the regenerated
mathematical quantities, including rank 325, determinant 60338 modulo 65521,
positive-control rank 73, the seed-factor and kernel counts, and the names
of rejected controls. Predicate counters include expected negative-control
evaluations; they are not a count of independent mathematical results.
No saved success output is an input to either command.

## Inputs and algorithms

The only required external data input to `independent.py` is
`assets/subject/evidence/assets/witnesses.json`. It is the exact frozen
witness file, containing the eleven-block seed residue, every first
length-12 factor position, the selected matrix exponents, and their domain.
The tower parameters, finite ranges, and expected small comparisons are
spelled out in the code and report, reconstructed from the frozen
specification. The preserved source files supply the subject to which the
examination applies.

The implementation uses inverse whole-run maps for seed residues, run-affine
composition and direct monomial evaluation for carries/telescopes, literal
byte windows for factors, transposed column elimination for both rank
calculations, runwise maxima for finite pd, and direct coefficient queries
for the signed groupings. The report derives these routes and states their
differences from the supplied checker.

Optional `--compare-author PATH` compares the independent reconstruction with
a fresh JSON output from the frozen supplied checker. This is an additional
comparison, not a replacement for reconstruction. In the examination, the
supplied checker was run through the commission's isolated frozen-runtime
launcher; its unisolated source-path examples were superseded. The independent
commands above do not need that launcher, any repository package, the
supplied output, or the private examination environment.

`--output PATH` writes a disposable summary from the current computation.
It is not a certificate consumed by a later run. Do not file cached output
as a replacement for the code, inputs, or mathematical report.

## A process-level failing input

The default run exercises all controls listed in the report, including a
damaged matrix column, incorrect factor position, missing terminal term,
false kernel rank, and a real Mahler relation as a positive relation control.
The following additional recipe changes exactly seed bit 17 in the input.
Choose an explicit scratch destination; the example uses the clone's
ordinary ignored scratch folder.

```sh
l781_control=tmp/l781_bad_seed.json
.venv/bin/python -I - \
  "$l781_review/assets/subject/evidence/assets/witnesses.json" \
  "$l781_control" <<'PY'
import json
from pathlib import Path
import sys

source, destination = map(Path, sys.argv[1:])
data = json.loads(source.read_text())
data["seed_hex"] = hex(int(data["seed_hex"], 16) ^ (1 << 17))
destination.parent.mkdir(parents=True, exist_ok=True)
destination.write_text(json.dumps(data) + "\n")
PY
.venv/bin/python -I -O "$l781_review/independent.py" \
  --witness "$l781_control"
```

The last command must exit 1 and report `FAIL: retained full seed`.
It is an intentional rejection, not a successful verification. The original
witness file must remain unchanged. This recipe was exercised under optimized
Python, so the observed rejection does not depend on enabled assertions.

## Reading the result

The finite computations verify exactly the domains stated in the report.
They cannot prove the all-base/order/degree theorem, which is examined by
the retained mathematical derivations. They also do not prove a value
irrationality, nonintegrality, asymptotic quality, or integer-orbit theorem.
The report's verdict is refutation-failed for the frozen conclusion; this
package makes no grading or tier assertion.
