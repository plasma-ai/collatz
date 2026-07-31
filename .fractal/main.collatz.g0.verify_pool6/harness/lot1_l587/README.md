# L587 second-cycle verification harness

This standard-library-only harness reads the commissioned artifact directly
from Git commit `f5846e4a723a0204af3de740b1ea7deb75f726ec`. It never imports or
executes candidate code. All arithmetic in the mathematical leg is Python
integer arithmetic; logarithmic bounds are converted to integer-power
comparisons.

From the repository root, with a 300-second CPU ceiling:

```sh
ulimit -t 300
python3 .fractal/main.collatz.g0.verify_pool6/harness/lot1_l587/exact_audit.py
```

The normal run prints three `PASS LEG` rows,
`AUDIT_OUTCOME=REFUTED_AS_STATED`, and `VERDICT=PASS`. “Pass” means that the
report's observations were reproduced, including its refutation surfaces; it
does not reverse the lot verdict.

The mathematical leg is structurally disjoint from the author's route:

- **Author:** recursively generated standard words, Wronskian conductor
  collapse, modular Laurent evaluation, and two-shift certificates.
- **This harness:** upper mechanical words from ceiling differences, direct
  sparse seam edits, minimal power-of-two denominator clearing, and ordinary
  integer divisibility. It uses no standard-word recursion, Wronskian identity,
  candidate normalization, or candidate code.

The three planted controls change mathematical or artifact input, not an
expected output string. Each must print a named `FAIL LEG`, end
`VERDICT=FAIL`, and exit nonzero:

```sh
python3 .fractal/main.collatz.g0.verify_pool6/harness/lot1_l587/controls/status_resolved.py
python3 .fractal/main.collatz.g0.verify_pool6/harness/lot1_l587/controls/math_fault.py
python3 .fractal/main.collatz.g0.verify_pool6/harness/lot1_l587/controls/rerun_repaired.py
```

- `status_resolved.py` removes the open-vs-closed wrap-obligation
  contradiction. The status-cross-read leg must then fail.
- `math_fault.py` replaces the \(j=4\) conductor \(7153\) by \(1\). All 24
  magnitude-two canonical rows become hits, so the direct-mathematics leg must
  fail.
- `rerun_repaired.py` models a generator that preserves `output/_index.md` and
  no longer labels Decimal-derived quantities “exact integer arithmetic
  throughout.” The rerun-integrity finding must then disappear, making that
  detector leg fail.

