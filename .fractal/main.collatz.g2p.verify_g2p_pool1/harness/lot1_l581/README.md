# Lot 1 / L581 independent attack harness

This harness is a verifier-owned reproduction and attack surface.  It was
executed with CPython 3.13.12 from the node-local venv; it imports only the
standard library.  Mathematical decisions use `int` and `Fraction` only.
There are no floating-point tolerances.  Each search bound is explicit on its
command line.

## Frozen input bootstrap

Run from the worktree root:

```sh
NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
python3 -m venv "$NODE/tmp/venv"
mkdir -p "$NODE/tmp/artifact"
git archive f372071c8d662b6387106d16d5453362d52dcf81 \
  math/g2_divergence/div/L581_supercritical_count_escape \
  | tar -x -C "$NODE/tmp/artifact"
```

No third-party package is installed because the dependency set is empty.

## Exact rerun commands

```sh
NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
PY="$NODE/tmp/venv/bin/python"
H="$NODE/harness/lot1_l581"
AUTHOR="$NODE/tmp/artifact/math/g2_divergence/div/L581_supercritical_count_escape"

"$PY" "$H/walk_attack.py" \
  --exhaustive-length 14 --random-cases 10000 --random-length 200 \
  --periodic-length 600 --seed 581326 --widths 0 1 2

"$PY" "$H/mechanical_attack.py" \
  --horizon 8192 --periodic-control-length 600 \
  --minimum-records 10 --minimum-last-s-floor 100

"$PY" "$H/citation_fit.py" \
  --seeds 27 703 6171 77031 --max-shortcut-steps 200000 \
  --max-odd 256 --minimum-distinct-odd 20

"$PY" "$H/scope_audit.py" \
  --author-root "$AUTHOR" --timeout-seconds 30
```

The author evidence reruns themselves are:

```sh
"$PY" "$AUTHOR/evidence/main.py"
"$PY" "$AUTHOR/evidence/capped_stream.py"
```

## Structural disjointness

The author's A-leg enumerates integer masks, bit-lifts each parity word to its
least positive integer realizer, and simulates the shortcut map.  The
`walk_attack.py` reproduction instead depth-first traverses the abstract
multiplier tree and updates exact dyadic multipliers directly.  It never
constructs an integer, invokes the shortcut map, or uses bit lifting.  Thus
realizer lifting, integer-orbit simulation, and mask-order bugs are absent from
the verifier leg; both the generation direction and the central primitive
differ.

The mechanical leg also differs: it increments powers of three monotonically
against powers of two, with no floating logarithm seed, and keeps the affine
carry by an independent recurrence.  It reports only its finite scope.

## What makes each leg fail

- `walk_attack.py`: a factor-2 crossing violation, an even-run increase, or a
  strict-count/off-by-one error exits nonzero.  The printed factor-1.4
  counterexample is a live mutation control.  The explicit `(100)^inf` prefix
  is the failing input for the theorem with nonperiodicity deleted: its
  `nu`/`S` escape does not occur.
- `mechanical_attack.py`: an off-by-one in `e(n)`, either multiplier update, or
  the carry recursion breaks an exact identity and exits nonzero.  The periodic
  `(100)^inf` input has bounded multiplier *and* bounded carry, so it falsifies
  the unsupported generic inference “bounded multiplier implies
  `Gamma -> infinity`.”
- `citation_fit.py`: a shortcut-clock shift breaks L325(c) immediately; the
  script prints that mutation witness.  Omitting the load-bearing `x_0`
  denominator from L326(iii) also fails on a printed orbit prefix.
- `scope_audit.py`: it exits nonzero if a repaired frozen artifact prints the
  declared check count, stops calling an `N <= 4096` threshold test
  “unbounded,” removes the float decision, or supplies the Gamma leg the proof
  cites.  It therefore does not pass independently of the defects.

