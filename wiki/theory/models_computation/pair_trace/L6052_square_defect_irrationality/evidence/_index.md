---
name: theory/models_computation/pair_trace/L6052_square_defect_irrationality/evidence
desc: "Check square-defect markers, all original coordinate guards and exact Pad\u00e9 valuation and height."
tags: []
sources: []
created: 2026-10-27T23:58:00Z
updated: 2026-10-28T00:12:18Z
---

# theory/models_computation/pair_trace/L6052_square_defect_irrationality/evidence

[[theory/models_computation/pair_trace/L6052_square_defect_irrationality/_index|..]]

[[theory/models_computation/pair_trace/L6052_square_defect_irrationality/evidence/main.py|main.py]]: ...

***

Check square-defect markers, all original coordinate guards and exact Padé valuation and height.

The entry point documents its exact finite domain in code and checks the displayed witnesses without a cached success input. Failures raise explicit errors or use Checker, including under Python -O. No independent review or infinite enumeration is claimed.

## Reproduce

Check the square-defect markers, repetitions at starts below 2000 and periods 1 through 512, twelve full original coordinate guards, and Padé orders 1 through 12 with independent exact remainder evaluation. A geometric rational control must have zero remainder.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6052_square_defect_irrationality/evidence/main.py
```

The arithmetic is exact integer and rational arithmetic; any displayed decimals are diagnostics. Dependencies are Python and the repository's shared `tools` package. The full run normally takes less than one minute and less than 1 GiB. `--quick` uses the same finite domain. Infinite statements rely on the owning proof and are not certified by these finite checks.
