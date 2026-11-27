---
name: theory/g2_divergence/L4768_least_source_coupling
title: "Least ordinary sources coupled to a complete future word"
desc: "An exact source residue reduces each fixed word and ternary seed order to its least ordinary core; compatible cores can nevertheless stay flat through many switches."
tags: []
sources: []
id: L4768
statement: |
  Let w be a finite word on {2,3}, with data 2^T f_w(u)=3^O u+E,
  and e in {2,3}. Put N=T+e+1 and r=[(2^(T+e)-E)*3^(-O)] modulo 2^N.
  For an ordinary u>=4, w is literal and accepted with terminal depth e
  if and only if u=r modulo 2^N. For each m>=0, write u+4=3^m h,
  3 not dividing h. The largest value of the seed excess
  m+O-(3/5)T-(7/10)log_2(f_w(u)) at these fixed w,e,m occurs at
  the least h>=ceil(8/3^m), prime to three, satisfying
  h=(r+4)*3^(-m) modulo 2^N. If m>=(10T+252)/39, the seed excess
  is nonpositive for all such h. Compatible one-block extensions have
  nondecreasing least cores. For every k>=1 there is one ordinary
  u=4*(3^m-1) realizing (32)^k with terminal depth three, whose
  least core is four at every prefix. The source may depend on k.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T19:15:26Z
updated: 2026-10-27T19:19:58Z
---

# Least ordinary sources coupled to a complete future word

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4768_least_source_coupling/_proof|_proof]]: Prefix integrality, least representatives and a discrete logarithm construction prove the exact source reduction and its flat-core obstruction.

***

**Standing.** Author-recorded elementary proof, tier 0. The
[proof](_proof.md) distinguishes compatible refinements of one source
class from unrelated independent minima.

## Roadmap and verification

The least source is an exact reduction, not a lower bound uniform in
word length. [[theory/g2_divergence/L4769_uniform_run_cost/_index|The run-cost input]] is a concrete sufficient
estimate still missing. Read the proof and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/ordered_banks/evidence/_index|least-core, flat-core and literal replay checks]].
The finite tests do not prove HG or provide unrestricted H2 coverage.
