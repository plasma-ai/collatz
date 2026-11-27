---
name: theory/models_computation/source_elimination/L12445_prepeak_shadow_decomposition/evidence
title: "Exact evidence for L12445"
desc: "Classifies all bounded shadow inputs, exhausts their first 24 trits, and checks the stated finite-cut mass bound."
tags: []
sources: []
created: 2026-10-29T22:55:00Z
updated: 2026-10-29T23:24:41Z
---

# Exact evidence for L12445

[[theory/models_computation/source_elimination/L12445_prepeak_shadow_decomposition/_index|..]]

[[theory/models_computation/source_elimination/L12445_prepeak_shadow_decomposition/evidence/main.py|main.py]]: ...

***

Completely classifies the shadow inputs up to 10352, exhausts all
6331 retained low-precision suffix nodes at 481 cuts, and recomputes the
44-cut exact mass with its omitted tails. Includes all four full controls.
Expected runtime below thirty seconds; no infinite-cut mass is claimed.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12445_prepeak_shadow_decomposition/evidence/main.py
```

The program uses exact integers and fractions and fails on exhausted bounds
or mismatched witnesses. It writes no files. Its mathematical scope is the
stated finite check, with the infinite bridge supplied by the proof page.
No independent verification or formal tier is claimed.
