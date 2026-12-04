---
name: theory/models_computation/pair_trace/L6056_paired_pade_criterion/evidence
desc: "Check canonical Pad\u00e9 determinants, degree-gap repairs, exact integer normalization and conservative precision."
tags: []
sources: []
created: 2026-10-27T23:58:00Z
updated: 2026-10-28T00:12:18Z
---

# theory/models_computation/pair_trace/L6056_paired_pade_criterion/evidence

[[theory/models_computation/pair_trace/L6056_paired_pade_criterion/_index|..]]

[[theory/models_computation/pair_trace/L6056_paired_pade_criterion/evidence/main.py|main.py]]: ...

***

Check canonical Padé determinants, degree-gap repairs, exact integer normalization and conservative precision.

The entry point documents its exact finite domain in code and checks the displayed witnesses without a cached success input. Failures raise explicit errors or use Checker, including under Python -O. No independent review or infinite enumeration is claimed.

## Reproduce

Check orders 1 through 8 for the deterministic irregular schedule with seed 7114, the exact fixed-shadow schedule of L6047, and square positions. Check all usable adjacent and degree-gap determinants, complete integer normalization, precision bounds and the periodic rational control.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6056_paired_pade_criterion/evidence/main.py
```

The arithmetic is exact integer and rational arithmetic; any displayed decimals are diagnostics. Dependencies are Python and the repository's shared `tools` package. The full run normally takes less than one minute and less than 1 GiB. `--quick` uses the same finite domain. Infinite statements rely on the owning proof and are not certified by these finite checks.
