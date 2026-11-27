---
name: theory/models_computation/annular_gluing/L5728_terminal_padding/evidence
title: "Terminal valuation padding gives infinite source certificates \u2014 evidence"
desc: "Deterministic exact replay of the declared finite inputs, without a uniform-coverage or independent-verification claim."
tags: []
sources: []
created: 2026-10-27T13:02:34Z
updated: 2026-10-27T13:16:09Z
---

# Terminal valuation padding gives infinite source certificates — evidence

[[theory/models_computation/annular_gluing/L5728_terminal_padding/_index|..]]

[[theory/models_computation/annular_gluing/L5728_terminal_padding/evidence/main.py|main.py]]: ...

***

The entry point selects L5728 in the shared
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/_index|source-height evidence driver]].
The terminal_progressions group checks the nine combinations of
y=3,27,1723519 and z=1,3,17 at K=A+1. It recomputes each finite base
orbit, exact padded endpoint, cumulative valuation, allowed-time
inequality and both rank guards. The native terminal identities are
also checked. The general K,z family is the algebraic theorem, not an
extrapolation of these nine inputs.

All tests use integer or Fraction arithmetic. The default is the full
declared finite scope, with no reduced-range mode. Failed obligations
produce nonzero exit status, including under Python optimization.
Expect less than a minute and below 2 GiB for this selection.

The driver uses the repository tools.Checker harness and the public
source-height and unit-carry helpers listed by the shared evidence page.
It reads no private path, discovery log, cached success or external source.
Outputs go to ignored output/ or the supplied --outdir.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5728_terminal_padding/evidence/main.py
```
