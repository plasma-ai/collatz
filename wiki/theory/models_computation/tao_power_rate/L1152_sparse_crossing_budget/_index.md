---
name: theory/models_computation/tao_power_rate/L1152_sparse_crossing_budget
title: "L1152: sparse-crossing depth budget"
desc: "Open dimension-uniform budget below n log 4 for bounded-height stopped chains with at most delta n crossings."
tags: []
sources: []
id: "L1152"
statement: "There exist epsilon in (0,1/100) satisfying the separated-triangle white-exit estimate, delta > 0, 0 < c_s < log 4, and n0 such that for every n >= n0 and primitive xi modulo 3^n, every stopped marked chain with top-height span <= 20n and at most delta n entries has sum_i (l_i-e_i) log 2 <= c_s n."
status: "open"
depends_on: []
created: 2026-10-24T10:51:25Z
updated: 2026-10-24T13:14:24Z
---

# L1152: sparse-crossing depth budget

[[theory/models_computation/tao_power_rate/_index|..]]

***

## Statement

There exist fixed $\epsilon\in(0,1/100)$, $\delta>0$, $0<c_s<\log4$ and
$n_0$ such that the following holds for all $n\geq n_0$ and every
$3\nmid\xi$. The choice of $\epsilon$ must also satisfy the separated-triangle
white-exit estimate stated in
[[../library/tao_2019_almost_all_orbits/black_triangle_geometry|Tao's geometric crossing lemmas]].
Every [[theory/models_computation/tao_power_rate/notation|stopped marked chain]] with top-height span at most
$20n$ and at most $\delta n$ entries satisfies

$$\sum_i(l_i-e_i)\log2\leq c_s n.\tag{SC}$$

## Standing

**Open.** This is a deterministic assertion about all such finite chains,
including very unlikely chains. It is not an assertion about individual
Collatz orbits. Its implication for exponential mixing is proved conditionally
in [[theory/models_computation/tao_power_rate/L1153_sparse_crossing_mixing_bridge/_index|L1153]], and that implication leads through
[[theory/models_computation/tao_power_rate/L1150_twisted_mixing_power_density/_index|L1150]] to a power density bound.
No claim that (SC) is strictly weaker than that density target has been
independently established.

[[theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget/_index|L1151]] proves the same depth bound with coefficient
$\log3+\eta$ for every fixed number of entries. Its threshold depends on
that number; it does not imply (SC).

A sufficient strengthening is that every sequence of such chains with
$R_n=o(n)$ satisfies
$\limsup n^{-1}\sum_i(l_i-e_i)\log2\leq\log3$.
Indeed, failure of (SC) for a fixed $c_s\in(\log3,\log4)$ would give
violating chains with $n\to\infty$ and $R_n/n\to0$, by a diagonal choice of
$\delta\downarrow0$. This strengthening remains open as well.

The genuine two-entry family in
[[theory/models_computation/tao_power_rate/L1155_two_crossing_resonance/_index|L1155]]
rules out the stronger error form $n\log_2 3+O(R)$ with a bounded constant
term. Its logarithmic excess does not refute (SC), which allows a fixed
linear margin. The
[[theory/models_computation/tao_power_rate/L1158_partial_conductor_countermodel/_index|partial-conductor countermodel]]
shows why geometry and all fixed-count budgets do not close the gap:
its individual corners have incompatible higher frequency digits.
It is not an actual-frequency counterexample.

## Roadmap

- [x] Identify the precise quantifier gap left by the fixed-number theorem.
- [ ] Search for an exact height-$O(n)$ family with $R_n=o(n)$ and depth sum at least $(\log4-o(1))n$.
- [ ] If a deterministic counterexample exists, replace (SC) by a probability-weighted depth bound.
- [ ] Otherwise obtain dimension-uniform arithmetic control that uses the entry order and remaining depths.

[[theory/models_computation/tao_power_rate/L1154_entry_budget_recurrence/_index|L1154]]
gives a sufficient potential criterion using only absolute top height $4n$.
[[theory/models_computation/tao_power_rate/L1157_white_mark_kernel/_index|L1157]]
offers an exact probability-weighted replacement. Neither criterion's open
uniform estimate is asserted here.

The [[research/models_computation/tao_power_rate/_index|research sketch]] explains why another isolated
fixed-dimensional case does not close this link.
