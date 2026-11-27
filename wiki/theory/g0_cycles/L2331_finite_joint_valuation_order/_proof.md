---
name: theory/g0_cycles/L2331_finite_joint_valuation_order/_proof
desc: "Complete seed-orbit closure proves the finite values; maxima over processed occurrences do not count distinct vertices."
tags: []
sources: []
created: 2026-10-26T20:22:00Z
updated: 2026-10-26T20:22:00Z
---

# theory/g0_cycles/L2331_finite_joint_valuation_order/_proof

***

Visit every odd seed $0<3v<d$. Follow its orbit from
$\operatorname{oddpart}(d-3v)$ until a previously marked vertex is reached.
At every processed vertex evaluate the valuation and the eligibility condition
$3\operatorname{oddpart}(3Y+d)\ge d$ exactly. If every seed terminates in
this procedure, their union is finite and every outgoing edge was evaluated.

The Python implementation marks every vertex. The C implementation marks
only vertices below a bitmap threshold and follows larger vertices without
marking them. A visited low vertex has already had its successor processed,
or its path is being closed into itself. Thus successful termination still
certifies closure. Large vertices may be processed repeatedly: step counts
and histogram entries count **occurrences**, not distinct elements of $S(d)$.
An excursion cap, allocation failure or overflow guard returns failure and
cannot certify a denominator. Exact arithmetic is Python integers or guarded
unsigned 128-bit integers.

There are $33332$ tested denominators. Their maximum eligible valuation is
$16$, first attained at $26777$. In addition to the order inequality, the
replay checks these witness rows:

| $d$ | $\Lambda(d)$ | $\operatorname{ord}_d(2)$ | $\max S(d)$ |
| --- | --- | --- | --- |
| 3949 | 10 | 1790 | 6372904817 |
| 4933 | 13 | 4932 | 9225173 |
| 26777 | 16 | 3347 | 1229580169 |
| 616318177 | 17 | 37 | 813986008598510213 |

The exact height values are:

| $H$ | $\Lambda(n_H)$ | $H$ | $\Lambda(n_H)$ |
| --- | --- | --- | --- |
| 1 | -1 | 2 | -1 |
| 3 | 3 | 4 | -1 |
| 5 | 4 | 6 | 3 |
| 7 | 5 | 8 | 4 |
| 9 | 7 | 10 | 6 |
| 11 | 7 | 12 | 6 |
| 13 | 9 | 14 | 7 |
| 15 | 10 | 16 | 9 |
| 17 | 10 | 18 | 9 |
| 19 | 10 | 20 | 11 |
| 21 | 13 | 22 | 12 |
| 23 | 13 | 24 | 12 |
| 25 | 14 | 26 | 13 |
| 27 | 15 | 28 | 15 |
| 29 | 18 | 30 | 17 |
| 31 | 18 | 32 | 16 |
| 33 | 17 | 34 | 18 |
| 35 | 19 | 36 | 17 |
| 37 | 23 | 38 | 20 |

Here $n_{37}=137438953471=223\cdot616318177$ and
$n_{38}=91625968981$. Their largest orbit vertices are respectively
$31678083673404717725819$ and $1574533614806688931553$.
No cardinality of the full set is inferred from the bitmap's step count.

The necessary source inequality in L2330 contradicts each height row.
For $d=616318177$, every admissible height is a positive multiple of
$37$, whereas L2017 requires $H<17$. This excludes that actual
denominator at all heights. In particular the eligible local exponent-$38$
point in L2015 is not seed-reachable at this denominator.

At height $31$, the difference-only return of L1083 has final valuation
$32$ and output $1$, which is not eligible. The computed bound $18$
excludes ordinary sources through L2017, and leaves that rational
difference control intact.
