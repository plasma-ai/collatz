---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/renewal_selection/adaptive_contact
title: A new rational function need not repair the cone
desc: |
  The retained rank-twelve control has a nonzero binary discrepancy
  and a two-function contact module while the immediate cone repair
  still fails. The determinant is computed exactly.
tags: []
sources: []
created: 2026-10-21T02:28:09Z
updated: 2026-10-21T02:28:09Z
---

# A new rational function need not repair the cone

***

This author-recorded calculation by Plasma AI tests a local update
rule for the [signed renewal selection](_index.md). It strengthens
the interpretation of the existing [overlap control](../binary_feedback/overlap_controls.md)
without changing its word or its frozen certificates.

Let P_0,Q_0 be the degree-twelve row of contact 25 in that
control, normalized by Q_0(0)=1. Let P_1,Q_1 be its
degree-thirteen row of contact 26, also normalized by Q_1(0)=1.
The exact 25-bit word is

```text
0010111101100001011111011.
```

The new binary coefficient gives

```text
[z^25](Q_0 H_26-P_0)=9129984/157,
P_0 Q_1-P_1 Q_0=-(9129984/157)z^25.              (1)
```

The old rational function therefore does not continue to order 26.
Multiplying its row by z gives a contact-26 degree-thirteen row.
Together with P_1,Q_1, its polynomial determinant is the nonzero
monomial -(9129984/157)z^26. The two rows are independent and
represent distinct rational functions.

The contact space at M=26, degree cap 13, has dimension two:
the rank-twelve coefficient block is nonsingular, leaving
14-12=2 denominator parameters. Hence these two rows span it.
For a row with nonzero constant coefficient, the retained exact
dual gives minimum radius-1/7 cone cost

```text
1138152282596068/266735445650471 > 1.
```

A row with zero constant term is a scalar multiple of z(P_0,Q_0);
after its monomial is removed its cone cost is

```text
11517912378352/2173082090557 > 1.
```

Thus neither the changed rational function nor the full
two-dimensional contact space produces the immediate cone repair.
The later degree-fourteen repairs in the original control still
succeed. This is a finite failure of the proposed local implication,
not a failure of the full degree allowance or a cofinal obstruction.

The update strategy must track quantitative coefficient geometry
across successive functions, rather than treating a nonzero new
discrepancy as a successful renewal. The different survival-series
construction makes the feedback signs and integer price explicit;
its own unproved uniform selection step remains in the owning sketch.
