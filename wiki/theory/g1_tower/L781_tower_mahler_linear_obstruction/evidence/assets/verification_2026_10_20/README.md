# Reproduce the frozen L781 grading evidence

The grade is [report.md](report.md). The unchanged original review and its
entire ten-file delivery are preserved under [assets/review](assets/review/README.md).
That directory retains its original relative layout. Its
[provenance map](assets/review/assets/subject/provenance.json) identifies the
six exact mathematical subject snapshots and their permitted source cuts.

The mathematical keeper is
[assets/review/independent.py](assets/review/independent.py), the exact frozen
reviewer program. It uses Python 3.11 or later and only the standard library.
Its sole external data input is the complete retained
[witnesses.json](assets/review/assets/subject/evidence/assets/witnesses.json).
The specification and finite ranges are in its source and the two reports.
No cached success output, prior process, local archive, or repository package
is needed for this independent reconstruction.

## Ordinary-clone reconstruction

Keep this directory intact. From an ordinary repository clone with its
existing Python environment, set `l781_grade` to the directory containing
this README. For example, if it is filed at the following location:

```sh
l781_grade=wiki/theory/g1_tower/L781_tower_mahler_linear_obstruction/evidence/verify/grade
.venv/bin/python -I -S "$l781_grade/assets/review/independent.py"
.venv/bin/python -I -S -O "$l781_grade/assets/review/independent.py"
```

The path is a filing example, not an assertion that filing has occurred.
Both runs should exit zero, reconstruct the entire finite domain, and reject
all 18 internal controls. Without optional producer-output comparison, the
keeper reports 5,388 predicate evaluations including controls. Expected
quantities include matrix rank 325, determinant 60,338 modulo 65,521,
positive-control rank 73, all 4,096 first length-12 factor positions, and
the exact residue/kernel/pd/quality diagnostics in the report.

The keeper uses one thread, less than 1 GiB of memory, and approximately one
to three minutes on a typical workstation. These are bounded implementation
expectations, not hardware-independent timing promises. `-S` disables site
initialization for this stdlib-only reconstruction; neither a repository
editable installation nor its import closure is needed.

The actual grading executions used the commission's required isolated runner,
not the literal lines above. They exercised the same unchanged keeper in
default mode without producer output and in optimized mode with a fresh
producer comparison. The latter added 21 comparison predicates. The grade
does not claim to have launched these post-filing paths or a separate direct
standalone process.

## Process-level negative input

The additional [make_bad_seed.py](make_bad_seed.py) script implements the
frozen review's mutation recipe: change only bit 17 of the `seed_hex` field.
It refuses to replace its input. Choose an explicit scratch destination:

```sh
l781_bad=tmp/l781_grade_bad_seed.json
.venv/bin/python -I -S "$l781_grade/make_bad_seed.py" \
  "$l781_grade/assets/review/assets/subject/evidence/assets/witnesses.json" \
  "$l781_bad"
.venv/bin/python -I -S -O "$l781_grade/assets/review/independent.py" \
  --witness "$l781_bad"
```

The final command must exit 1 with `FAIL: retained full seed`. An exit of zero
is a failure of this negative control. The grading execution reproduced that
rejection under optimization through its mandated runner. The corrupted copy
is disposable; the original witness remains exact.

The 18 built-in controls are already executed by either successful default
run. They cover the seed and residue, telescope and quality, factors and
kernels, carry mutation/deletion, finite pd padding, tower thresholds, signed
groups, modulus primality, a damaged matrix column, and a false relation on
geometric support. Their precise altered objects or false boundaries are
listed in both reports.

## Producer comparison and evidence boundaries

The original producer is retained unchanged at
[assets/review/assets/subject/evidence/main.py](assets/review/assets/subject/evidence/main.py).
It depends on the repository's `tools.Checker` and parser runtime. The grader
replayed it twice against the supplied frozen runtime: default and optimized
`--quick`, each with 2,963 checks and identical mathematical output.
Its historical unisolated source-path examples were superseded by the
commissions and are not the required independent reproduction route.

The keeper's optional `--compare-author PATH` accepts a **fresh** producer
JSON and adds comparisons after reconstructing its own objects. It is not
required for the standalone warrant. `--output PATH` writes a disposable
summary; no later successful run is warranted by that summary alone.
Exact private replay commands, environment/runtime custody, identity records,
and historical isolation evidence accompany the private handoff separately;
they are not public mathematical inputs or substitute success certificates.

The grade assesses the original program, its inputs, and the review; it does
not introduce a second independent theorem review or an implementation audit
of Python. The finite computations do not establish the all-base/order/degree
theorem, which rests on the retained proof and adversarial derivations.
Neither the proof nor these checks yield seed irrationality/nonintegrality,
asymptotic quality, H1/DIV*/realizer, infinite automaticity/normality, or an
integer-orbit conclusion.
