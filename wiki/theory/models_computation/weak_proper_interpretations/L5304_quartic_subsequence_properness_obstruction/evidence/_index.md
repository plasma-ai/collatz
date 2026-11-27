---
name: theory/models_computation/weak_proper_interpretations/L5304_quartic_subsequence_properness_obstruction/evidence
desc: "Exact input and independent row reconstruction for all four quartic dual identities."
tags: []
sources: []
created: 2026-10-26T16:48:23Z
updated: 2026-10-26T16:48:23Z
---

# theory/models_computation/weak_proper_interpretations/L5304_quartic_subsequence_properness_obstruction/evidence

[[theory/models_computation/weak_proper_interpretations/L5304_quartic_subsequence_properness_obstruction/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5304_quartic_subsequence_properness_obstruction/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5304_quartic_subsequence_properness_obstruction/evidence/main.py
```

The default and `--quick` both verify the complete degree-four certificate.
The required input is `assets/quartic_certificate.json`. It records actual
finite or repeated contexts, positive integer row divisors, exact rational
nonnegative multipliers, and multipliers of the assumed higher pure-t zeros.
The input was produced by rational reconstruction of numerical LP supports;
its stored solver flags are ignored. No coefficient rows are trusted.

The checker independently counts scattered subsequences by enumerating
index subsets, reconstructs every rule difference and leading finite
difference, validates context restrictions and degree, and verifies the
four exact rational identities. The proof justifies why each leading row
is a necessary all-context inequality. The required row supports have sizes
70, 776, 778, and 773, for pure-t degrees four down to one.

Dependencies are the standard library and shared `tools` harness; arithmetic
is exact integers and `Fraction`. Runtime is on the scale of seconds.
The `--certificate` option permits a replacement input for diagnostic checks;
degree and all four cases remain mandatory. Failure is nonzero even under
`python -O`. An exact finite identity is not an independent review of the
mathematical reduction or of the whole Collatz target.
