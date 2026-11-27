---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/local_forms
title: "Full primitive prices of adaptive local forms"
desc: "Exact finite crossover and a bounded-order barrier distinguish the open growing-order problem from early positive gains."
tags: []
sources: []
created: 2026-10-27T20:58:32Z
updated: 2026-10-27T23:16:45Z
---

# Full primitive prices of adaptive local forms

***

For $m_j=j+1+\epsilon_j$, let $C_j=\sum_{i<j}\epsilon_i$, $q=8/9$,
$z=128/243$. The [[theory/models_computation/burst_compression/L4467_no33_accelerated_series/_index|accelerated source]]
satisfies

$$1+S_2=F_\epsilon(z)=\sum_{j\ge0}q^{\binom j2+C_j}z^j.$$

The unmodified Gaussian form fails immediately: at n=1 with
$\epsilon_0=0,\epsilon_1=1$, $Q_1=1-qX$ leaves coefficient $q^2-q$
at degree two. Solve instead, at degrees M>=n,

$$\sum_{k=1}^nR_kq^{-ki+k(k+1)/2+C_{M+i-k}-C_{M+i}}=-1,
\quad 1\le i\le n,\qquad Q_k=q^{kM}R_k.$$

This local system depends on 2n bits. Form P by truncating QF at M,
evaluate both at z, clear every denominator and divide their full gcd.
Singular systems with Q(0)=1 are recorded as singular, not as impossibility
of other approximants. H below is the actual primitive height; V is the
exact two-adic error valuation. For Thue--Morse perturbations:

| M | n | bits(H) | V | V-bits(H) |
| ---: | ---: | ---: | ---: | ---: |
| 40 | 8 | 3197 | 3823 | 626 |
| 80 | 12 | 11893 | 13371 | 1478 |
| 160 | 16 | 44309 | 47799 | 3490 |
| 320 | 24 | 172943 | 180015 | 7072 |
| 640 | 32 | 673127 | 682471 | 9344 |
| 1280 | 48 | 2668901 | 2655063 | -13838 |
| 1800 | 48 | 5211508 | 5137543 | -73965 |

The normalized primitive R vector alone has bit heights 300,7639,18037,
60111 at (40,8),(320,24),(640,32),(1280,48). At M=20,n=7,
the polynomial cofactor vector after its full polynomial gcd has degrees
12,34,64,56 for a pure ramp, alternating bits, Thue--Morse, and the
retained binary sample respectively. The last two determinant orders at
q=1 are 6, against 21 for the pure ramp. These finite observations
suggest a substantial cofactor price, but prove neither a universal cubic
lower bound nor failure of every unbounded sequence of orders.

[[theory/models_computation/burst_compression/L4469_bounded_order_pade_barrier/_index|L4469]] proves the exact
bounded-order obstruction: for a fixed finite set of normalized local
solutions, the primitive height retains a factor $3^{M^2-O(M)}$ while
the valuation is $3M^2/2+O(M)$. Exhausting all local bit patterns for
n=1,2,3 at M=512 gives largest gain lower bounds -17993,-18069,-16537.
Four of the sixteen n=2 patterns are singular. At M=128,n=3 a positive
58-bit gain still occurs, illustrating why a finite hump is insufficient.

The rectangular repair uses more coefficients than local vanishing equations.
[[theory/models_computation/burst_compression/L4470_uniform_rectangular_certificate/_index|L4470 gives its uniform quadratic bound and nonzero evaluation]], while
[[theory/models_computation/burst_compression/L4471_rectangular_evaluation_rank/_index|L4471 gives rank-two evaluation of the full kernel]]. The remaining
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/_index|short source-avoiding selection]] needs a quantitative bound beyond the
first minimum. This table and the bounded-order theorem do not refute that
repair. Any moved window must still pay the original-source price. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/weighted_perturbations|structural tests]] constrain possible
ways to obtain such a bound.
