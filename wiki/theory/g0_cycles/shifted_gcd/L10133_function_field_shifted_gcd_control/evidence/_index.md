---
name: theory/g0_cycles/shifted_gcd/L10133_function_field_shifted_gcd_control/evidence
title: "Exact executable evidence"
desc: "Exact SymPy polynomial arithmetic checks two Frobenius countercycles and all 128 and 144 monic coprime pairs in the stated nonzero-derivative repair tests. Expected runtime: about ten seconds."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T18:36:03Z
---

# Exact executable evidence

[[theory/g0_cycles/shifted_gcd/L10133_function_field_shifted_gcd_control/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10133_function_field_shifted_gcd_control/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/shifted_gcd/L10133_function_field_shifted_gcd_control/evidence/main.py
```

Exact SymPy polynomial arithmetic checks two Frobenius countercycles and all 128 and 144 monic coprime pairs in the stated nonzero-derivative repair tests. Expected runtime: about ten seconds.

Default and `--quick` run the same finite checks. Arithmetic is exact,
using integers, rational numbers, and the installed SymPy where stated.
Checks use `tools.Checker` and remain active under `python -O`.
No cached success output is consumed. Required inputs resolve from this
tree; disposable products are not written. Universal conclusions rely
on the written argument, not on the number of tested examples.
