# Independent compositions harness

These verifier-owned programs attack the frozen commit
`30cb19ae82bde6635850e2bb28df26d5979295f3`.  They require only Python's
standard library.  All decision paths use integers or `fractions.Fraction`;
there is no floating-point sign decision and `log2(3)` is not evaluated by a
floating-point routine.

From the worktree root, after extracting the frozen artifact at the path named
by the report, rerun:

```sh
nice -n 15 python3 .fractal/main.collatz.port.verify_compositions/report/harness/verify_l315.py \
  --artifact-root .fractal/main.collatz.port.verify_compositions/tmp/artifact \
  --max-k 3000000 \
  --output .fractal/main.collatz.port.verify_compositions/report/harness/l315_result.json
nice -n 15 python3 .fractal/main.collatz.port.verify_compositions/report/harness/verify_l568.py \
  --output .fractal/main.collatz.port.verify_compositions/report/harness/l568_result.json
nice -n 15 python3 .fractal/main.collatz.port.verify_compositions/report/harness/mutation_audit.py \
  --artifact-root .fractal/main.collatz.port.verify_compositions/tmp/artifact \
  --output .fractal/main.collatz.port.verify_compositions/report/harness/mutation_result.json
python3 .fractal/main.collatz.port.verify_compositions/report/harness/check_report.py
```

Expected terminal lines are `L315 INDEPENDENT HARNESS: PASS`, `L568
INDEPENDENT HARNESS: PASS`, a JSON object with `"all_killed": true`, and
`REPORT AND HARNESS CONTRACT: PASS`.

## Structural disjointness

- L315 author route: greedy integer band scan plus a shift-and-square
  fixed-point screen whose candidate collar is set with floating displays.
  Verifier route: positive rational series for `ln 2` and `ln(4/3)`, certified
  rational quotients for every logarithmic endpoint, a 300-bit interval scan,
  and exact powers only for the rigorously isolated boundary candidates.  The
  logarithm source, interval propagation, and selection direction differ, so a
  shift-and-square or floating-collar omission cannot be shared.
- L568 author route: full-period coset walks with offset tables.  Verifier
  route: CRT inverse equations, direct label-residue buckets, and forward
  label exponentiation into residue sets.  No discrete logarithm table is
  built; agreement on exact counts cannot share an offset-table indexing bug.

## Inputs that make legs fail

The mutation audit actually runs five such inputs: inversion of the cross-rung
filter, replacement of the exact non-singleton stopping fiber, a sign error in
the CRT inverse, replacement of the collision label 27, and corruption of the
budget-zero reach count.  Each must terminate nonzero.  The main scripts also
name further failing inputs in their JSON `failing_inputs` objects.

`verify_l315.py` deliberately finds and records one valid non-(LC) reduction
collision, so the (LC) hypothesis is attacked from its failing side rather
than merely sampled where it holds.  Its `nonsingleton_stopping_counterexample`
leg records the permanent tight-ladder plateau `E_1(0)={0,1}`; the leg's
printed "REFUTATION" conclusion was withdrawn on audit — the plateau is not a
finite stopping certificate (valid dropping extensions exist at every depth),
the leg checks plateau-permanence only, and it needs replacement at re-pose.
