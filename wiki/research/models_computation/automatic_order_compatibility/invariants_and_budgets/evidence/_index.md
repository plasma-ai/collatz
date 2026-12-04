---
name: research/models_computation/automatic_order_compatibility/invariants_and_budgets/evidence
title: "Exact comparison and budget evidence"
desc: "Portable integer witnesses, complete finite products, solver cores and rational rank failures."
tags: []
sources: []
created: 2026-10-27T17:43:54Z
updated: 2026-12-04T02:12:50Z
---

# Exact comparison and budget evidence

[[research/models_computation/automatic_order_compatibility/invariants_and_budgets/_index|..]]

[[research/models_computation/automatic_order_compatibility/invariants_and_budgets/evidence/main.py|main.py]]: ...

***

Run from the repository environment:

```sh
uv run --no-sync python wiki/research/models_computation/automatic_order_compatibility/invariants_and_budgets/evidence/main.py
```

The entry point uses Python integers and fractions and three Z3 integer
infeasibility checks. Full and quick modes have identical coverage, normally
under one minute. It checks 9840 bounded-level witness pairs, all 14365
170-prefix separator conflicts, the exact small graph maximum, the 7-state
and 58-state invariant products, all 1653 single-pair folds of the latter,
the two dense feature balances, and all four state-dependent fitted ranks
and their first failures. The solver cores are rebuilt; they are not
independently certified proof objects. Timeouts or failed checks return
failure, including under optimized Python.

The two quotient tables are consumed from L7710 by corpus path. The
191-source packet remains with the min-plus construction. The assets here
are defining integer and rational witnesses, not cached success records.
Disposable solver outputs go only to ignored `output/`. Discovery helpers
accept explicit destinations; the theorem checks run through `main.py`.
No test proves global convergence or a general automatic-order obstruction.
