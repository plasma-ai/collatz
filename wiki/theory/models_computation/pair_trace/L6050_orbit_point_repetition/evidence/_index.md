---
name: theory/models_computation/pair_trace/L6050_orbit_point_repetition/evidence
desc: "Check forward and backward orbit-point divisibility, dense-factor scope and signed controls."
tags: []
sources: []
created: 2026-10-27T23:58:00Z
updated: 2026-10-28T00:12:18Z
---

# theory/models_computation/pair_trace/L6050_orbit_point_repetition/evidence

[[theory/models_computation/pair_trace/L6050_orbit_point_repetition/_index|..]]

[[theory/models_computation/pair_trace/L6050_orbit_point_repetition/evidence/main.py|main.py]]: ...

***

Check forward and backward orbit-point divisibility, dense-factor scope and signed controls.

The entry point documents its exact finite domain in code and checks the displayed witnesses without a cached success input. Failures raise explicit errors or use Checker, including under Python -O. No independent review or infinite enumeration is claimed.

## Reproduce

For each of 3x+1, 3x-1 and 5x+1, check starts 1 through 255 for 90 steps, repetition starts 0 through 59 and periods 1 through 14. Check the explicit dense-factor exception too.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6050_orbit_point_repetition/evidence/main.py
```

The arithmetic is exact integer and rational arithmetic; any displayed decimals are diagnostics. Dependencies are Python and the repository's shared `tools` package. The full run normally takes less than one minute and less than 1 GiB. `--quick` uses the same finite domain. Infinite statements rely on the owning proof and are not certified by these finite checks.
