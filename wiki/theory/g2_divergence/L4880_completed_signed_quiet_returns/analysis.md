---
name: theory/g2_divergence/L4880_completed_signed_quiet_returns/analysis
title: "Completion rates and absolute-mass limits"
desc: "The conditional growth-ladder lemma, fixed normalized exponent pairs and the missing variable-offset rate."
tags: []
sources: []
created: 2026-10-28T01:00:00Z
updated: 2026-10-28T01:00:00Z
---

# Completion rates and absolute-mass limits

***

The source-selection equality and the signed rate are distinct.
The exact relation in the proof shows that neither ordinary reciprocal
summability nor the initial alignment Z_0=3U_0 selects Delta=0.
Absolute mass is a sufficient upper bound only; L4881 separates it
from signed carry even in the literal half-source recurrence.

## Growth ladders require an additional rate and alignment

If liminf log(G_t)/t>kappa>0, put g(t)=log G_t-kappa t. Then
g tends to infinity, and each suffix has an attained minimum.
These suffix-minimum clocks are cofinal. At such a clock t,
G_(t+u)/G_t>=exp(kappa u), and Fstar(Z_t)<=1/(1-exp(-kappa)).
A uniformly bounded delay after actual quiet cuts would align the
two properties, because D_n(t'+1)<=D_n(t+1)+2(t'-t).

Positive lower exponential rate does not follow from summability of
inverse multipliers. For a formal binary word put

    E(t)=floor(log_3(2^t(64+t)^2/64^2)),
    f_t=E(t+1)-E(t).

The one-clock ratio is below three, and the three-clock ratio is
below nine. Thus f_t is binary and contains no 111. Its multiplier
3^E(t)/2^t lies between (1+t/64)^2/3 and (1+t/64)^2, so its
reciprocal mass is finite and its depth envelope is at most six,
while log G_t/t tends to zero. For u<=t, G_(t+u)/G_t<=12,
so its forward mass is at least t/12 and is unbounded. This is a
formal word, not an ordinary divergent source. L4881 additionally
defeats bounded-delay alignment even with positive exponential growth.

## Fixed normalized offsets

Let z,w be ordinary divergent sources, Z_t=T^t(z)+1 and
W_t'=T^t'(w)+1, with multipliers G_z,G_w. Write
Z_t=G_z(t)(Lambda(z)-r_z(t)), where r_z(t)>=0 and tends to zero,
and similarly for w. Suppose BOTH t_i,t'_i tend to infinity and
E_i=Z_(t_i)-3^b_i 2^k_i W_(t'_i) is bounded. Put

    A_i=3^(b_i-e_z(t_i)+e_w(t'_i)) 2^(k_i+t_i-t'_i).

The exact comparison is

    Lambda(z)-A_i Lambda(w)
      =r_z(t_i)-A_i r_w(t'_i)+E_i/G_z(t_i).          (6)

If the normalized exponent pairs range over a finite set, one pair
recurs cofinally and gives Lambda(z)=3^b 2^k Lambda(w) for fixed
integers b,k. Common-future sources have such a completion relation
automatically. In the half-source case, bounded synchronous carry
requires the particular equality Lambda(n)=2Lambda(h).

For variable normalized offsets, (6) does NOT supply an O(1/Z_t)
approximation rate. The two normalized tails are additional terms;
summability makes them tend to zero but supplies no such fast rate.
This limitation leaves variable-clock original-word operations open.
