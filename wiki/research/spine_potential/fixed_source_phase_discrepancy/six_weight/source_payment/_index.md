---
name: research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment
desc: "Explicit ordinary-source prices and certified bounded scale sectors leave the ordered payment at growing scale open."
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:52:04Z
---

# research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment

[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/_index|..]]

[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/controls|controls]]: Positive-cycle contraction, source integrality and fair-reference decay have distinct roles; their signed-map and five-map failures are explicit.

[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/evidence/_index|evidence/]]: Exact finite evidence and analytic-bridge inputs for the source-price and bounded-scale theorems.

[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/failures|failures]]: Coprime scalar atoms and frozen-head countermodels expose exactly the ordered source histories discarded by two insufficient relaxations.

[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/sector_extension|sector_extension]]: A certified coefficient moment on one fixed finite head pays a range of scales with an analytic complementary tail; the growing-head moment remains unproved.

[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/source_prices|source_prices]]: The four-choice source price is an explicit sufficient supplier; its continuous scalar relaxation retains three unequal cuts but does not propagate the half budget.

***

The target is
[[theory/spine_potential/L529_no_divergent_orbit/_index|no divergent positive shortcut Collatz orbit]].
This is a sufficient route inside the
[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/_index|six-weight argument]],
not a proof of that target. Let
$$
\lambda_n(m)=3^{o_n(m)}/2^n,\quad
\theta_n(m)=T^n(m)/\lambda_n(m),\quad
U=3^h/2^n>1,\quad j=\lceil\log_2 U\rceil,\quad R=jU.
$$
The actual normalized window mass is
$$
N_n(h)=\sum_{m\ge1}6^{o_n(m)-h}(1-T^n(m)/R)_+.
$$
All terms refer to the same ordinary integer $m$ as the horizon varies.

## Complete sketch and standing

The exact phase identity preserves the signed initial phase, positive zero
lift, affine cuts and terminal phase. The ordinary-source tail pays every
$m>j^3$ by $(5/16)j^{-1/5}$. The remaining proof obligation is an ordered
head payment, using actual source heights, carries and full suffix
multiplicities.

The
[[theory/models_computation/pair_trace/L7792_ordered_source_slot_price/_index|explicit four-choice source price]]
dominates both the literal cubic head and its height-compatible matching
payment. Write it as $\mathcal U_{N,h}(j^3)$. A sufficient supplier is
$$
\mathcal U_{N,h}(j^3)+(5/16)j^{-1/5}<1/2. \tag{UP}
$$
**[GAP 1]** Pay UP, or the smaller original matching payment, uniformly
for $j\ge65$. The stronger price question is also open at $33\le j\le64$,
but those actual windows are already paid below, so that extra question
is not required by the sufficient induction.

The
[[theory/models_computation/pair_trace/L7794_six_weight_bounded_scale/_index|certified sector theorem]]
proves UP for every $N\ge11$ at $j\le32$, and the actual inequality
$N_n(h)<1/2$ for every horizon at $j\le64$.
**[GAP 2]** The actual six-weight inequality is open at $j\ge65$.
The proof uses a fixed finite source certificate and an analytic
infinite tail, with an exact contraction for every later horizon.

Once the actual half-budget holds at every scale, its own-source term
gives $\theta_n>\frac12\lceil\log_2\lambda_n\rceil$ when $\lambda_n>1$.
At
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|the finite-prefix reciprocal premise]],
a divergent orbit has bounded $\theta_n$ and unbounded $\lambda_n$,
a contradiction. The qualified
[[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|coefficient-stopping bridge]]
and
[[theory/models_computation/pair_trace/L7501_split_supplier_equivalence/_index|homogeneous consumer]]
then retain the original fixed dyadic interval, its endpoints, killing,
unequal cuts and terminal conductor. These terms have not been removed.

## What the proved estimates supply

The
[[theory/models_computation/pair_trace/L7791_six_weight_rate_equivalence/_index|rate theorem]]
shows that the weaker uniform $o(j^{\log_3 6})$ supplier is win-equivalent
at L6000. Power budgets have quantitative excursion consequences.
This identifies strength, not a prohibition on estimating a positive sum
through a signed phase expansion.

The
[[theory/models_computation/pair_trace/L7793_bounded_scale_time_budget/_index|time-budget theorem]]
gives finite total payment over all horizons in each fixed finite scale
sector, independently of no divergence. It supplies eventual smallness,
but no effective last exceptional horizon and no bound on the diagonal
$j\to\infty$.

The [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/source_prices|source-price construction]],
[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/sector_extension|sector gluing estimate]], and
[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/failures|scoped failures]]
describe the live route and its tests. Its next input is an arithmetic
bound for the original source/height data at growing scale. Terminal
coprimality, scalar parent budgets and a frozen finite head do not supply
that bound; full ordered source history remains additional structure.

## Verification and controls

All new results are author-recorded, tier 0. The
[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/evidence/_index|exact evidence]]
uses integers and rational bounds; it has no solver, Lean or external
literature dependency. The $3x-1$ cycle $5,7,10$ defeats the homogeneous
supplier through its expanding coefficient. For $5x+1$ the fair bulk
fails to decay in the source-summable exponent range. Neither finite
five-map prefixes nor decimal stabilization are claimed to prove divergence.
The [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/controls|controls and integrality analysis]]
records the exact distinctions.
