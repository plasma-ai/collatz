---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/compatibility
desc: Deep windows share an ordinary path; a many-dip rational cycle refutes simultaneous source costs and motivates injective occupancy.
tags: []
sources: []
created: 2026-10-29T13:50:00Z
updated: 2026-10-29T15:31:11Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/compatibility

***

The target remains exclusion of nontrivial positive integer unit cycles.
F, exclusion at a flat record, and the
[[theory/g0_cycles/L10326_least_cycle_flat_record/_index|least ordinary cycle flat-record supplier]], remain open. The stronger
S, existence of a flat record on every ordinary cycle, is also open.
The rational-domain supplier for S
is [[theory/g0_cycles/L10323_literal_window_cost/_index|refuted by an all-steep cycle passing every literal window]].
The construction preserves all actual overlapping words. Its failure
to preserve distinct integer occupants suggests a specific repair.

## Deep windows force one ordinary path

Keep the notation of the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/carries|exact overlapping-window carry equations]].
Put $\delta_i=y_i-r_i$ and $h_i=\delta_i/M_i$.
If windows $i,i+1$ pass, then $h_i,h_{i+1}\ge0$ and
$h_i\le(y_i-1)/M_i$. Hence

$$
-\frac{3(y_i-1)}{M_i}\le A_i
\le\frac{3y_i+1-2^{e_i}}{M_i}.
$$

When $3y_i+1\le M_i$, both bounds lie strictly between minus one
and one. The integer $A_i$ is zero, so
$r_{i+1}=(3r_i+1)/2^{e_i}$. A contiguous passing deep interval
therefore consists of one literal ordinary integer path, with
$\delta_{i+1}=3\delta_i/2^{e_i}$ throughout it. This is an
author proof; it does not make the rational differences integral.

The 3113-letter record-preserving word has a long deep middle, so
changing its failed windows while keeping them deep requires an actual
ordinary path through that middle. The obstruction is to independent
numerator placement, not to every repair. The rational counterexample
uses many copies of one protected integer path, separated by high
regions where windows impose no such rigidity.

## Complete rational window compatibility

The [[theory/g0_cycles/L10323_literal_window_cost/_refutation|compressed block construction]] gives
$(K,E,t)=(61207850,97012147,38)$. Both block endpoints above
$1410123943$ pay every window in that block. A mechanical sequence
of two affine return maps closes with all 202675 dips above that
threshold and with the required value of $H$. Long high ascents make
every record steep. Thus closure, actual carries and every overlapping
window together do not supply the proposed strict sign on rational cycles.

Unlike the range-only auxiliary carries, all increments come from the
actual cyclic words. Requiring each separate dip to close near the
same integer would impose an unnecessary precision condition. The dips
instead vary along a closed affine return cycle.

## Tested injective repair

For each actual rational vertex define its finite ordinary source set

$$
\mathcal S_i=\{r_i+jM_i:j\ge0,\ r_i+jM_i\le y_i\}.
$$

An ordinary simple cycle has an order-preserving injective assignment
$x_i\in\mathcal S_i$, namely $x_i=y_i$. Therefore the following
stronger obstruction would imply S: every all-steep rational unit cycle,
at $t=\lceil\log_2H\rceil+1$, fails this ordered assignment.
This statement is an open auxiliary diagnostic, not the ordinary target.
It adds shared distinct occupants to the
nonempty-set requirement refuted by L10323. It is an outgoing-only
version of the ordered-cylinder mechanism in L2623; no novelty or
strict weakening of the cycle target is asserted.

Its first test rejects the compressed witness exactly. Every block
dip has the same window class

$$
r_i=1410123943,\qquad M_i=18014398509481984,
$$

and every dip is below 3357078850. Thus each of the 202675 distinct
dip vertices has the singleton source set $\{1410123943\}$.
No injective assignment exists. Even two dips violate the capacity
condition $|\bigcup_{i\in I}\mathcal S_i|\ge|I|$.
The counterexample's checker verifies the class and ceiling directly.

All seven native integer controls pass this condition with their own
multiplier and offset: their actual distinct vertices supply the
assignment. It gives no exclusion for a negative unit, multiplier five,
or the offset-five/59 integer cycles.

Distinct anchors alone also fail a local first test. The integer
$n'=1880165257$ maps to $n=1410123943$ with exponent two.
The words $P$ and $2P$ have distinct least initial sources $n,n'$,
but their ordinary paths merge at $n$. Put
$D=2^{1+\sum P}$ and $\delta=D/(D+1)$.
The rational paths from $n+\delta$ along $P$ and from
$(4(n+2\delta)-1)/3$ along $2P$ have odd denominators and the
prescribed exact valuations. Their corresponding merged phases have
distinct values $n+\delta,n+2\delta$, both below $n+2$, and the
same singleton source $n$. These are local paths, not a closed cycle.

A distinct-prefix construction must therefore retain injectivity
through the entire protected low portions, not just at the anchors,
before attempting global closure. The complementary proof attempt is
to force a deficient union of source sets on every all-steep rational
cycle. Neither is supplied by scalar source costs, and neither addresses
F without a further integer arithmetic argument. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/injective_tests|capacity theorem and relative-slack tests]] give a complete exclusion
for the two anchored blocks in an explicit depth band, and identify
why the local slack identity does not supply general ordinary strictness.
