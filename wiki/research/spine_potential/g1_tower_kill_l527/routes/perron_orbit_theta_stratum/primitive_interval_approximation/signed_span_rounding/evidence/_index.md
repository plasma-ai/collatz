---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/signed_span_rounding/evidence
title: Exact controls for signed span rounding
desc: |
  Fixed binary contact spaces test width-preserving rounding, loss
  of a Bernstein cone face, integer weight membership and literal
  valuation. A bounded signed model guards the depth hypothesis.
tags: []
sources: []
created: 2026-10-21T07:50:00Z
updated: 2026-10-21T08:03:37Z
---

# Exact controls for signed span rounding

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/signed_span_rounding/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/signed_span_rounding/evidence/main.py|main.py]]: ...

***

The deterministic [entry point](main.py) checks finite controls for
the [conditional rounding and literal composition](../_index.md).
Its 57 predicates concern the fixed inputs specified below; they do
not supply a good real direction for every binary word. The proof
on the owning page carries the general implication. All work is
author-recorded by Plasma AI.

## Inputs and checked clauses

For a constant binary word c_i=1, use the integer contact rows
(z^i,(1-z)z^i), 0<=i<L, all of height one. The normalized
target is proportional to ((1-2z)^(L-1),(1-z)(1-2z)^(L-1)).
Each target and resulting rounded row is checked against every
order-M contact coefficient, the full joint height bound, exact
evaluation width and the finite numerator estimate.

At M=4, L=2 and q=1/5 the target norm is three and the scale
is 256. The rounded row is

```text
P=85-171z, Q=85-256z+171z^2,
Bernstein coordinates of Q=(85,84,-1).
```

Thus rounding leaves the cone while retaining the width required
by the new signed consumer. Requiring the rounded Bernstein
coordinates to remain nonnegative would incorrectly reject it.

At the finite parameters n=6, d=12, k=64, D=3^12 and x=2^17,
take M=86, L=53. The span has 53 independent height-one
generators. The rounded row passes width gamma/2 with gamma=4^(-L)
and the coefficient-price bound, but fails the stronger inequality
|Q(q)|>N(Q)(2q)^M/(1-2q). This distinguishes the two consumers.
The length 86 exceeds the available logarithmic-depth plateau at
n=6. This case tests the general polynomial lemma at the displayed
q and degree cap, not a fitting window of that infinite word or
the eventual height contradiction. It does not assert an asymptotic
separation between the two uniform suppliers.

The mixed word has coefficients

```text
c=(1,1,1,2,2,2,4,8,16,32,32),
P=z-z^2-z^3-2z^5-2z^6, Q=z-2z^2, L=6.
```

The code checks all binary ratios and contact equations. The
normalized weights are exactly (0,4,-4,0,0,0,0). Each integer
matrix row annihilates those weights. Converting back multiplies
both polynomials by c_7=8, whose cost and unchanged width are
checked. At d=6, q=2^7/3^6, setting the terminal value to zero
defines a finite rational cylinder. Its homogenized literal
integer is integral, nonzero, divisible by x^M and bounded by
the stated coefficient-height expression. A unit mutation breaks
that precision. This finite cylinder supplies no infinite fixed
denominator premise.

Finally, the constant-depth rational value -665/601 satisfies
the affine recurrence at d=6 and lies in (-2,0). Its denominator
exceeds 2^6 and its comparison value equals itself. This control
prevents width alone from being treated as signed nonvanishing
without the unbounded exact depths and fixed-denominator argument.
The two escaping real components are also tested at 1/3 and -7/3.
Changing a numerator constant in the contact controls is detected.

## Execution and limits

From the repository root:

```sh
uv run --no-sync python -B -O wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/signed_span_rounding/evidence/main.py
```

Default and `--quick` run the same 57 predicates using exact integers
and rational numbers, with one python-flint thread. The program reads
no data files and writes no files; all input formulas and tuples are
retained in the entry point. It uses the shared Checker and parser;
the [runtime manifest](assets/runtime_closure.json) names the repository
modules observed at execution and the environment files. Its external
arithmetic dependency is python-flint from the pinned project environment.
Expected execution is under one second. Failed obligations exit nonzero
also under optimized Python.

These controls test the construction and its boundaries. They neither
prove uniform affordable-span width nor discharge any whole-plateau
rank-two selector, arbitrary DIV*/TENDING extension, or L527.
