---
name: theory/models_computation/pair_trace/L6054_original_pair_content/evidence
desc: "Check complete original pair content and the guarded three-row nonvanishing counterexample."
tags: []
sources: []
created: 2026-10-27T23:58:00Z
updated: 2026-10-28T00:12:18Z
---

# theory/models_computation/pair_trace/L6054_original_pair_content/evidence

[[theory/models_computation/pair_trace/L6054_original_pair_content/_index|..]]

[[theory/models_computation/pair_trace/L6054_original_pair_content/evidence/main.py|main.py]]: ...

***

Check complete original pair content and the guarded three-row nonvanishing counterexample.

The entry point documents its exact finite domain in code and checks the displayed witnesses without a cached success input. Failures raise explicit errors or use Checker, including under Python -O. No independent review or infinite enumeration is claimed.

## Reproduce

Follow odd starts 3 through 127 and 2815 to their certified cycles. Recheck every complete rational clearing word, all 6156 nonzero pair coefficient rows, 105 zero evaluations, the three-row witness at original 27 and its sign-separated repair. Retain the 3x-1 cycle as a zero-evaluation control.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6054_original_pair_content/evidence/main.py
```

The arithmetic is exact integer and rational arithmetic; any displayed decimals are diagnostics. Dependencies are Python and the repository's shared `tools` package. The full run normally takes less than one minute and less than 1 GiB. `--quick` uses the same finite domain. Infinite statements rely on the owning proof and are not certified by these finite checks.
