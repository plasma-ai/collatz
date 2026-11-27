---
name: theory/models_computation/annular_gluing/L5014_finite_rank_cutoff/_proof
title: "Finite reduction and exact core computation"
desc: "Increasing-start dynamic programming reduces the cutoff check to eleven full-horizon exceptions and exact core ranks."
tags: []
sources: []
created: 2026-10-26T15:00:00Z
updated: 2026-10-26T15:00:00Z
---

# Finite reduction and exact core computation

***

This is an author-recorded computational proof of the [claim](_index.md).
The [entry point](evidence/main.py) recomputes the following finite data;
no cached success record is an input.

For odd starts \(3\le n<3080830\), increasing in order, follow the
exact orbit until its first odd address smaller than \(n\). The stored
suffix at that address supplies the remaining valuation to 1. Each
descent is found within the explicit guard; exhaustion makes the check
fail. Induction therefore proves the stored total valuation \(D(n)\)
to 1. Values are checked before storage in a 32-bit array; trajectory
integers themselves have unbounded precision.

At \(a(n)\ge2\),
[[theory/models_computation/annular_gluing/L5007_finite_horizon_defect/_index|L5007 rules out a positive defect]].
At \(a(n)=1\) and \(D(n)\le H_{16}(n)\), the original horizon
contains the entire path to 1. After 1 the scaled walk decreases by 1
per step, so no shifted horizon can discover a larger walk maximum.
Thus \(X_{16}(n)=0\) in this case too. Exactly eleven starts need the
remaining test \(a(n)=1,D(n)>H_{16}(n)\); their complete original and
shifted horizons all give zero defect and immediate rank descent.
Every comparison is exact. The largest \(D(n)\) is 353, at 3064033;
the largest intermediate state in the enumeration is 207572633873.

The sixteen exact local ranks at odd \(n\le31\) have maximum
\(27^{10}2^{168}\), and exact integer powers give

\[
3080829^{10}\le27^{10}2^{168}<3080830^{10}.
\]

A failure of \(P_{16}\) must therefore start at an odd
\(m\ge3080831\). Its original rank is at least \(m^{10}\), which
exceeds every core rank. A visit to the core within the shifted window
would be a strict rank drop. Hence such a failure avoids the core.
No claim about larger integer windows is inferred from the census.
