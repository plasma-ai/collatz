---
name: fruhwirth_2024_birkhoff_sums_that_satisfy_no_temporal
title: "Frühwirth–Hauke (2024): On Birkhoff sums that satisfy no temporal distributional limit theorem for almost every irrational"
desc: |
  For every piecewise smooth zero-mean function with a jump, almost every
  rotation number and every starting point, the Birkhoff sums of the rotation
  satisfy no temporal distributional limit theorem under any centering and
  scaling. Context for the discrepancy pages on the rotation by log2(3) in
  L526 and L527; a metric result, silent on log2(3) itself.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-04T09:21:15Z
updated: 2026-10-07T20:33:23Z
---

# Frühwirth–Hauke (2024): On Birkhoff sums that satisfy no temporal distributional limit theorem for almost every irrational

[[_index|..]]

[[fruhwirth_2024_birkhoff_sums_that_satisfy_no_temporal/fruhwirth_2024_birkhoff_sums_that_satisfy_no_temporal.pdf|fruhwirth_2024_birkhoff_sums_that_satisfy_no_temporal.pdf]]: ...

***

Lorenz Frühwirth, Manuel Hauke, On Birkhoff sums that satisfy no temporal
distributional limit theorem for almost every irrational. Annales Henri Lebesgue
7 (2024), 251-265. doi:10.5802/ahl.200.

Theorem 1.2 proves that for every piecewise smooth zero-mean function f
(Definition 1.1: differentiable off finitely many points, derivative of bounded
variation, at least one genuine jump), for Haar-almost every alpha in the torus
and for every starting point x_0, the Birkhoff sums S_N(f,alpha,x_0) of the
irrational rotation satisfy no temporal distributional limit theorem, whatever
centering A_M and scaling B_M are chosen. This sharpens the doubly metric
theorem of Dolgopyat and Sarig (Theorem A in the paper, from their 2018 paper,
over almost all pairs (alpha,x_0)) to a single metric statement, showing the
full-measure set where no such theorem holds can be taken as A x T with A of
full measure, and it strengthens their sawtooth corollary (Corollary 2.3 of
their 2020 paper); it also advances a question they posed about general
piecewise smooth f. The method avoids Fourier analysis: f is decomposed into
the sawtooth plus indicator functions (Proposition 3.1), the metric theory of
continued fractions supplies almost surely infinitely many unusually large
partial quotients with well-behaved convergent denominators (Lemma 3.4), Lemma
3.7 then identifies limit distributions along suitable subsequences, and two of
them are shown to differ. This is a quenched temporal negative result; the
introduction surveys Kesten's spatial and Dolgopyat-Sarig's annealed temporal
Cauchy limits.

Source: <https://doi.org/10.5802/ahl.200>. The file prints "Published under
license CC BY 4.0." and "This journal is a member of Centre Mersenne." on p.
265: the Creative Commons Attribution 4.0 license.

**Results.**

- Theorem 1.2: For any piecewise smooth f, almost every alpha and every x_0,
  S_N(f,alpha,x_0) with N uniform on {1,...,M} satisfies no distributional limit
  theorem for any centering and scaling.
- Definition 1.1: Piecewise smooth functions: zero mean, differentiable off
  finitely many points, derivative extending to bounded variation, with at least
  one nonzero jump.
- Remark after Theorem 1.2: The full-measure set E in Dolgopyat-Sarig's Theorem
  A can be taken as A x T with A of full one-dimensional Haar measure; the
  authors do not know whether the Fourier-analytic method of Dolgopyat and
  Sarig could be adapted to give this.
- Lemma 3.4 (and Remark 3.5): For almost every alpha there are infinitely many
  exceptionally large partial quotients, and the corresponding convergent
  denominators can be taken to have further properties; the authors suggest
  this may be of interest in itself.
- Lemma 3.7 / equation (3.2): Limit distributions of S_N(f,alpha,x_0) along
  certain subsequences, in a family comparable to the one Dolgopyat and Sarig
  found for the sawtooth.

## Bears on

**Bears on.** Context, not a consumed result. Two pages read Collatz data
through the rotation by $\log_2 3$: the
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/tail_cap_discrepancy_reduction/_index|L526 tail_cap_discrepancy_reduction lead]]
reduces the moving-tail cap (TC) to a one-sided discrepancy bound on
$\delta_r=n_r-f_r\log_2 3$ inside a strip of width 2.8443 bits about the line
of slope $\log_2 3$, and the
[[../wiki/research/spine_potential/g1_tower_kill_l527/doors/kesten_timetable_discrepancy/_index|L527 kesten_timetable_discrepancy door]]
played bounded-remainder discrepancy machinery against the deep-horn timetable
and is walled. The discrepancy of an interval under a rotation is a Birkhoff
sum of the interval's indicator minus its length, a function of the paper's
piecewise smooth class, and Theorem 1.2 shows that for almost every rotation
number and every starting point such sums satisfy no temporal distributional
limit theorem under any centering and scaling. A metric theorem says nothing
about the single number $\log_2 3$, and both pages work with deterministic
discrepancy bounds rather than limit laws, so the paper supplies the regime and
its method (the decomposition into the sawtooth and indicator functions, and
Lemma 3.4's large partial quotients) as context only. No claim or lead cites
it.
