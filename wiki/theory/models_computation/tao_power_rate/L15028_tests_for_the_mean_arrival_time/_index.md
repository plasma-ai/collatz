---
name: theory/models_computation/tao_power_rate/L15028_tests_for_the_mean_arrival_time
desc: |
  Finite differences at four test the asymptotic mean on
  visitors and convergence of each normalized absolute moment.
tags: []
sources: []
id: L15028
statement: |
  In the notation of L15027 the mean time to 1 among visitors
  through X is asymptotic to ln X/k if and only if
  sum_(n<=N) n |H_(n+1)-H_n|=o(ln N). Equivalently the upper
  limit of (N H_(N+1)-sum_(n=1)^N H_n)/ln N is nonpositive.
  For p>0 the conditional absolute p-th moment of time, in
  the standard normal units of L14131, tends to its normal
  value if and only if sum_(n<=N) n^p |H_(n+1)-H_n| is
  o((ln N)^(p/2)). Bounded moments correspond to big O.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14130, L14131, L15027]
created: 2026-12-24T18:00:44Z
updated: 2026-12-24T18:00:44Z
---

# theory/models_computation/tao_power_rate/L15028_tests_for_the_mean_arrival_time

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15028_tests_for_the_mean_arrival_time/_proof|_proof]]: Compare the time after landing with a truncated moment on
the heads. Summation by parts recovers the signed test.

***

**Both tests at four use finite sums and avoid the unknown
density of visitors.**

## Statement

Use the population $V$ of L15027 and its notation for $H_n$
and $\Delta_n$. For visits to $1$ the center in L14131 is
$\ln X/\kappa$ and the scale is
$(\ln 3)\sqrt{\ln X}/(2\kappa^{3/2})$. For $p,r>0$ the sum of
$n^p|\Delta_n|$ through $N$ is $o((\ln N)^r)$ if and only if
$$
 \limsup_N\frac{\sum_{n=1}^N n^p\Delta_n}{(\ln N)^r}\le0 .
$$
At $p=r=1$ these are equivalent to the mean being asymptotic
to the center. At $r=p/2$ they test convergence of the
normalized absolute moment of order $p$. None is shown small.

## Standing

[[../library/freund_2026_ordinary_collatz_trajectories/clock_moments|Freund, CLOCK_MOMENTS]]
identifies the supremum of bounded orders. This test describes
what is required at each order, including a finite endpoint.

## How to verify

Read `arrival_truncated_moment` through `arrival_mean_criterion`
in `paper/parts/p01_one_random_start/arrival_time.tex`. The
normalization in the mean test differs from the absolute first
moment in standard units.
