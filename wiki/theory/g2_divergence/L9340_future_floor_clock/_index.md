---
name: theory/g2_divergence/L9340_future_floor_clock
title: "Future minima bound completion-label errors"
desc: "The quantitative orbit census gives an upper reciprocal tail in terms of the future minimum, and hence a lower clock cost for changing unit labels."
tags: []
sources: []
id: L9340
statement: |
  Consider divergent ordinary positive shortcut 3x+1 orbits satisfying,
  for every integer h>=29, the census N([2^h,2^(h+1))) <=
  2(h+1)(2^(19h/20)+3*2^(199h/200)), where N(I) counts distinct
  values of the whole orbit in I. Write F_x(t)=min_{j>=t}x_j.
  If F_x(t)>=R>=2^29, their reciprocal tail is at most
  6400(log2(R)+401)R^(-1/200). For two fixed such orbits and
  hits y_(s_i)=a_i*x_(t_i)+b_i with both clock sequences
  nondecreasing and tending to infinity, using one finite palette
  of rational affine maps with positive slopes, let P_x(t)=3^O_x(t)/2^t,
  sigma_i=a_i*P_x(t_i)/P_y(s_i), and
  F_i=min(F_x(t_i),F_y(s_i)). The shifted completions
  K_n=lim_(t->infinity)(x_t+1)/P_x(t) and its output analogue K_m
  exist in (0,infinity), and log(sigma_i)-log(K_m/K_n) is
  O_palette((1+log(F_i))*F_i^(-1/200)). If all slope ratios
  are 2,3-units, every sufficiently late changing-label edge
  has 1+(t_(i+1)-t_i)+(s_(i+1)-s_i) >=
  c_palette*F_i^(1/2660)/(1+log(F_i))^(10/133), with c_palette>0.
status: proved
tier: 0
depends_on: [L328]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:33:01Z
---

# Future minima bound completion-label errors

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9340_future_floor_clock/_proof|_proof]]: Dyadic tail summation controls shifted completion errors; an effective two-logarithm bound then constrains changing labels.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The [proof](_proof.md)
is a conditional analytic consequence of the precise census displayed
in the statement. Its arithmetic lower bound consumes
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]].

**Census interface.** The quantitative specialization retained behind
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683]] supplies the
displayed premise at its recorded standing. Specifically, the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/garcia_tal_floor_import/_index|GT(6) import]]
transports the window-uniform census to a collision-free ordinary orbit,
and its
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/garcia_tal_floor_import/evidence/verify/b2_chernoff/_index|exceptional-census specialization]]
gives $g(k)\le3k^{199/200}$ for $k\ge2^{29}$ with
$\delta_1=1/20$. L683's bare finiteness statement alone would not
supply this quantitative premise. This card does not reverify or
strengthen that import's standing.

## Roadmap

The conditional estimate is complete. Its missing application input is
a lower bound on the joint future minimum at actual paid incidences.
The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/future_floor|research account]]
gives shallow-state controls and a scalar clock construction explaining
why this estimate alone does not settle long resets or coasting.
The linked
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/evidence/_index|evidence entry point]]
reproduces the exact geometric majorants and finite controls.
