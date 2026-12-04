---
name: theory/models_computation/pair_trace/L6053_source_mass_bias/evidence
desc: "Check actual root-source masses, every physical band flux and unchanged labels on nested trees."
tags: []
sources: []
created: 2026-10-27T23:58:00Z
updated: 2026-10-28T00:12:18Z
---

# theory/models_computation/pair_trace/L6053_source_mass_bias/evidence

[[theory/models_computation/pair_trace/L6053_source_mass_bias/_index|..]]

[[theory/models_computation/pair_trace/L6053_source_mass_bias/evidence/main.py|main.py]]: ...

***

Check actual root-source masses, every physical band flux and unchanged labels on nested trees.

The entry point documents its exact finite domain in code and checks the displayed witnesses without a cached success input. Failures raise explicit errors or use Checker, including under Python -O. No independent review or infinite enumeration is claimed.

## Reproduce

Complete the source pool through 10000 for the tree reaching 7, with explicit cycle certificates for nonhits. Check 108 exact physical-cutoff identities at s=2,3 and unchanged source labels at six cuts of the original 27 orbit. Analytic tails bound the omitted source masses.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6053_source_mass_bias/evidence/main.py
```

The arithmetic is exact integer and rational arithmetic; any displayed decimals are diagnostics. Dependencies are Python and the repository's shared `tools` package. The full run normally takes less than one minute and less than 1 GiB. `--quick` uses the same finite domain. Infinite statements rely on the owning proof and are not certified by these finite checks.
