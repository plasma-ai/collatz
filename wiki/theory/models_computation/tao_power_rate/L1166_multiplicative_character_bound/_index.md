---
name: theory/models_computation/tao_power_rate/L1166_multiplicative_character_bound
title: 'L1166: a max-atom bound for multiplicative character averages'
desc: The head offset randomizes the tail frequency for a primitive multiplicative character; Cauchy--Schwarz bounds its size-twisted average by atom concentration times collision energy.
tags: []
sources: []
id: L1166
statement: Let a_j be independent positive geometric variables with P(a_j=a)=2^(-a), A_j their partial sums, and Y_j=sum_(i=1)^j 3^(i-1)2^(-A_i), a dyadic rational. For n>=2, ceil(n/2)<=k<n, N=n-k, every primitive multiplicative character chi modulo 3^n, and every real tau, |E chi(Y_n)exp(i tau A_n)|<=sqrt(m_(k,N) T_N), where m_(k,N)=max_y P(2^(A_k)Y_k=y mod 3^N) and T_N=3^N sum_y P(Y_N=y mod 3^N)^2. Moreover m_(k,N)<=max_y P(V_N=y mod 3^N), V_N=2^(A_N)Y_N. Exponential decay is conditional on quantitative atom and collision bounds, which this claim does not establish.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T17:53:25Z
updated: 2026-10-24T17:53:25Z
---

# L1166: a max-atom bound for multiplicative character averages

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L1166_multiplicative_character_bound/_proof|_proof]]: A primitive character linearizes on the head-scale unit subgroup; the independent tail is bounded by Parseval and the head atom concentration.

[[theory/models_computation/tao_power_rate/L1166_multiplicative_character_bound/basis_comparison|basis_comparison]]: Fine oscillation dominates every surviving character; changing basis or using energy on a multiplication-by-two line does not remove the actual additive phase gap.

***

The [[theory/models_computation/tao_power_rate/L1166_multiplicative_character_bound/_proof|head and tail calculation]]
proves the inequality for every size twist. The head unit enters the
tail frequency in addition to the total height. This differs from the
additive transfer, whose tail frequency depends only on that height.

An exponential conclusion still needs either an O(2^(-N)) max-atom bound
for V_N together with T_N=O(N), or such max-atom bounds for both V_N
and Y_N modulo 3^N. All these upper bounds remain unproved here.
The [[theory/models_computation/tao_power_rate/L1159_stationary_collision_growth/_index|collision theorem]]
gives a lower growth bound, not the required upper bound.

## Standing and verification

Proved, author-recorded, tier 0. The finite-group character calculation
and Cauchy--Schwarz argument are complete. No numerical certificate,
independent review or Lean proof is retained.
The [[theory/models_computation/tao_power_rate/L1166_multiplicative_character_bound/basis_comparison|basis comparison]]
explains why multiplicative decay alone does not supply the additive
or oscillation input for power density.

## Roadmap

There is no author-level gap in the inequality. The atom and collision
upper bounds remain side questions. Even proving them would not close
the [[research/models_computation/tao_power_rate/_index|uniform additive phase gap]].
