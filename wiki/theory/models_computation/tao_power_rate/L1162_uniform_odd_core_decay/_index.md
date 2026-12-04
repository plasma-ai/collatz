---
name: theory/models_computation/tao_power_rate/L1162_uniform_odd_core_decay
title: 'L1162: uniform twisted decay at odd integer cores'
desc: Open all-depth, all-twist estimate with core growth strictly below the threshold needed for the power-density route.
tags: []
sources: []
id: L1162
statement: Let rho=log_2(3)-1 and kappa_0=-log(rho)/log(3). There exist C<infinity and 0<=kappa<kappa_0 such that for every ell>=1, every positive odd integer u prime to three, and every real tau, |E exp(-2 pi i u X_ell/3^ell+i tau A_ell)|<=C u^kappa rho^ell.
status: open
depends_on: []
created: '2026-10-24T15:42:17Z'
updated: 2026-12-04T03:15:28Z
---

# L1162: uniform twisted decay at odd integer cores

[[theory/models_computation/tao_power_rate/_index|..]]

***

## Statement

With [[theory/models_computation/tao_power_rate/notation|the joint offset-size law]], put
`rho=log_2(3)-1` and `kappa_0=-log(rho)/log(3)`.
The open assertion is that for some `C<infinity` and
`0<=kappa<kappa_0`,

    |Phi_ell(u,tau)|<=C u^kappa rho^ell

for every `ell>=1`, every positive odd integer `u` prime to three,
and every real `tau`. The constants are independent of all three inputs.
It includes arbitrarily large ordinary cores, even though each individual
coefficient is periodic in `u` modulo `3^ell`.

## Standing and sufficient strengthening

**Open.** The [[theory/models_computation/tao_power_rate/L1161_odd_core_mixing_bridge/_index|conditional core-to-mixing theorem]] gives (H)
from this assertion. That theorem does not prove the antecedent and does
not show that this fixed-rate version follows from (H).
Its strength relative to the density target is unknown.

The [[theory/models_computation/tao_power_rate/L1167_joint_fourier_rate_ceiling/_index|necessary joint-rate ceiling]]
also forces kappa>=(-log rho-I(log_2 3))/log 3, where
I(s)=log(2/s)+(s-1)log(2(s-1)/s). Thus the remaining parameter interval
is approximately 0.43803<=kappa<0.48808. This necessity uses positive
odd lifts of actual dyadic frequencies; it does not supply an upper
estimate anywhere in that interval.

A sufficient stronger estimate retains cancellation between words of
equal total height:

    c_ell(A;u)=E[e(-u X_ell/3^ell)1_(A_ell=A)],
    sum_A|c_ell(A;u)|<=C u^kappa rho^ell.             (OC1)

This controls all twists by the triangle inequality, but is not the
positive white-mark majorant: it sums words before taking absolute values.
The coefficient recurrence is

    c_j(A)=e(-u3^(j-1)2^(-A)/3^ell)
                    sum_(a>=1)2^(-a)c_(j-1)(A-a),
    c_0(0)=1.

The geometric convolution can be evaluated by
`d(A)=(d(A-1)+c_(j-1)(A-1))/2`, followed by multiplication by the phase.
Truncation at height `H` omits at most
`2^(-H)sum_(h=0)^(ell-1)binom(H,h)` in coefficient norm.
Floating arithmetic and a finite twist grid do not certify this
infinite-level assertion.

## Roadmap

Two obligations remain: fast decay at each fixed small core uniformly
in the size twist, and dependence on every core with exponent strictly
below `kappa_0`. Finite checks of core one or a fixed list do not discharge
either. The [[theory/models_computation/tao_power_rate/L1163_column_cancellation_countermodel/_index|explicit column-cancellation countermodel]]
shows why the exact sum rules and size envelopes alone cannot prove them.
A useful next estimate must use the compatible within-depth phases on
reachable heights, with quantitative core dependence. The
[[research/models_computation/tao_power_rate/_index|research sketch]] keeps the positive-kernel route as
a separate alternative.

**A consequence for the critically tilted parity measure.** *Report, not
derived here; a second reader judged and repaired it.*
[[research/g2_divergence/occupation_exponent_l980/_index|Step 3b(vii) of the occupation-exponent sketch reports that this assertion, with any admissible constants, bounds the Fourier coefficients of the critically tilted parity measure at every odd numerator, gives their exponential decay at numerators up to `2^(0.3 ell)`, which is the open step of that sketch, and through it gives every occupation exponent of a divergent orbit below `0.0709208395...`]].
The repairs were to printed equalities between decimals, to the treatment of
a stopped walk, and to the frequency range of an interval estimate; that page
lists them, with what the reader checked. The converse is not claimed, and
it is not shown that the consequence asks strictly less than this assertion.

**What a proof must deliver at a fixed core.** At `u=1` the assertion asks
`|Phi_ell(1,tau)|<=C rho^ell` for every real `tau`. The words of depth `ell`
have collision probability `(sum_(a>=1)4^(-a))^ell=3^(-ell)`, so a sum of
their weights with independent random phases has size about `3^(-ell/2)`,
and `rho sqrt(3)=1.0131...`. So at a fixed core the assertion lies within a
factor `1.0132^ell` of square-root cancellation, uniformly in the twist: a
margin of about 1.3 percent per level, `-log rho=0.5362...` against
`(log 3)/2=0.5493...`. The white-mark bound
`|Phi_n|<=G_n^(epsilon^3/log 2)` of the
[[theory/models_computation/tao_power_rate/L1157_white_mark_kernel/_index|exact positive kernel for white marked points]]
cannot reach that rate: `W_n` counts at most `n/2+1` points, so the bound is
at least `exp(-epsilon^3(n/2+1))`, a rate below `10^(-6)` per level, since
`epsilon<1/100`. This remark
concerns that majorant; the source gives it as reasoning, not as a proved
obstruction to other methods.

*Reported data, not rerun.* A floating-point computation with the coefficient
recurrence above, on a grid of 8192 twists and with heights truncated at
`3 ell+100`, took the supremum `S` of `|Phi_ell(u,tau)|` over the grid. For
the 16 cores `u<=47` and `ell<=48`, the largest `S 3^(ell/2)` over the cores
lies between `1.55` and `8.41` and does not trend upward; at `u=1`,
`S/rho^ell` lies between `0.20` and `2.35` and is `0.84` at `ell=48`. For the
6667 odd cores below 20000 prime to three and `12<=ell<=32`, the largest
`S/(u^kappa rho^ell)` is about `1` at `kappa=0.44`, `0.47` and `0.48`, is
attained at small cores, and does not rise. Two families of cores that grow
with `ell` reach effective exponents `log(S/rho^ell)/log u` of `0.346` and
`0.29` at `ell=44`, below `kappa_0`. The program is not in the repository.
Floating point, a finite grid of twists and a finite depth certify nothing
about this assertion: the margin is 1.3 percent per level against
fluctuations of a factor of about `8`.
