# research/g0_cycles/shared_integer_values/weighted_thresholds/balanced_cuts/evidence/util

Exact numerator, gcd, Bezout and balanced row-kernel reduction helpers used by the evidence entry point.

`arithmetic.py` reconstructs closed rational sources and checks the
balanced module and sparse cut identities. `reduction.py` constructs
the coefficient vector using exact floor/ceiling rounding and verifies
balance, value, individual coordinate bounds and the uniform bound.
They are implementation helpers; run the owning `evidence/main.py`
for the complete retained check.
