---
name: theory/g2_divergence/L9408_paid_capture_amplitude_bound
title: "Paid-history amplitude bound after a negative capture"
desc: "Refuted by an unchanged ordinary adjacent pair that captures at clock 23 and exceeds amplitude two at 114 before its first original descent at 119."
tags: []
sources: []
id: L9408
statement: |
  Let n>1 satisfy n=3 mod4 and n not 2 mod3. For the fixed paid pair
  x_t=T^t(n), y_t=T^t(n-1) under shortcut 3x+1, let
  k_t=q_x(t)-q_y(t), Q_t=3^k_t(y_t+1)/(x_t+1),
  where q_x,q_y count odd clocks strictly before t.
  Let sigma be the first t with x_t<n, or infinity if none exists.
  If tau<sigma has k_tau<0 and Q_tau<=1, then
  Q_t<=2 for every tau<=t<sigma.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T19:08:25Z
updated: 2026-10-28T20:56:13Z
---

# Paid-history amplitude bound after a negative capture

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9408_paid_capture_amplitude_bound/_refutation|_refutation]]: Two literal adjacent payments satisfy the stated capture and original-floor hypotheses but exceed amplitude two; the larger-family strengthening has separate scope.

***

**Standing.** Refuted as stated, author-recorded, tier 0. The
[refutation](_refutation.md) pays $(n,m)=(32927743,32927742)$ once.
Its first negative capture is at 23, its first $Q>2$ at 114, and its
first original descent at 119. No independent or Lean warrant is claimed.

[[theory/g2_divergence/L9406_nonpositive_level_amplitude_trap/_index|The nonpositive-level trap controls the interval through the first positive exit]].
It does not control subsequent positive excursions. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/paid_returns|paid-return analysis retains the exact original-paid failures and the remaining supplier gaps]].

The local version with only a floor at the current source is false:
$(x,y,k)=(31,287,-2)$ starts with $Q=1$, but at local clock 29 has
$(638,1,6)$ and $Q=162/71>2$, before source descent at 56.
Its initial output is larger and its level is already negative, so this
is not a counterexample to the stated original-paid claim.

[[theory/g2_divergence/L9409_unbounded_paid_capture_leakage/_index|An explicit ordinary family also refutes every universal replacement constant and every subpolynomial ceiling in the original]].
It does not refute all original-dependent or cofinal bounds, or a bound
restricted to actually divergent H2 sources.

**How to verify.** The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index|shared evidence]]
replays both original-paid witnesses, every intervening source-floor
inequality, the exact escape ratios and the first original descents.
It needs no exploratory census.

[[theory/g2_divergence/L9387_short_insertion_amplitude_transport/_index|The cofinal amplitude consumer remains a valid conditional implication]].
This false bound supplies none of its hypotheses. Capture coverage and
full output H2 remain separate obligations.

## Roadmap

The stated bound is refuted. A useful original-dependent amplitude
supplier and cofinal full-depth supply remain open in the paid-return
sketch; no classification of all infinite affine families follows.
