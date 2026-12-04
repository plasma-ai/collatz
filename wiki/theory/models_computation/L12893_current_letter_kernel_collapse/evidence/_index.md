---
name: theory/models_computation/L12893_current_letter_kernel_collapse/evidence
title: "Evidence for L12893"
desc: "Exact current-letter elimination, native ranges and literal shifts."
tags: []
sources: []
created: 2026-10-30T00:33:13Z
updated: 2026-10-30T00:40:51Z
---

# Evidence for L12893

[[theory/models_computation/L12893_current_letter_kernel_collapse/_index|..]]

[[theory/models_computation/L12893_current_letter_kernel_collapse/evidence/main.py|main.py]]: ...

***

The proof reduces all powers to two binary-sum cases and derives their
finite q ranges, 0..4 and 4..8. The entry point checks every resulting
normalized row, all offset equations, native positivity, the scalar-shift
identity and exactly the three smooth endpoint cases. At those endpoints
it checks equality with zero, one or two source steps at every adjacent
pair. Values immediately outside each derived range fail native positivity.

This validates the explicit algebra, not a search over longer contexts.
The exact ordinary scalar guard is consumed from L12888 at its recorded
author standing. No independent verification or unrestricted context
classification is claimed.

Run from the repository root in the prepared project environment:

```sh
uv run --no-sync python wiki/theory/models_computation/L12893_current_letter_kernel_collapse/evidence/main.py
```

The only dependencies are the project `tools` package and Python's
standard library. Arithmetic is integer and exact Fraction arithmetic;
the full check normally takes less than two seconds. The standard
`--quick` flag does not reduce this small domain. Failure produces a
nonzero exit, including under `python -O`. The check writes no artifacts.
It awards no independent tier and does not certify L526.
