---
name: theory/models_computation/tao_power_rate/L15029_positive_series_at_square_times
desc: |
  One prescribed odd count along square dates tests each
  moment at four. Order zero detects a logarithmic moment.
tags: []
sources: []
id: L15029
statement: |
  Take n=A m^2 with fixed positive integer A and integers
  k=beta n+O(1), 1/2<beta<=5/8. Sum 1/x over positive x<=2^n
  having k odd departures in n shortcut steps to obtain R_m.
  Require also T^n x<=2 for R_m^V. For p>0 the sum of
  m^(2p-1) R_m converges iff the p-th head moment in L15027
  is finite for all starts. For R_m^V the corresponding
  criterion uses visitors only and holds for 1/2<beta<log_3 2.
  At p=0 the visitor series converges, while the full series
  converges iff sum_z ln(1+t(z))/z over all heads is finite.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14130, L15027, L15028]
created: 2026-12-24T18:00:44Z
updated: 2026-12-24T18:00:44Z
---

# theory/models_computation/tao_power_rate/L15029_positive_series_at_square_times

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15029_positive_series_at_square_times/_proof|_proof]]: Count nearby landing dates for a late head. For the upper
bound sum the local estimates on a block of squares.

***

**At order zero the visitor series converges. The full series
converges exactly when the logarithmic head moment is finite.**

## Statement

For $t$ the first time at $1$ put $V=\{x:t(x)<\infty\}$.
Use the two sums in the statement, with $x$ always positive.
For fixed $p>0$ use the head moment
$\sum_{z\in P,\ z\text{ a head}}t(z)^p/z$ with $P$ all starts
or $P=V$, respectively.

The mean arrival time among visitors has the asymptotic
of L15028 if and only if $\sum_{m\le M}mR_m^V=o(\ln M)$.
Bounded $R_m^V$ implies $t(x)=O(x^2)$ on $V$.

## Standing

[[../library/freund_2026_ordinary_collatz_trajectories/series|Freund, SERIES and SPIKES]]
gives the common exponent and the individual implication
under a bound for the full sum. Here a bound on $R_m^V$ suffices.
The fixed-order statements include a finite critical order.
Finiteness at such an order is not asserted.

## How to verify

Read `arrival_square_series` and `arrival_square_spike` in
`paper/parts/p01_one_random_start/arrival_time.tex`. The checks
in `paper/checks/elementary_checks.py` verify the small inputs
used to include the upper slope $5/8$.
