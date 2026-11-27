---
name: theory/models_computation/L7700_minimum_ancestor_separation/evidence
title: "Evidence for the minimum-ancestor separation"
desc: "A fresh checked C++ enumeration and literal inverse-word replay establish the finite exclusion needed by L7700."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T03:49:07Z
---

# Evidence for the minimum-ancestor separation

[[theory/models_computation/L7700_minimum_ancestor_separation/_index|..]]

[[theory/models_computation/L7700_minimum_ancestor_separation/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L7700_minimum_ancestor_separation/evidence/main.py
```

The entry point requires `clang++` or `g++` with C++17 and unsigned
128-bit integer support. Compilation and the complete check usually take
a few seconds and about 80 MB for the resolved-state array. `--quick`
does the same full check. All products are placed under ignored `output/`.
Missing tools, arithmetic overflow, path-cap exhaustion, a hit on the
excluded target, or an unresolved source cause failure, also under
`python -O`. Exact input integers are exposed on the card and in the driver.

The finite computation is essential to
[[theory/models_computation/L7700_minimum_ancestor_separation/_proof|the reduction]].
It is an author check, not an independent mathematical review. The two
controls test whether the algorithm detects an ancestor and whether a
finite exclusion is possible; they are not generic conclusions about
other maps.
