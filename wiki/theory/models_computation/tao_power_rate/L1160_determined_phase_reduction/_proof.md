---
name: theory/models_computation/tao_power_rate/L1160_determined_phase_reduction/_proof
title: Proof of the determined-phase reduction
desc: A Chernoff cutoff and exact suffix reset give equivalence; a central prefix atom prevents more than polynomial supremum smoothing.
tags: []
sources: []
created: '2026-10-24T15:42:17Z'
updated: '2026-10-24T15:42:17Z'
---

# Proof of the determined-phase reduction

***

Write `V` for the marked white count after column `t`.
Conditioning on `B_t`, the remaining pair sums are independent and have
the original law. At a later column `j=t+h`, the phase is

    xi 3^(2t+2h-2) 2^(1-B_t-(B_(t+h)-B_t))/3^n.

This is exactly the phase for conductor `m=n-2t` and frequency
`xi 2^(-B_t) mod 3^m`. This proves (2)'s reset identity directly from
the same positive weights as
[[theory/models_computation/tao_power_rate/L1157_white_mark_kernel/_index|L1157's kernel]]. It also works
for odd `n`, since the number of remaining pairs is `floor(m/2)`.

The full count includes every mark in `W_D`, so `G_n<=D_n`.
On `B_t-1>=K_n+L`, every later marked point belongs to the determined
phase, hence `2^(-W_D)<=2^(-V)`. Off that event the left side is at most
one. This gives

    D_n<=R_(n,t)+P(B_t-1<K_n+L)<=g_m+P(B_t-1<K_n+L).

Now `E B_t=4t=2 alpha n+O(1)` and `K_n+L=lambda_0 n+O(1)`.
The fixed strict inequality `2alpha>lambda_0` and the geometric
exponential moment give `P(B_t-1<K_n+L)<=C exp(-c n)` by Chernoff.
This proves (1). Since `m=(1-alpha)n+O(1)`, exponential decay of `g_m`
implies exponential decay of `D_n`, and `G_n<=D_n` proves the converse.

If `D_n<=C exp(-c n)`, Markov gives
`P(W_D<=delta n)<=2^(delta n)D_n`; choose `delta log2<c`.
Conversely split the expectation at `delta n` to obtain
`D_n<=P(W_D<=delta n)+2^(-delta n)`.

For the lower inequality in (2), choose a primitive `eta` attaining
`g_m`. Any primitive lift of `2^(4t)eta mod 3^m` to level `n`
has suffix frequency exactly `eta` on `B_t=4t`. Positivity gives
`R_(n,t)>=P(B_t=4t)g_m`. The sum of `2t` geometric variables has
probability `binom(4t-1,2t-1)2^(-4t)` at `4t`; Stirling gives the
stated order. The upper inequality is immediate from the reset.

An unweighted prefix can therefore improve a worst suffix only by a
polynomial factor at comparable scales. This is not a lower bound on
the fully weighted `G_n`, because its prefix marks have been discarded.
Nor may an unmarked color count be substituted: the event `b_j=3`
affects the height at which the color is evaluated and is not an
independent thinning of it.

Negating frequency preserves every weight. The cutoff argument requires
`log_2(base)<2`, which fails for base five. These are finite integer
residue and word statements, not assertions about one positive orbit.
