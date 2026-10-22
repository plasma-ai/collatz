# Reconstructing the contract grade

The [report](report.md) grades the entire frozen L765 review **PASS as an
adverse examination**. Its whole-proof disposition is **proof defective;
statement unresolved**. This package supplies no acceptance or tier for L765.

Read [findings.md](findings.md) for the mathematical scrutiny,
[isolation.md](isolation.md) for the independent exposure ruling, and
[read_depth.md](read_depth.md) for examined and unexamined material. The
original fifteen-file reviewer delivery is retained unchanged under
[reviewed/](reviewed/report.md). The grade does not rewrite that report.

## Portable mathematical evidence

From this delivery directory, an ordinary clone or extracted copy can run:

```sh
python3 -I -B reviewed/independent_check.py
python3 -I -B reviewed/control_check.py
```

These keepers use only the Python standard library, locate inputs relative to
their own files, write no files and require no network. Retain the whole
`reviewed/` directory when moving them. The exact input is
[reviewed/assets/inputs.json](reviewed/assets/inputs.json); no previous result
cache or private revision is a mathematical input.

The full independent run performs 132 explicit checks at 16,384 bits. It uses
an 80-value recurrence window and compares twenty word blocks with a
twenty-two-block finite future. Its three inputs and observed truncations are:

| Case | Initial \(W\) | Initial \(N\) | Full carrier terms | Quick carrier terms |
| --- | --- | --- | --- | --- |
| witness | \(30,35,41,48,56\) | \(40,47,55,64,75\) | 39 | 25 |
| double | \(60,70,82,96,112\) | \(80,94,110,128,150\) | 34 | 21 |
| nonproportional | \(301,350,410,480,560\) | \(400,470,550,640,750\) | 24 | 11 |

The matrix, initial certificate rows and carrier columns are also explicit in
the input. All other values are recomputed. The full future/compared letter
counts are respectively 1171/849, 2342/1698 and 11710/8490.

A quick run uses 2,048 bits, with the same recurrence and block windows:

```sh
python3 -I -B reviewed/independent_check.py --quick
```

Quick mode is a smaller prefix calculation, not a replacement for the full
precision check. The literal first block, negative seed and normalization
factor are fixed conventions. The carrier calculation keeps the extra
\(N_0\) bits needed for division by \(2^{N_0}\).

The control runner performs optimized quick calculations and requires all
eleven deliberate faults to exit 1 at their named obligations. It then
requires an unmutated calculation to exit 0. The faults are determinant,
polynomial, primitive, matrix, rows, cone, sign, normalization, carrier_shift,
tail and clearance. Their exact mutations are retained in the code; a crash
at another obligation does not count as detection.

For example, both of these commands must fail with exit 1:

```sh
python3 -I -B -O reviewed/independent_check.py --quick --fault normalization
python3 -I -B -O reviewed/independent_check.py --quick --fault clearance
```

The clearance fault's witness is block 0, time 2. No relied-on mathematical
check disappears under `-O`.

The independent keeper uses reverse affine composition, polynomial-ring
exponent generation, interval maxima, fraction-free elimination, graph paths
and polynomial gcds. The frozen report identifies the supplied driver's
different routes and the bug classes these alternatives address. Both routes
still share the stated mathematical conventions and finite horizons.

## Supplied program and runtime

The exact supplied driver is
[reviewed/assets/author_main.py](reviewed/assets/author_main.py). Its full
replay gave 44/44 checks at 16,384 bits; its optimized quick replay gave 44/44
at 2,048 bits. It requires the declared shared runtime, unlike the standalone
keeper. The [unchanged reviewer directions](reviewed/README.md) give its
ordinary prepared-clone invocation and explicitly limit coverage of later
tooling changes.

The current sealed examination executed every supplied program through its
commissioned safe launcher with the exact frozen runtime. The private custody
bundle retains that runtime, the launcher policy, exact commands and execution
receipts. An old launcher's machine-specific path is historical evidence, not
a portable executable instruction.

The shared-checker control deliberately submits \(1=0\). With an authorized
runtime directory containing the `tools` package, its portable form is:

```sh
python3 -I -B -O reviewed/checker_failure.py --runtime DIRECTORY_CONTAINING_TOOLS
```

The expected result is the named failed obligation and exit 1. During this
grade that behavior was reproduced through the safe launcher. A blind
examination must use its own allowed runtime and launcher; these general rerun
directions do not override its commission.

## Infinite arguments and source limits

The scaling counterexamples are fully specified in
[reviewed/source_counterexamples.md](reviewed/source_counterexamples.md) and
independently scrutinized in [findings.md](findings.md). Their conclusions
follow from exact height identities and finite fibers of nonconstant
characters, not a finite search.

The review's three [derivations](reviewed/derivations.md) retain the infinite
cone, spectral, functional and positional arguments. The arithmetic derivation
remains conditional on the two named imported results. Their separate original
proofs are absent and are not supplied by this package.

The primary source locations and permitted section boundaries are recorded in
the report and reading-depth account. Exact supplied source transports and
exposure witnesses are preserved privately for authorized custody; they are
not public mathematical prose. No full-paper reading or later source
correction is claimed.

The finite programs do not prove transcendence, an infinite future maximum or
a published theorem. Conversely, the adverse source finding is not a
counterexample to the L765 statement. These limits remain part of the grade
when the package is moved or filed.
