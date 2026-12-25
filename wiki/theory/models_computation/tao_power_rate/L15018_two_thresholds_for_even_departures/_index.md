---
name: theory/models_computation/tao_power_rate/L15018_two_thresholds_for_even_departures
desc: |
  A lower bound on even departures at the critical slope
  characterizes polynomial height. Above the critical slope
  the largest possible slope is attained and is the least
  even proportion among finitely many cycles.
tags: []
sources: []
id: L15018
statement: |
  Take T(2v)=v and T(2v+1)=3v+2 on positive integers. For n>=0,
  E_n(x) counts the even T^r x with 0<=r<n. Let S(x)=sup_{n>=0}
  T^n x and let t(x) be the first time to 1, infinite on a miss.
  For real c let B(c) mean that some K>=0 gives
  E_n(x)>=c n-K ln(2x) for every x and n. Put c_*=sup{c:B(c)}
  and c_0=1-log_3 2. Then 0<=c_*<=1/2. B(c_0) holds iff
  S(x)=O(x^A) for some A. B(1/2) holds iff t(x)=O(ln(2x))
  on all positive integers. One has c_*>c_0 iff the positive
  integers have only finitely many cycles and every positive
  start x enters a cycle within O(ln(2x)) steps. In that case
  B(c_*) holds and c_* is the smallest proportion of even sites
  on any cycle. If all positive integers below M>1 reach 1, then
  either c_*=1/2 or c_*<=1-ln 2/ln(3+1/M).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L3]
created: 2026-12-24T12:19:54Z
updated: 2026-12-24T12:19:54Z
---

# theory/models_computation/tao_power_rate/L15018_two_thresholds_for_even_departures

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15018_two_thresholds_for_even_departures/_proof|_proof]]: Compare the height with the product of the branch multipliers
up to the first repetition, then count complete laps.

***

**The critical proportion of even steps controls height.
A larger guaranteed proportion controls the time to a cycle.**

## Statement

Write $E_n(x)$ for the number of even departures in the first
$n$ shortcut steps. For real $c$ let $\mathcal B(c)$ mean

$$
 E_n(x)\ge cn-K\ln(2x)\qquad (x\ge1,\ n\ge0)
$$

with one fixed $K\ge0$. Put $c_0=1-\log_3 2$.

- At $c_0$ this condition is equivalent to a polynomial bound
  on the largest value reached from $x$.
- At $1/2$ it is equivalent to a uniform logarithmic bound on
  the time to $1$, including finiteness.
- If any $c>c_0$ works, the largest possible $c$ is the least
  even proportion over finitely many cycles.

## Standing

Proved, tier 0. Bit length and $\ln(2x)$ are comparable.
[[theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/_index|L15001 (b)]]
includes the height equivalence at $c_0$.
[[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|L13553 (a)]]
gives logarithmic entrance and finitely many cycles above
$c_0$. See also [[research/consequences_of_joined_claims|the fixed range of slopes]]
and [[theory/g1_tower/L15003_linear_loss_implies_linear_floor/_index|L15003]]
on how to obtain a lower bound from a bound on losses.
Here the converse and the exact best slope follow by counting
complete laps. The argument uses the cycle formula of
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3]] and
the reciprocal estimate for distinct sites in the paper.
It does not establish $\mathcal B(c_0)$ or any larger slope.

## How to verify

Use the first occurrence of a site to control the accumulated
error. Distinguish a supremum equal to $c_0$ from attainment
at $c_0$. For the cycle comparison, take arbitrarily many laps
before dividing by the length.

## Roadmap

- [x] Determine both threshold implications and their converses.
- [ ] Prove the bound at the critical slope.
