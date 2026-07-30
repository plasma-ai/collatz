Lot B independent harness
=========================

Run from the workspace root:

```sh
python3 .fractal/main.collatz.research.verify_pinch_ess/memory/harness/lot_b/check.py \
  --max-seed 10000 --max-w 4 --step-cap 1000 \
  --output .fractal/main.collatz.research.verify_pinch_ess/memory/harness/lot_b/results.json
```

Every search bound is explicit. The script uses only Python integers and
`fractions.Fraction`; it imports nothing from the repository.

The frozen Lot B artifact is a corpus-side algebraic derivation and contains no
evidence script at the pin. This reproduction starts instead from real
shortcut-map parity runs, brute-forces every proper subsum on each distinct
observed chain, and independently compiles the full symbolic exponent lattice
before computing its rational rank and checking all recovery identities. A
bridge-sign mutation and a constant-offset mutation demonstrate that the two
legs can fail.
