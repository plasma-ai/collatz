# Tschakaloff verifier harness

`verify_tschakaloff.py` is the non-author reproduction leg. It uses only the
Python standard library and imports no frozen-artifact module.

Its route is structurally disjoint from the author's principal scripts:

- \(R_n\)'s coefficients are explicit sums over subsets of
  \(\{1,\ldots,n\}\), not iterative polynomial multiplication;
- \(T_q(z)\bmod 2^K\) uses a multiplicative modular term recurrence, not
  Fraction exponentiation;
- finite tape sums use one common denominator over a directly generated
  position set, not a forward carry or bit-array recurrence;
- all parameter seeds are verifier-chosen and absent from the author's form
  grids.

Reproduce in a local scratch virtual environment:

```sh
python3 -m venv .fractal/main.collatz.verify_tschakaloff/tmp/verify-venv
.fractal/main.collatz.verify_tschakaloff/tmp/verify-venv/bin/python \
  .fractal/main.collatz.verify_tschakaloff/harness/verify_tschakaloff.py
```

Three deliberately false inputs must return `overall_pass=False` and a
nonzero status:

```sh
for mutation in wrong_mersenne wrong_valuation reverse_certificate; do
  .fractal/main.collatz.verify_tschakaloff/tmp/verify-venv/bin/python \
    .fractal/main.collatz.verify_tschakaloff/harness/verify_tschakaloff.py \
    --mutation="$mutation"
done
```
