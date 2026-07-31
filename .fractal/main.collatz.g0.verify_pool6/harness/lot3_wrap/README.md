# Wrap-transport batch verification harness

This standard-library-only harness reads the commissioned artifact directly
from Git commit `f5846e4a723a0204af3de740b1ea7deb75f726ec`. It neither imports nor
executes candidate code. Every load-bearing arithmetic comparison uses exact
Python integers or `Fraction`; the harness also detects the candidate horizon
sampler's floating-point inventory literals as a dossier-surface defect.

From the repository root, with an explicit tree-under-test root and a
300-second CPU ceiling:

```sh
ulimit -t 300
PYTHONDONTWRITEBYTECODE=1 python3 .fractal/main.collatz.g0.verify_pool6/harness/lot3_wrap/exact_audit.py --root .
```

The normal run prints four `PASS LEG` rows,
`AUDIT_OUTCOME=REFUTED_AS_STATED`, and `VERDICT=PASS`. “Pass” means that the
report's observations were reproduced, including its exact artifact
refutation surfaces; it does not reverse the lot verdict.

The transport reproduction is structurally disjoint:

- **Author:** two continued-fraction ladder words, cyclic perturbation rows,
  a constant-time modular update, and a four-case normalizer.
- **This harness:** every positive word over `{1,2,3,4}` through seven letters
  is generated word-first and every cut is checked by two direct concatenation
  identities. For the base census, a generic prefix-height change
  `E'_i-E_i=-d_0+d_i` computes the *integer* rho value before reduction; all
  5,026 seam-zero rows are then reconstructed literally. The four normal-form
  cases are recovered by sparse-monomial grouping rather than imported or
  called from the candidate.

The four controls change mathematical or artifact input, not an expected
output string. Each must print exactly one named `FAIL LEG`, end
`VERDICT=FAIL`, and exit nonzero:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 .fractal/main.collatz.g0.verify_pool6/harness/lot3_wrap/controls/swap_transport.py --root .
PYTHONDONTWRITEBYTECODE=1 python3 .fractal/main.collatz.g0.verify_pool6/harness/lot3_wrap/controls/drop_pair_last_case.py --root .
PYTHONDONTWRITEBYTECODE=1 python3 .fractal/main.collatz.g0.verify_pool6/harness/lot3_wrap/controls/corrupt_region.py --root .
PYTHONDONTWRITEBYTECODE=1 python3 .fractal/main.collatz.g0.verify_pool6/harness/lot3_wrap/controls/repair_manifest.py --root .
```

- `swap_transport.py` exchanges the transport multipliers.
- `drop_pair_last_case.py` deletes the `(q-1,0)` wrap case.
- `corrupt_region.py` changes the fixed-cut H2 region multiplier from 596 to
  595, breaking its recorded factor derivation and card match.
- `repair_manifest.py` replaces the stale frozen manifest in the audit model
  by a manifest of the committed Python engines; the refutation detector must
  then stop firing.
