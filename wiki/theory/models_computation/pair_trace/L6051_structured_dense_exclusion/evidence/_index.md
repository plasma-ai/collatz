---
name: theory/models_computation/pair_trace/L6051_structured_dense_exclusion/evidence
desc: "Check Fibonacci and Thue-Morse coded repetitions and exact positive margin slopes."
tags: []
sources: []
created: 2026-10-27T23:58:00Z
updated: 2026-10-28T00:12:18Z
---

# theory/models_computation/pair_trace/L6051_structured_dense_exclusion/evidence

[[theory/models_computation/pair_trace/L6051_structured_dense_exclusion/_index|..]]

[[theory/models_computation/pair_trace/L6051_structured_dense_exclusion/evidence/main.py|main.py]]: ...

***

Check Fibonacci and Thue-Morse coded repetitions and exact positive margin slopes.

The entry point documents its exact finite domain in code and checks the displayed witnesses without a cached success input. Failures raise explicit errors or use Checker, including under Python -O. No independent review or infinite enumeration is claimed.

## Reproduce

Check eight Fibonacci image levels and ten Thue-Morse levels on finite fixed-point prefixes of 30000 and 65536 letters, the stated shifts, zero-gap coding and exact positive slope inequalities.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6051_structured_dense_exclusion/evidence/main.py
```

The arithmetic is exact integer and rational arithmetic; any displayed decimals are diagnostics. Dependencies are Python and the repository's shared `tools` package. The full run normally takes less than one minute and less than 1 GiB. `--quick` uses the same finite domain. Infinite statements rely on the owning proof and are not certified by these finite checks.
