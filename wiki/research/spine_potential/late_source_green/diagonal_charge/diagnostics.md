---
name: research/spine_potential/late_source_green/diagonal_charge/diagnostics
desc: "Exact finite certificates and complete finite-source diagnostics distinguish surviving source charges from false propagation closures."
tags: []
sources: []
created: 2026-10-28T21:08:54Z
updated: 2026-10-28T21:08:54Z
---

# research/spine_potential/late_source_green/diagonal_charge/diagnostics

***

The [[research/spine_potential/late_source_green/diagonal_charge/evidence/_index|evidence entry point]]
recomputes all domains below. Integer trajectories and rational
certificates are exact. Fractional real sums other than the explicitly
enclosed certificates use floating arithmetic and support no
asymptotic conclusion. Every orbit guard fails if a future remains
unpaid. Core entry is used only when checked, with the analytic
remaining {1,2} cycle included in full.

## Exact obstructions and boundary accounting

Formal (endpoint, ordinary time, odd count) inventories check the
finite-source boundary identity in 1827 cases, on m=1,...,256 and
2047,81809,63728127,2^30-1,2^55-1 at horizons 0,1,2,4,8,16,32.
Progression permutations are checked in 1016 finite cases. The
81809 -> 8191 -> 1062881 witness refutes the memberwise progression
mean assertion, while powers of two refute undamped occupation.
The moving all-odd family is checked through selected K=128.

Rational twentieth-root certificates prove the two B_7 expansions
in [[theory/spine_potential/L10839_all_band_two_window_contraction/_index|the all-band contraction refutation]]
and the more-than-100-fold single-band charge forced by 2047 in
[[theory/spine_potential/L10840_fresh_band_diagonal_envelope/_index|the fresh-envelope refutation]].
All original sources below 4096 reach the sampled cycle in at most
17 windows, with witness 3711; their full cycle tail is paid. These
checks do not imply entry for any untested original integer.

## Complete original-source diagonal mass

At a sampled core arrival, the remaining mass factors are
[1+(3/2)^sigma]/[1-(3/4)^sigma] at 1 and
[1+2^(-sigma)]/[1-(3/4)^sigma] at 2. The original v^p price and
cumulative lambda^sigma are retained. With exterior cutoff 2^8,
the following values are approximate floating diagnostics.

| Original set | V | Complete D | D/V | Positive grouped Cramer excess / V |
| --- | --- | --- | --- | --- |
| 13,20,27,31,2047,63728127 | 0.0279377 | 0.375075 | 13.4254 | 0.703721 |
| B_8 | 0.0247057 | 0.193062 | 7.81446 | 0.321572 |
| B_12 | 0.00431716 | 0.0189278 | 4.38432 | 0.0775658 |
| B_16 | 0.000555339 | 0.00179846 | 3.23849 | 0.116841 |

The exterior sum includes every outside visit, even after a core exit.
Separate checks retain the 64 jointly spiked original sources
m=2^k 3^r-1 with k in {0,1,2,4,8,16,32,64} and
r in {1,2,4,8,16,32,64,80}. Their initial valuation and odd prefix
are checked exactly and every future is paid through its actual core
entry. They do not constitute complete large source bands.

## Two-window defects and propagation

Every generation of each complete B_K, K=2,...,18, is followed until
all sources reach {1,2}, plus twenty cycle generations. Further
two-window defects are exactly zero. For
c=(3/4)^(7/20), approximately 0.90421445, the observed results are:

| K | Largest pre-core two-window mass ratio | Q_K/V_K |
| --- | --- | --- |
| 4 | 1.041378 | 0.0682847 |
| 5 | 1.223978 | 0.319671 |
| 6 | 1.167447 | 0.292584 |
| 7 | 1.266202 | 0.826977 |
| 8 | 1.015359 | 0.0947718 |
| 9 | 0.904069 | 0 |
| 10 | 0.945401 | 0.0112157 |
| 11 | 0.981017 | 0.0171094 |
| 12 | 0.904191 | 0 |
| 16 | 0.904209 | 0 |
| 18 | 0.904214 | 0 |

These are approximate values; zero is a diagnostic sign, not a
certificate for an unbounded range. The K=12,...,18 tests satisfy
E_(K,g+2)<=c E_(K,g), and K=9,...,18 satisfy the weaker factor 0.99
test, including the cycle. No propagation theorem is proved. The
four-window all-band version also fails, whereas finite tests of
eight- and sixteen-window contraction survive. A global eight-window
route would still need its first eight generations summably paid;
the first-two-generation bound alone does not supply this.

The fresh v^p envelope after two windows has diagnostic mass lower
bounds, divided by the original V_K, of approximately 40.2044,
265.733,596.615,25101.5 for K=8,10,12,16 respectively. Moving
all-odd source tests through selected K=96 exhibit the same overpayment.
Only the precisely certified K=10 nonexpanding closure is asserted
false universally; these finite diagnostics do not prove an
asymptotic envelope lower bound or disprove a fixed-source charge.

## Native controls and aligned blocks

Native minus has 10 -> 5 -> 7 -> 10, making R(10)=10 with coefficient
9/8. Its original contribution makes D and the needed positive
defect budget infinite. Positive-cycle contraction fails there.
Native five has phi_5(sigma)>1. Applying its map to the same original
v3-powered law in B_12 gives a certified two-window expansion, with
mass ratio approximately 8.79468. This is not a claim about a v5
source law or a divergent native-five orbit. The original quarter
moment and original-v tail contraction also fail for five; the
powered seed's crude first-window bound can remain summable.

The aligned blocks 1101110/1110110 have (q,o,a)=(7,5,243/128);
110/101 have (3,2,9/8); and 11110111000/11110110100 have
(11,7,2187/2048). A realized positive integer source has
lambda_(qj)=a^j and lambda_t>=2^(-(q-1))a^floor(t/q).
Since tau_g>=g, its own diagonal terms grow geometrically. Thus D
finite would exclude every such realization. None is unconditionally
excluded by these identities or finite tests.

The reported author bridge L9570 from Z_(9/8)- and Z_(2187/2048)-numbers
to the corresponding block paths is not examined here and is not a
premise. Conditional on that bridge, a successful source-charge
estimate would imply their nonexistence. The direct block-growth
calculation is independent of that bridge. No new unconditional
external open-problem implication is asserted.
