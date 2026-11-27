---
name: theory/models_computation/annular_gluing/L5726_exit_height_descent/evidence
title: "Ordinary height descent at the first horizon exit \u2014 evidence"
desc: "Deterministic exact replay of the declared finite inputs, without a uniform-coverage or independent-verification claim."
tags: []
sources: []
created: 2026-10-27T13:01:28Z
updated: 2026-10-27T13:16:09Z
---

# Ordinary height descent at the first horizon exit — evidence

[[theory/models_computation/annular_gluing/L5726_exit_height_descent/_index|..]]

[[theory/models_computation/annular_gluing/L5726_exit_height_descent/evidence/main.py|main.py]]: ...

***

The entry point selects L5726 in the shared
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/_index|source-height evidence driver]].
The deep_sources group replays twelve explicit source integers, their
complete allowed windows, first actual rank drops, minimal observed
envelope prefixes, exit states, native controls and the separate Q32 guard
calibration. The principal counterexample is 51173735510107. The other
sources and the supporting-record counterexamples are listed on the
linked research page; no discovery search is required. The supporting
boundary_profiles and integer_profiles groups, selected by L5725 or the
full shared driver, additionally check the rank bit lengths and splice.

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
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5726_exit_height_descent/evidence/main.py
```
