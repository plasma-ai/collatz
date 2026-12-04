---
name: theory/models_computation/L12892_reset_padding_bound/evidence
title: "Evidence for L12892"
desc: "Complete reduced padding domains and unique numerator decoding."
tags: []
sources: []
created: 2026-10-30T00:33:13Z
updated: 2026-10-30T00:40:51Z
---

# Evidence for L12892

[[theory/models_computation/L12892_reset_padding_bound/_index|..]]

[[theory/models_computation/L12892_reset_padding_bound/evidence/main.py|main.py]]: ...

***

The entry point rebuilds B_4,B_8,B_12,B_16 and every reduced domain from
its defining integer inequality. It checks the five displayed all-padding
failures, all four specified slopes on 5^r for 1<=r<=16, and the joint
core 5 1^g 555 for 0<=g<=64 at the four displayed slopes. The claimed
negative cases contain no positive decoded word; height is not a filter.
Every positive decode reconstructs its numerator and both counts.

The ten retained L12891 target words provide decoder round trips. The
entry point reads their asset by a path relative to itself. The additional
16806 words of lengths 1..5, letters 1..7, ending outside 1 calibrate the
valuation inequality; the proof establishes it for all words. The finite
domains yield all-padding conclusions only through that proof. No larger
internal gap, unlisted slope or height impossibility is certified.

Run from the repository root in the prepared project environment:

```sh
uv run --no-sync python wiki/theory/models_computation/L12892_reset_padding_bound/evidence/main.py
```

The only dependencies are the project `tools` package and Python's
standard library. Arithmetic is integer and exact Fraction arithmetic;
the full check normally takes less than two seconds. The standard
`--quick` flag does not reduce this small domain. Failure produces a
nonzero exit, including under `python -O`. The check writes no artifacts.
It awards no independent tier and does not certify L526.
