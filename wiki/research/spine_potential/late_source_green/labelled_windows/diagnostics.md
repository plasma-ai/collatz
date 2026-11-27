---
name: research/spine_potential/late_source_green/labelled_windows/diagnostics
desc: "Finite Fourier, ancestry, cost-moment and original-price controls with explicit truncation and arithmetic limits."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/spine_potential/late_source_green/labelled_windows/diagnostics

***

All figures below are diagnostics from the
[[research/spine_potential/late_source_green/labelled_windows/evidence/_index|re-runnable finite evidence]].
Integer orbit decisions, source labels, guards and symbolic boundaries are
exact. Fourth roots, cost sums, FFTs and reported ratios are floating point.
None is an infinite bound or a certified enclosure.

## Linked boundaries and retained controls

For every residue through h=14 the checker independently follows the two
paths in T^h(2^h+r)=3^o_h(r)+T^h(r). It also compares finite original-time
inventories before and after splitting at h and 2h. The retained sources
include 13,20,27,31,703,63728127,193750432677795965819 and moving all-odd
sources through exponent 128.

The heads from 27,31,63728127 leave respectively 57,54,330 terms beyond
2h. Their later boundaries cannot be discarded. The first half descents
occur at times 65,62,380 respectively.

For the original m=3^J-1 and the new center
n=(3^(J+2)+13)/128 after seven steps, the original incoming price is
v(m)(9/128)^(1/4). At J=3,35,67,99,131, the displayed center's head has
sigma=1,51,1,8,1 and h=1,51,102,153,203. None of these centers is late
at h. This is a finite observation; later heads of those original sources
remain. The canonical coasting checks cover all 14 rows at (5,8,13) and
all 61 at (41,65,60); their sigma<=h property has the analytic proof in
[[theory/spine_potential/L8959_labelled_second_window_bounds/_index|the second-window theorem]].

## Fourier measures

The test computes z(n)=T^h(n) modulo 2^j, separately for all n in B_h and
the actual survivors sigma(n)>h. Weights are flat, v, and v lambda_h^s.
No complete-b outgoing Fourier law is computed.

| h | measure | maximum nonzero mode at j=8 | at j=h |
| --- | --- | --- | --- |
| 12 | all, flat | 0.09972 | 0.44727 |
| 20 | all, flat | 0.00587 | 0.59613 |
| 12 | all, v | 0.16175 | 0.46401 |
| 20 | all, v | 0.01288 | 0.57944 |
| 12 | late, v lambda_h^s | 0.20366 | 0.21552 |
| 20 | late, v lambda_h^s | 0.03059 | 0.13761 |

At h=20 the late v-weighted sources have second-window odd fraction
0.49803. For the 290 late sources with v_3(n+1)>=5 the corresponding
weighted fraction is 0.49517. This does not establish independence.
[[theory/spine_potential/L8960_full_window_fourier_concentration/_index|Whole-band full-window concentration]]
has an analytic proof, with a different scope from the late measures.

## Complete heads with finite original ancestry

Set M=2097151 and b_M=sum_j Q^j(v 1_[1,M]). Every tested source through
M completes its first half descent, with maximum duration 231. Descending
propagation through D(n)<=n/2 includes all completed ancestry from these
original sources. Independent source-by-source propagation through 1024
checks the ordering. Sources above M are absent.

The moments below are normalized by b_M(B_k); L is the complete late cost
of each tested head.

| k | sum b_M L | sum v L | normalized moment 3/2 | normalized moment 2 |
| --- | --- | --- | --- | --- |
| 4 | 11.03275 | 3.57272 | 55.1551 | 561.1239 |
| 8 | 2.22670 | 0.76926 | 12.4888 | 67.2583 |
| 12 | 0.97628 | 0.32294 | 14.6243 | 116.8639 |
| 16 | 0.34832 | 0.14130 | 13.4151 | 128.0552 |
| 18 | 0.18099 | 0.09237 | 12.8329 | 128.8717 |
| 20 | 0.05852 | 0.05852 | 11.6146 | 120.2985 |

In the top band b_M=v because all incoming ancestors exceed M. That
equality is a truncation effect. At k=20 the top 1 percent by L carries
0.9566 percent of b_M mass and 55.50 percent of its late cost.

The [[theory/spine_potential/L8961_half_descent_ancestry_tail/_index|omitted-ancestry theorem]]
bounds the missing cost by a constant times max_(B_k)L,
2^((k+1)/4) and M^(-1/2). With the diagnostic maxima, the resulting
sizes for these six bands are 2.60,2.55,16.01,72.24,231.98,404.62.
They mostly exceed the measured charges. These are assessments of the
bound's size, not rigorously enclosed complete-b totals.

The moment first tests also retain each original source's price through
every completed reset on 2^J-1 and 3^J-1, for J=3,5,9,17,33,65,129.
At p=2 the largest normalized single-original charge in each panel occurs
at J=5, at head 31 or 121 respectively, with base-2 log ratios 8.28483
and 8.36197. At J=129 the largest log ratios are -83.18660 and
-139.08365. These finite values do not determine an asymptotic bound.

## Pointwise cost census

The complete source bands k=4,...,22 are retained. Put E2 equal to the
maximum log_2(lambda_t)/k over h<=t<min(2h,sigma), Eall the same over the
whole late head, R=max L(n)/n^(1/4), and
U=2^(-5k/4)sum_(B_k)L(n), a FLAT-weight statistic.

| k | E2 | Eall | R | U |
| --- | --- | --- | --- | --- |
| 10 | 0.6605 | 0.8454 | 25.3775 | 0.50223 |
| 16 | 0.7371 | 0.8386 | 22.0106 | 0.11842 |
| 18 | 0.8083 | 0.8598 | 40.0936 | 0.07641 |
| 20 | 0.7359 | 0.7907 | 34.6114 | 0.04724 |
| 22 | 0.7299 | 1.0053 | 30.4595 | 0.03051 |

These data neither prove a uniform subcritical pointwise bound nor refute
one with an unspecified constant. They do not justify a claim that every
finite-window or pointwise repair fails.
