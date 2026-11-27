---
name: theory/models_computation/burst_compression/L12723_adaptive_monomial_head_consumer/_proof
title: "An adaptive monomial head separates the ordinary source \u2014 argument"
desc: "Actual orders, rather than the prescribed lower boundary alone, give a conditional one-row integer consumer."
tags: []
sources: []
created: 2026-10-29T19:15:00Z
updated: 2026-10-29T19:15:00Z
---

# An adaptive monomial head separates the ordinary source — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the literal fixed-word profile conventions]].

The actual head has value |c|q^a. For each later coordinate,
|R_k(q)|<=Hq^ord(R_k), because 0<q<1. Put eta=zq^(7n). Since
tau=zq^(8n), the relative tail satisfies

    sum_(k>h)|R_k(q)|tau^(k-h)/|R_h(q)|
       <=(H/|c|)sum_(ell>=1)(tau q^(-n))^ell
       <=2^n eta/(1-eta)<1/2.

At n=2 the final strict inequality is equivalent to 2^49<3^31.
It decreases thereafter because 2q^7<1. Therefore Q has a nonzero
dominating head term. The real rational partial sums obey 1<=S_j<2:
indeed C_j>=0, and

    sum_(j>=0)q^(binom(j,2)+C_j)z^j
      <=1+z+q z^2/(1-z)<2.

This estimate is on real values of the finite sums, not an equality
between real and two-adic sums. Hence

    |P/Q| < 2(1+1/2)/(1-1/2)=6.

For an eligible ordinary increasing ramp m_j=j+1+epsilon_j,
[[theory/models_computation/burst_compression/L4467_no33_accelerated_series/_index|L4467]] gives the fixed positive ordinary integer

    b_0=sum_(J>=1) z^J q^(binom(J,2)+C_J) in Q_2,
    F_2(z)=1+b_0.

The first product has valuation at least 7, and subsequent products
have strictly larger valuation, so b_0 is divisible by 128. Positivity
then gives w=1+b_0>=129. The reflected construction has w=1-b_0<=-127.
In either case w lies outside (-6,6), so the complete integral original
pair (A,B) satisfies A-wB!=0.

[[theory/models_computation/burst_compression/L9981_coefficient_profile_conditional_price/_index|L9981]] gives valuation at least W_n=V+3n(n-1)/2 and
size at most 5H3^(E+2t)q^(n^2). A-wB is an ordinary integer and

    |A-wB| <= (1+|w|)max(|A|,|B|).

A surplus tending to infinity eventually makes its two-adic valuation
larger than its real binary size, impossible for a nonzero integer.
This is the only use of the fixed ordinary rational source in the
consumer; a general two-adic source does not supply that integer.

The adaptive order condition allows G^j in the suffix theorem, whose
head order exceeds o_j quadratically. It excludes the encoded zero-image
rows: their later orders drop too rapidly and their actual real tails
cancel the head. For the local word 0^(n-2)1^(2n-1)01 one already has
at t=0

    R_(2+m)=(-1)^m Y^(n^2-m-1)[n,m]_Y, 0<=m<=n.

Its shifted degree is 6-2n, its head order is o_2=n^2-1, and
H=max_m binom(n,m). The constant-one Gaussian identity proves every
equation and the adaptive conditions for n>=3. This one useful
ordinary-source direction does not change the rank-one general original
image at that cutoff. The evidence also retains nonconstant witnesses,
including the exact mask426 row of height two.
