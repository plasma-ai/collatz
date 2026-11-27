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
updated: 2026-10-24T19:49:20Z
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
