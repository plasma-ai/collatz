---
name: theory/g2_divergence/L11812_unit_source_unbounded_excess
title: "Unbounded inverse odd excess for unit sources"
desc: "A four-clock source-conditioned reserve and an explicit paid family whose required odd cost exceeds the shifted ternary valuation by arbitrarily much."
tags: []
sources: []
id: "L11812"
statement: "Let T be the positive shortcut map and O_t the odd count before time t. If v>=1 is an integer, n is a positive integer with n=1 modulo 3^v and n=3 modulo 16, then its first forward descent below n is exactly at time 4. At every t=0,1,2,3 no positive integer m<n reaches T^t(n) with A-O_t<=v odd excess, at any output length. More strongly, for each integer J>=0 there exists v_J such that the same exclusion with A-O_t<=v+J holds for all v>=v_J and every n in those classes. For v>=1 put B=3^(v-1), let a be the least positive integer with 3^a>2^(a+B), let u be the least positive residue of (3*2^B+1)*(3^a)^(-1) modulo 2^(B+4), and put n_v=(3^a*u-1)/2^B and m_v=2^a*u-1. Then n_v=3 modulo 16, v3(n_v)=0, v3(n_v-1)=v, and 0<m_v<n_v with literal word 1^a 0^B satisfying T^(a+B)(m_v)=n_v. Thus the least odd excess of any paid ancestor meeting any of the four pre-descent positions, minus v3(n_v-1), tends to infinity as v tends to infinity. No member of this family is a grand-orbit minimum, and no arbitrary-H2 acquisition assertion is made."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T10:20:45Z"
updated: 2026-10-29T10:31:57Z
---

# Unbounded inverse odd excess for unit sources

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11812_unit_source_unbounded_excess/_proof|_proof]]: The exact three-step integer shadow cut, its cycle growth, and an explicit ordinary paid family.

[[theory/g2_divergence/L11812_unit_source_unbounded_excess/evidence/_index|evidence/]]: Exact finite checks supporting the stated author-recorded claim, with retained inputs and an explicit scope.

***

The obstruction uses the actual source relation at clock three and a
finite integer shadow cut $\{14,4,1\}$. It holds for every inverse
length. The [[theory/g2_divergence/L11812_unit_source_unbounded_excess/_proof|proof gives an unconditional qualitative threshold for every fixed extra allowance]],
without assuming convergence of an entire finite interval.

**Standing.** Proved, author-recorded (tier 0); no independent review or
Lean warrant is claimed. This is a local cost theorem with an explicit
paid family, not a solution of L528 or a strictly weaker keystone.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/_index|actual-source selection analysis keeps the divergent-minimum gap separate]].

**How to verify.** From the repository root run
`uv run --no-sync python wiki/theory/g2_divergence/L11812_unit_source_unbounded_excess/evidence/main.py`.
It generates $v=1,\ldots,5$ from the displayed formula, replays every
literal guard and full tail, checks the finite shadow intervals for
$J=0,\ldots,10$, and tests native signed controls. These finite tests
supplement the all-parameter proof.

## Roadmap

The cost obstruction and family are closed at author-recorded scope.
Acquisition with an unbounded mixed inverse word for a least divergent
H2 source remains open.
