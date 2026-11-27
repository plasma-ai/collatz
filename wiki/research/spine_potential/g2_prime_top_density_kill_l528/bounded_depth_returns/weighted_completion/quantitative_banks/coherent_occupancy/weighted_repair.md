---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/weighted_repair
title: "Paid affine comparison and weighted Fourier repair"
desc: "Exact detuning and period costs, together with a Fourier sufficient condition whose all-support tail remains open."
tags: []
sources: []
created: 2026-10-28T11:54:18Z
updated: 2026-10-28T11:54:18Z
---

# Paid affine comparison and weighted Fourier repair

***

## The affine comparison has a full price

Let actual slopes r_i be approximated by positive integers m_i/q,
q>=1, with Delta=sum_i|q r_i-m_i|. Assume the integer frequencies
satisfy the hypothesis of [[theory/g2_divergence/L4575_affine_six_digit_transfer/_index|the six-layer affine bound]].
On any block of u-length q, freeze the offsets at its left endpoint.
Each row then deviates by at most delta_i=|q r_i-m_i|. The six-digit
code has at most 729 grid boundaries on a period. The proportion of
the comparison trajectory within delta_i of one is at most 1458delta_i.
Summing over all rows charges every mismatch. On any interval of length L,

    integral f(u)du <= (239/729+1458Delta)L+q.

The final q is the incomplete block. Integration by parts on [a,b], a>0,
gives the corresponding logarithmic bound

    integral_a^b f(u)du/u
      <= (239/729+1458Delta)log(b/a)+q/a.

Thus Delta<=1/72900 on every sector and H>=25 sum_sectors q imply
phase occupancy at most 239/729+1/50+1/25=14137/36450<2/5.
The comparison retains arbitrary affine offsets but pays its period.
[[theory/g2_divergence/L4576_accurate_clock_comparison_cost/_index|The exact comparison-cost bounds]] force q essentially
2^M for selected gaps at most fourteen, and on the specified sparse
signed resonances. This obstruction concerns the comparison method.
[[theory/g2_divergence/L4577_coherent_five_row_occupancy/_index|The actual coherent five-row estimate]] works despite it.

## A sufficient weighted Fourier condition

For each sector write its actual indicator as period-one f(y), with
mean mu<=239/729 and coefficients fhat(k). On a y-interval [a,b],

    |integral_a^b exp(2 pi i k y)dy/y|
      <= min(log(b/a),1/(pi |k|a)).

Fejer limits justify the expansion; f has finitely many jumps. Hence
the following sufficient input would complete this version of the phase
estimate, with every sector charged:

    (W) (1/log 3) sum_sectors sum_(k!=0) |fhat(k)|
             min(log(b/a),1/(pi |k|a)) < 263/3645.

The right side is 2/5-239/729. The absolute sum converges for each
fixed finite sector, but a uniform affordable bound is not proved.
One may instead retain cancellations or use the moment condition in
[[theory/g2_divergence/L4578_coherent_moment_occupancy_reduction/_index|the coherent moment reduction]].

The actual first-sector five-row frequencies are
256,384,576,486,729, with signed sum 256+384+576-486-729=1.
For their six-digit zero indicator the exact period mean is
178655/11337408 and total variation is 42346. The event sweep also
computes floating Fourier diagnostics through |k|=31. Its frequency-one
coefficient has magnitude about 0.001485. On the first sector at H=729,
the computed truncated weighted sum is about 0.000372. These are not
certified bounds on the omitted modes or other sectors.

The generic variation tail bound is

    V/(pi^2 a K log 3), a=H/256, K=31,

which is about 44.24 there. Thus the low modes do not verify (W).
The missing input is the full weighted arithmetic tail at growing
support, not separation of pairs of frequencies. The exact short-window
theorem gives another way past this particular finite tail calculation.
All these phase statements leave the complete original-source price
and nonzero primitive selection untouched.
