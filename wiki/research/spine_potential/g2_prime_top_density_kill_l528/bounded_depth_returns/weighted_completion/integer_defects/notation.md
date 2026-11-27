---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/notation
title: "One original integer and its complete defect pair"
desc: "Binary macro coordinates, integral defects, full affine pairs and the precise relation between zero evaluation and first escape."
tags: []
sources: []
created: 2026-10-28T06:16:58Z
updated: 2026-10-28T06:16:58Z
---

# One original integer and its complete defect pair

***

Set P=243, Q=128, D=115, lambda=P/Q and z=x+1.
The macro words 1101110 and 1110110, labeled s=0 and s=1,
give 128 z'=243 z+172-36s.
[[theory/g2_divergence/L4396_binary_center_source_identity/_index|L4396 supplies the original integer coordinate]]:
after at most one macro of an infinite legal tape,

    y=(115z+172)/36 is an integer, y=107 mod115, y>1,
    Q y_(n+1)=P y_n-D s_n,
    y_n=Q a+s_n  ==>  y_(n+1)=P a+s_n.

Conversely these positive integer iterates reconstruct the literal
shortcut branches. All experiments here replay those branches from
one z_0; refreshed representatives are never used at later times.

For an integral finite filter gamma of degree T with sum gamma_i=0,
put N_r=sum gamma_i y_(i+r) and X_r=sum gamma_i s_(i+r). Then

    Q N_(r+1)=P N_r-D X_r.

Let E_0=0 and E_(n+1)=P E_n+(172-36s_n)Q^n. Thus
Q^n z_n=P^n z_0+E_n. The full original affine pair is

    A_r=sum_i gamma_i P^(i+r) Q^(T-i),
    B_r=sum_i gamma_i E_(i+r) Q^(T-i),
    A_r=P^r A_0,
    A_r z_0+B_r=36 Q^(T+r) N_r/D.

Divide by the entire positive gcd g_r=gcd(A_r,B_r) before
measuring precision or height. For nonzero evaluation let

    nu_r=v2((A_r z_0+B_r)/g_r),
    H_r=max(|A_r|,|B_r|)/g_r.

These refer to the same shift. If N_r=0 and A_r is nonzero,
the primitive pair is the seed zero line, up to sign (1,-z_0).
If the source polynomial gamma(lambda)=0, the source is zero;
these are different conditions.

At the first escape, N_r becomes nonzero but the earlier
zero-innovation window has ended. Its additional precision cannot
be transferred to the new shift. The displayed complete identity,
and any future defects actually checked at that shift, determine
the available valuation.

Every genuine nonzero pair obeys

    2^nu_r <= |(A_r z_0+B_r)/g_r| <= (z_0+1)H_r.

This is the consumer for a hypothetical unbounded-surplus supplier,
not a theorem saying no DIV/H2-conditioned supplier can be proved.
