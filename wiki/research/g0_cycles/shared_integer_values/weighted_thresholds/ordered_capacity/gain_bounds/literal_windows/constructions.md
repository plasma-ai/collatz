---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/constructions
desc: Product aggregation fails, while exact record-preserving source placement leaves incompatibility in the middle windows.
tags: []
sources: []
created: 2026-10-28T11:45:01Z
updated: 2026-10-29T13:56:06Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/constructions

***

## Repaired local products

Let $r_i^*$ be the least ordinary source of a window that is at least
five, is not divisible by three and does not hit one during that window.
Among $r_i+jM_i$, $j=0,1,2$, one always works: for $j\ge1$, every
intermediate value exceeds that from $r_i$ by at least $2\cdot3^\ell$,
and at most one of $j=1,2$ is zero modulo three. Thus $r_i^*<3M_i$.
A nontrivial ordinary cycle necessarily has $y_i\ge r_i^*$, giving

$$
1/\rho=\prod_i(1+1/(3y_i))\le\prod_i(1+1/(3r_i^*)).
$$

If the opposite upper bound $\rho\prod_i(1+1/(3r_i^*))\le1$ held,
equality would force $y_i=r_i^*$ for every phase. At a record source
$n\ge5$, $u_in\le y_i<3M_i$ would then give exposure less than
$9(H-1)/(n3^t)<3/n\le3/5$, proving flatness. This conditional
implication includes the equality case.

The refutation of
[[theory/g0_cycles/L10325_window_product_surrogate/_index|L10325's proposed product bound]]
uses a genuine 31-prefix in a closed rational word.
Among 85 other retained all-steep words the raw source product passes
70 and the repaired product passes all 85. Those finite successes do
not survive the targeted prefix construction. Full window compatibility
remains open after the product failure.

## Exact numerator placement

Keep a genuine ordinary prefix from an integer $n$ and an inverse
integer suffix ending at $n$. A rational fixed point just above $n$
then meets every source cost for windows contained in the prefix or
starting in the suffix and wrapping into the prefix. Monotonicity
transports the same ordinary path on each such window.

An adjacent swap $(1,2)\mapsto(2,1)$ at positions $j,j+1$ changes
only $S_{j+1}$, by one, and gives

$$
\Delta N=2\cdot3^{K-j-2}2^{S_j},\qquad
\Delta y_0=\frac{2\rho}{9(1-\rho)u_j}.
$$

For $(K,E)=(306,485)$, source $n=77671$, a genuine prefix of length
32 ending at 523608245 and an inverse suffix of length 18, 6,320 such
swaps place the fixed source in $(77671,77671+10^{-15})$.
Protected windows pass, but the sole record moves to phase 75 and 60
source comparisons fail. The first chronological failure is phase 16;
the minimum vertex, at phase 75, lies in $(2222,2223)$.

[[theory/g0_cycles/L10324_sharp_record_height/_index|L10324 gives the exact record-source envelope]]
and explains why this cell cannot retain the intended record:
$72058<H_{\rm sharp}(306,485)<72059<77671$, despite
$99831<H<99832$. Source placement alone is insufficient.

## Repair preserving the record

Use $(K,E)=(3113,4934)$, where
$92358<H_{\rm sharp}<92359$ and $128086<H<128087$, so $t=18$.
Retain the actual 32-step prefix from 77671, append 100 exponent-one
steps to force a large excursion, and retain an inverse 18-step suffix.
Only the initial 32 steps are asserted to be an ordinary integer prefix.

If $p$ is the chosen prefix length, $m$ the middle length, $E_P$ the
prefix sum and $E_R$ the middle exponent sum, a one/two middle with
prefix sums $s_j$ must satisfy

$$
\max(j,E_R-2(m-j))\le s_j\le
\min(2j,E_R-m+j,E-E_P-\lceil(K-p-j)\log_2 3\rceil).
$$

The last bound retains record zero. The construction brackets the
desired numerator using the profiles $s_j(c)=\max(\mathrm{lower}_j,
\mathrm{upper}_j-c)$ and joins adjacent profiles, checking every
increment is one or two. This is a finite construction, not an assertion
that every endpoint pair has a feasible profile or arbitrary precision.

The saved word has fixed source in $(77700,77701)$, minimum in
$(77263,77264)$, and records at $0,306,506,812$, all steep. It retains
the intended record and passes every protected prefix/suffix window.
There are nevertheless 2,772 failing windows, beginning at phase 286.
The exact word is key `record_middle.word` in the evidence assets.
The separate direct checker recomputes every window; no rolling-window
or numerical search result is accepted without exact replay.

This repairs source and record placement but leaves the middle's
simultaneous source inequalities unpaid. The
[[theory/g0_cycles/L10323_literal_window_cost/_refutation|compressed many-dip construction passes every window and refutes that supplier]].
It retains a genuine integer path at each dip and permits their rational
values to vary along an affine return cycle. Its repeated singleton
integer sources leave injective occupancy as a separate open repair.
