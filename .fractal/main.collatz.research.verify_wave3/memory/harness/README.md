# verify_wave3 independent harness

These four programs are fresh verifier legs for the artifact frozen at
`db7d3fb5d358295e5e49e1f8e8e678aa54331423`.  They import no code from the
frozen artifact or the repository.  Mathematical comparisons use Python
integers and `fractions.Fraction`; no floating-point comparison is used.

From the repository root, rerun all passing and deliberately failing inputs:

```sh
sh .fractal/main.collatz.research.verify_wave3/memory/harness/run_all.sh \
  .fractal/main.collatz.research.verify_wave3/tmp/venv/bin/python
```

Or run the passing legs separately:

```sh
PY=.fractal/main.collatz.research.verify_wave3/tmp/venv/bin/python
$PY .fractal/main.collatz.research.verify_wave3/memory/harness/lot_a/verify_transport.py
$PY .fractal/main.collatz.research.verify_wave3/memory/harness/lot_b/verify_drift.py
$PY .fractal/main.collatz.research.verify_wave3/memory/harness/lot_c/verify_floor.py
$PY .fractal/main.collatz.research.verify_wave3/memory/harness/lot_d/verify_endpoint.py --max-word-length 17
```

Disjointness:

- Lot A: the frozen census loops over exponent triples separately for every
  offset; this leg heap-generates and deduplicates the \(2,3\)-semigroup once,
  then scans offsets in reverse.  Its beta census is a direct Cartesian
  enumeration and its order certificates strip factors from the composite
  order rather than using primewise certificates.
- Lot B: the frozen scripts evaluate modular inverse-power formulas directly;
  this leg classifies fan modes from determinants, generates powers of two by
  repeated doubling, and clears negative \(2\)- and \(3\)-powers before
  comparing integers.
- Lot C: the frozen scripts enumerate prefixes in both parity-to-residue and
  seed-to-parity directions; this leg enumerates neither.  It derives each
  residue multiplicity in \([0,2^A)\) by quotient/remainder and sums those
  formulas over the sheet.
- Lot D: the frozen driver searches the two seed lifts and replays the orbit
  for every prefix.  This leg propagates a shared endpoint state graph once per
  prefix, selecting the lift from endpoint parity.

Each program prints `LOT_X_DISJOINT_PASS` only after all default checks pass.
`run_all.sh` also supplies one content mutation per lot and fails if any
mutation survives.
