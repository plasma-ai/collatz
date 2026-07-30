Lot A independent harness
=========================

Run from the workspace root:

```sh
python3 .fractal/main.collatz.research.verify_pinch_ess/memory/harness/lot_a/check.py \
  --depth-cutoff 65536 \
  --output .fractal/main.collatz.research.verify_pinch_ess/memory/harness/lot_a/results.json
```

The bound is explicit on the command line. The script uses only Python
integers and `fractions.Fraction`; it contains no floating-point operation and
imports nothing from the repository.

The frozen author cutoff driver scans source depths and constructs the
THEOREM-U successor; its frozen verify leg scans forward shortcut-map orbits.
This harness does neither. It Hensel-lifts the unique exponent residue modulo
successive powers of two, partitions every depth by its exact gap, generates
candidate target powers from an independently certified Archimedean bracket,
and checks the reverse target equation after a modular sieve. Thus it cannot
share a successor-construction or forward-orbit-scanning bug with either
frozen route.
