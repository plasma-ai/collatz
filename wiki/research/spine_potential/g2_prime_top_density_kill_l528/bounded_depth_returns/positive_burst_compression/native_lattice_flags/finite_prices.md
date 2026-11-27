---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/native_lattice_flags/finite_prices
title: "Finite native prices and failed inexpensive suppliers"
desc: "Exact finite spans, coordinate-index splits, balance tests and determinant samples without asymptotic extrapolation."
tags: []
sources: []
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T15:45:00Z
---

# Finite native prices and failed inexpensive suppliers

***

Use the native definitions in the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/native_lattice_flags/_index|construction]]. Thue--Morse
means $\epsilon_j$ is the parity of the binary digit sum of $j$, starting
at zero. The period-ten word is $(1010010101)^\infty$. The anchor is
$18n$ if strict and otherwise $18n+1$.

## Full kernels and top quotients

The table gives rounded descriptive logarithms. The executable decisions
use integer kernel identities, exact Gram determinants, gcds of maximal
minors and integer height comparisons. An LLL span upper bound is not
an equality for a successive minimum.

| Word, order, anchor | $\log_2\operatorname{covol}\Lambda$ | Found span sup height, bits | Exact top coordinate index $h$ |
| --- | ---: | ---: | --- |
| TM, 6, 108 | 468.683 | 110.947 | $3^{70}$ |
| TM, 12, 217 | 3854.126 | 408.920 | $3^{258}$ |
| TM, 18, 325 | 13199.272 | 944.638 | $3^{596}$ |
| TM, 24, 432 | 31546.142 | 1699.080 | $3^{1072}$ |
| TM, 32, 576 | 75027.093 | 3027.278 | $3^{1910}$ |
| P10, 18, 325 | 12899.518 | 954.147 | $3^{602}$ |
| P10, 24, 433 | 30711.673 | 1692.740 | Not used in the index comparison |

The full period-ten kernel at $n=9,M=163$ also has a paid span, with
covolume log $1599.725$ and found sup-height log $240.914$. Each listed
span is below $R_n$. The exact quotient real factor is at most two in
each of the six rows displaying an index; it is very close to one in
the larger examples. The universal assertions suggested by these
observations are false by
[[theory/models_computation/burst_compression/L11449_native_flag_shortcut_counterexamples/_index|L11449's small strict windows]].

Two inexpensive suppliers fail on concrete inputs. The full covolume
already exceeds $R_{12}$ on TM $n=12$, although a paid full span exists.
A shifted shorter-kernel construction produces two primitive generators
at TM $n=6$ and $12$ whose shifts span the full kernel. The first generator
has height logs $328.908$ and $3004.943$ respectively; the latter exceeds
$\log_2R_{12}=2763.639$. These are finite measurements, not a theorem
of cubic asymptotic growth. The validated finite construction is restricted
to these TM orders; no assertion about equal-degree generator cases is used.

A coordinate flag can also end badly. On TM $n=18$, remove actual columns
$22,21,20,23,19,18,17,16,15,24,14,25,13,26,12,11$ in that order.
The remaining nineteen-column kernel has rank one and covolume larger
than $R_{18}$. Its log is approximately $8132.0$ against an allowance
of $6214.226$. This explicit flag fails to supply a paid span; it does
not lower-bound the last minimum of the original full kernel.

## Stop before the rank-one tail

Let $K$ be an exact saturated basis of the first $m$ columns' kernel,
$r=m-n$, and $\Delta^2=\det(KK^t)$. If $l^2$ is the smallest exact
Gram--Schmidt squared length, every nonzero lattice vector has length
at least $l$: its last nonzero coefficient in the ordered basis supplies
that orthogonal component. Minkowski's second theorem gives

$$\lambda_r^{(2)}\le r^{r/2}\Delta/l^{r-1},$$

using the cube of side $2/\sqrt r$ inside the Euclidean unit ball.
The evidence compares the square of this bound with $R_n^2/(n+1)$ and
each top-flag quotient square with the same threshold. Therefore
[[theory/models_computation/burst_compression/L11448_native_coordinate_index/_index|the flag lifting bound]] pays the
whole rational span at every named case below.

| Word, $n,m$ | Covolume bits | First-minimum lower bound, bits | Euclidean span bound, bits | $\log_2R_n$ |
| --- | ---: | ---: | ---: | ---: |
| TM, 12, 20 | 2703.443 | 337.840 | 350.564 | 2763.639 |
| TM, 18, 30 | 8951.573 | 745.708 | 770.292 | 6214.226 |
| TM, 24, 40 | 21041.010 | 1314.812 | 1350.832 | 11045.047 |
| TM, 32, 53 | 48738.905 | 2320.474 | 2375.541 | 19633.173 |
| P10, 18, 30 | 8642.308 | 720.007 | 743.742 | 6214.226 |
| P10, 24, 40 | 20228.731 | 1264.075 | 1299.607 | 11045.047 |

Gram--Schmidt bounds can vary with the reduced basis. The printed table
is descriptive; saturation and every paid comparison are checked afresh.
No extrapolation of the observed defect or growth rate is used.

Constant zero at orders $12,18,24$, constant one at $18$, periods $01$
and $0011$ at $18$, and deterministic binary seeds $11,29$ at $18$ are
also tested at $m=\lfloor5n/3\rfloor$. All have paid found spans.
The zero and one cases refute the tight inequality
$\log_2\Delta/r-\log_2\lambda_1\le n$; they are nevertheless paid by
[[theory/models_computation/burst_compression/L11450_constant_window_paid_spans/_index|the explicit constant-window construction]].
Neither these counterexamples nor favorable random cases establish an
asymptotic balance law with an unspecified constant.

## Determinant cancellation tests

All strict local windows at orders $2,3,4$ number $6,48,384$. Every
maximal minor is tested. Separated alternating columns have exact
extremal two-adic and three-adic valuations in all of them; the strict
truncated alternating columns have exact two-adic valuation. General
minors can have cancellations, either sign, or be zero.

A separate deterministic diagnostic uses three contiguous column sets
and 150 sorted random sets at each order, with seed one. The numbers
of exact extremal valuations among these 153 tested sets are:

| Word, order | Two-adic exact | Three-adic exact |
| --- | ---: | ---: |
| TM, 12 | 78 | 27 |
| P10, 9 | 96 | 47 |
| TM, 18 | 60 | 14 |

These overlapping sets are diagnostics, not independent statistical
samples. The valuation excesses have the one-sided signs implied by
the ultrametric inequality. No linear bound on their size is proved.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/native_lattice_flags/evidence/_index|evidence description]] gives the exact domains,
reconstruction commands and distinction between full and quick coverage.
