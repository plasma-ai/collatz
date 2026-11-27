---
name: research/spine_potential/g1_tower_kill_l527/trace_contact_balance/boundary_fibers/finite_tests
desc: "Exact finite cheap-family counterexamples, leading lattices and certified complete top-fiber price intervals."
tags: []
sources: []
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T15:45:00Z
---

# research/spine_potential/g1_tower_kill_l527/trace_contact_balance/boundary_fibers/finite_tests

***

All computations use the retained primitive-field realization, integer or
rational python-flint arithmetic, and the complete pair metric. The
[[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/boundary_fibers/evidence/_index|entry point]] reconstructs the full kernel and
checks the held witnesses. Logs below are approximate; the certificates
and comparisons are exact. No basis prefix is described as true minima.

## Cheap selections and planted roots

The first j=3k+23 reduced-basis rows in norm order, at k=3,4,5, have
j=32,35,38 and maximal log norms 2.713133,9.296835,31.305938. Their
own-top minor gcd is 2, and common residual degrees are 14,0,0.
Their full modular ranks are j at both 3 and5, while the complete Toeplitz
rows keep full row rank. At k=3 the nested common residuals are monic up
to sign; at k=4,5 they are constant from the third selected row onward.
The complete nested residuals are recomputed in ignored output.

For the contrary family, reconstruct K_(h-1), take j-1 low-grade rows,
and choose U of grade h-1 whose top is nonzero modulo a. The family
consists of U, XU and U+(BX-A)V for the other selected rows, followed by
removing complete integer coefficient contents. It has full rank j modulo
a and polynomial rank two modulo a, but all evaluated vectors are nonzero
and collinear. Every contact coefficient is checked.

| k | j | a | max log full norm | residual degree | v_a I_tau | v_2 I_0 |
|---|---|---|---|---|---|---|
| 3 | 32 | 3 | 40.766861 | 15 | 24 | infinity |
| 3 | 32 | 5 | 58.455991 | 15 | 24 | infinity |
| 4 | 35 | 3 | 50.489526 | 1 | 26 | 34 |
| 4 | 35 | 5 | 69.651001 | 1 | 26 | 36 |
| 5 | 38 | 3 | 76.553801 | 1 | 28 | 36 |
| 5 | 38 | 5 | 97.188673 | 1 | 28 | 37 |

At k=4,5 the common primitive residual is exactly BX-A. At k=5 even
(j+1) times each family's maximal norm is <=2^105, while the explicit
L11744 height allowance H(k,k+19) is >=105 (approximately 108.596319).
The elementary saturated-basis bound therefore still fits that allowance.
This says nothing about an optimal or canonical selection. Replacing BX-A
by BX+A at k=5 makes both boundary tests fail while actual separation
holds; the common primitive residual is exactly BX+A.

## Leading coordinates and reversal

The conditional leading lattice d Z^2+Z(m_1,n_1) has determinant d.

| k | log2 d | reduced leading log lengths | largest continued-fraction quotient | cheap/full top index |
|---|---|---|---|---|
| 3 | 35.594880 | 17.064883,18.535694 | 22 | 2,2 |
| 4 | 266.512379 | 133.040009,133.491153 | 2688 | 2,2 |
| 5 | 1554.338790 | 775.605063,778.734118 | 1623 | 2,2 |

Joint column primitivity over composite d follows from the unit determinant
of H. A small projected point still needs a full integral lift. Reversal is
checked on all 32,35,38 selected rows and planted pairs, including the
involution, every contact coefficient, full norm distortion, and the exact
residual identity on selected crosses. The source changes, and the clock
root is transported to its reciprocal.

## The two fixed top fibers

HNF supplies the tops (1,1),(0,2). Exact nearest-plane reduction in the
complete kernel of the top map preserves them. Full coefficient content is
one; the leading cross is 2. Both clocks and both original sign offsets are
checked after complete specialized content removal.

| k | raw log lengths | reduced log lengths | ternary margins, either sign | five margins, either sign |
|---|---|---|---|---|
| 3 | 1.953445,1.729716 | 1.953445,1.729716 | 155,20 | -267,-393 |
| 4 | 21.935013,19.127829 | 9.268986,9.049558 | 1423,1404 | -2997,-3024 |
| 5 | 147.057915,147.057915 | 32.335204,32.340125 | 9056,9056 | -8458,-8459 |

The exact orthogonal cost identity retains the real-lift term and every
rounding term. Real minimum log norms for the two fibers are approximately
(0.616421,1.031090), (3.405095,1.170365), (5.609318,1.836000).
The ratios of rounding squared cost to the uniform nearest-plane squared
radius are (0.053294,0.028749), (0.350911,0.258945), (0.437559,0.440554).
The latter observations do not exhibit an asymptotic gain from rounding.

## Intrinsic lower certificates

Retained dual integer coordinates certify the following intervals for the
logarithm of the COMPLETE affine-fiber minimum. These are bounds, not a
closest-vector computation.

| k | fiber | lower log norm | upper log norm |
|---|---|---|---|
| 3 | (1,1) | 0.869828 | 1.953445 |
| 3 | (0,2) | 1.214600 | 1.729716 |
| 4 | (1,1) | 5.230864 | 9.268986 |
| 4 | (0,2) | 5.198616 | 9.049558 |
| 5 | (1,1) | 27.603430 | 32.335204 |
| 5 | (0,2) | 27.732007 | 32.340125 |

At k=5 exact integer comparisons give 2^55 below each certified squared
minimum and 2^65 above each constructed squared norm. A better reduction
therefore saves fewer than five bits at that order. The strongest selected
dual witnesses have log norms -28.609040,-28.790910 and phase distances
0.498059,0.479997. All tested reduced dual basis rows have nonintegral
phases: 52/52,56/56,60/60 for each fiber. This does not classify every
short dual vector.

The rational phase character orders have log2 values
(215.030085,215.030085), (855.584037,856.584037), and
(3645.487074,3645.487074). The pointwise transference theorem pays no
factor equal to this order. The witnesses furnish lower bounds for its
phase supremum, not the missing cofinal upper bound.
