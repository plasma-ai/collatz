# L588 second-cycle verification harness

This standard-library-only harness reads the commissioned artifact directly
from Git commit `f5846e4a723a0204af3de740b1ea7deb75f726ec`. It never imports or
executes candidate code. Every mathematical comparison is an exact Python
integer comparison.

From the repository root, with an explicit tree-under-test root and a
300-second CPU ceiling:

```sh
ulimit -t 300
python3 .fractal/main.collatz.g0.verify_pool6/harness/lot2_l588/exact_audit.py --root .
```

The normal run prints three `PASS LEG` rows,
`AUDIT_OUTCOME=REFUTED_AS_STATED`, and `VERDICT=PASS`. “Pass” means that the
report's observations were reproduced, including its exact refutation surface;
it does not reverse the lot verdict.

The mathematical reproduction is structurally disjoint:

- **Author:** starting-integer-first odd-orbit iteration plus a continued-
  fraction/logarithm certificate.
- **This harness:** positive compositions are enumerated first; each word's
  unique odd residue class is solved by modular inversion of
  `3^j x + rho == 2^c (mod 2^(c+1))`, then lifted above `X_w`. The literal odd
  map is used only to cross-check the independently generated class. This
  shares neither the author's start enumeration nor its logarithm machinery.

The three controls change mathematical or artifact input, not an expected
output string. Each must print one named `FAIL LEG`, end `VERDICT=FAIL`, and
exit nonzero:

```sh
python3 .fractal/main.collatz.g0.verify_pool6/harness/lot2_l588/controls/drop_frame.py --root .
python3 .fractal/main.collatz.g0.verify_pool6/harness/lot2_l588/controls/word_modulus.py --root .
python3 .fractal/main.collatz.g0.verify_pool6/harness/lot2_l588/controls/coverage_repaired.py --root .
```

- `drop_frame.py` removes the repaired \(x>X_w\) scope in the audit model; the
  exact \(x=1\) witness then attacks the first-descent sentence.
- `word_modulus.py` solves word residues modulo \(2^c\) instead of the exact
  \(2^{c+1}\); the word-first reproduction must detect wrong valuation words.
- `coverage_repaired.py` changes the keeper index's advertised control count
  from three to the runner's literal four. The reproducibility-note
  refutation then disappears, so that detector leg must fail.
