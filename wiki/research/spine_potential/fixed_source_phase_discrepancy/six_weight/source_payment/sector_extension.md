---
name: research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/sector_extension
desc: "A certified coefficient moment on one fixed finite head pays a range of scales with an analytic complementary tail; the growing-head moment remains unproved."
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:20:00Z
---

# research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/sector_extension

The
[[theory/models_computation/pair_trace/L7794_six_weight_bounded_scale/_index|certified sector]]
uses exactly the sources $1,\ldots,32768$. Every one enters
$1\to2\to1$ by time 193. Its first two cycle phases contain all later
coefficient maxima, because $\lambda_{t+2}=(3/4)\lambda_t$.
Their certified squared-maximum sum is
$$
\sum_{m=1}^{32768}\left\lceil(\sup_n\lambda_n(m))^2\right\rceil
=32363514.
$$
No assertion about the cycle entrance of another source is needed.

For the price sector $j\le32$, eight exact bases together with
$3^5<2^8$ give an eight-step factor at most $1/6$ in its late-horizon
upper price. The complete finite prefix covers all earlier horizons.
For the actual mass at $33\le j\le64$, the same coefficient moment
pays the tested head, while the analytic tail pays every other source.
The claim's proof gives the exact comparisons.

## General gluing inequality

Suppose a fixed finite head has an all-horizon certificate
$$
\sum_{m\le M}\sup_n\lambda_n(m)^\alpha\le C_M,
\qquad \alpha=\log_3 6.
$$
Its actual window mass is at most $C_M/U^\alpha$.
The source tail then proves, for $j\le M$,
$$
N_n(h)<C_M2^{-\alpha(j-1)}
+\frac5{16}j(j/M)^{\alpha-1}. \tag{GLUE}
$$
This is a conditional finite-head tool, tested by the entire band
$33,\ldots,64$ with the same 32768 sources. It does not require an
orbit census at the larger cubic cutoff $64^3$.

For $M=j^3$ a sufficient global estimate would be
$$
C_{j^3}2^{-\alpha(j-1)}+(5/16)j^{-1/5}<1/2.
$$
For example $C_{j^3}\le2^j$ at all sufficiently large $j$ would pay
the large scales. No such estimate is proved.
Finiteness of $C_M$ for every $M$ would already bound the coefficient
of each fixed source and exclude divergence at L6000.
The stronger displayed rate is not implied by the finite certificate.

## The diagonal gap

The unconditional
[[theory/models_computation/pair_trace/L7793_bounded_scale_time_budget/_index|time budgets]]
are exponential in the maximal scale $J$. A divergent source, at L6000,
would contribute a positive multiple of $j^\alpha$ along increasing
scales, which is consistent with such budgets. Summing them with
positive weights that decay exponentially can also make that lower
profile summable; keeping constant weights loses the proved upper
summability.

Thus neither frozen-head gluing nor direct summation pays the diagonal.
The [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/failures|formal frozen-head family]] locates the
information lost when the untested slots retain only terminal arithmetic.
The original full source histories and suffix capacities remain available
in the matching construction; the countermodel does not satisfy them.
