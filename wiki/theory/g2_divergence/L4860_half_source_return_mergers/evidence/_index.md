---
name: theory/g2_divergence/L4860_half_source_return_mergers/evidence
title: Actual half-source returns and original mergers — evidence
desc: Exact arithmetic checks and their finite mathematical scope.
tags: []
sources: []
created: 2026-10-27T14:20:00Z
updated: 2026-10-27T14:42:01Z
---

# Actual half-source returns and original mergers — evidence

[[theory/g2_divergence/L4860_half_source_return_mergers/_index|..]]

[[theory/g2_divergence/L4860_half_source_return_mergers/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4860_half_source_return_mergers/evidence/main.py
```

The entry point recomputes the four edge guards and affine identities,
the q=28/29 expansion threshold and prefix minima, and 90 actual original
pairs over 30 choices of r and finite q lists. It recomputes the full
original price and merger, including the empty-list r>=9 floor.
Signed and quinary substitutions have nonzero return defects. The
complete paired histories of 27, 1819 and 23547 verify the actual
merger and opposite-cycle-phase controls in the linked research sketch.
The
infinite-language conclusion is proved from forced finite prefixes and
the explicit token run bounds; it is not established by sampling.
The run normally takes a few seconds.

Full and quick modes perform the same checks. Python integers and Fraction
are exact; the repository Checker records explicit failures, including under
optimization. All required words and inputs are encoded in the program.
It reads no private paths, external assets, cached results or discovery logs,
and writes no output file. This is author evidence, not independent review.
