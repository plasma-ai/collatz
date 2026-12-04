---
name: theory/g0_cycles/shifted_gcd/L10132_three_residual_cylinder_exclusions/evidence
title: "Exact executable evidence"
desc: "The checker replays the ten complete rejecting leaves and the retained partial covers using exact affine arithmetic. It verifies all cylinder coverage and endpoint interfaces; unresolved leaves remain unresolved. Expected runtime: about a minute."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T18:36:03Z
---

# Exact executable evidence

[[theory/g0_cycles/shifted_gcd/L10132_three_residual_cylinder_exclusions/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10132_three_residual_cylinder_exclusions/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/shifted_gcd/L10132_three_residual_cylinder_exclusions/evidence/main.py
```

The checker replays the ten complete rejecting leaves and the retained partial covers using exact affine arithmetic. It verifies all cylinder coverage and endpoint interfaces; unresolved leaves remain unresolved. Expected runtime: about a minute.

Default and `--quick` run the same finite checks. Arithmetic is exact,
using integers, rational numbers, and the installed SymPy where stated.
Checks use `tools.Checker` and remain active under `python -O`.
No cached success output is consumed. Required inputs resolve from this
tree; disposable products are not written. Universal conclusions rely
on the written argument, not on the number of tested examples.
