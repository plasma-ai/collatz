---
name: research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/source_prices
desc: "The four-choice source price is an explicit sufficient supplier; its continuous scalar relaxation retains three unequal cuts but does not propagate the half budget."
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:20:00Z
---

# research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/source_prices

The
[[theory/models_computation/pair_trace/L7792_ordered_source_slot_price/_index|source-price theorem]]
removes the matching optimizer from a stronger sufficient estimate.
For child $N$, set $t=N-2$, $y=T^t(m)$ and $p=o_t(m)$.
For $a,\eta\in\{0,1\}$, take the least positive $r$ of parity $\eta$
at least $(3^a y+a)/2$, skipping multiples of three if $p+a>0$ and
discarding $r>3^{p+a}$. Its benefit is
$$
6^{p+a+\eta}\bigl(R-(3^\eta r+\eta)/2\bigr)_+.
$$
The maximum $P_m(R)$ and its normalized sum
$\mathcal U_{N,h}(j^3)$ keep the original source slot; only the two
candidate steps are relaxed. The theorem bounds the literal head
unconditionally, and bounds every feasible height-compatible matching
by pricing each source slot once.

## Continuous upper price

Each slot is also bounded by
$$
6^p\max\{(R-y/4)_+,\ 6(R-(3y+1)/4)_+,\
36(R-(9y+5)/4)_+\}. \tag{1}
$$
The other mixed word has endpoint $(3y+2)/4$, so the smaller mixed cut
in (1) pays it. Dropping the positive affine shifts enlarges the price.
The resulting maximum has the exact hinge identity
$$
\max\{(1-z)_+,6(1-3z)_+,36(1-9z)_+\}
=(1-z)_++17(5/17-z)_++306(5/51-z)_+.
$$
The three cuts and slopes verify this directly. Summing over all actual
sources at time $t$ gives the enlarged price
$$
\frac14\{K_t(4R)+17K_t(20R/17)+306K_t(20R/51)\}. \tag{2}
$$
This is not the actual two-step transport identity.

For $h\le t$ and $j\ge17$, applying scalar parent half-budgets at
heights $h,h-1,h-2$, with monotonicity of $K(r)/r$, bounds (2) after
normalization by $1/2+5/12+5/12=4/3$.
Indeed the parent scales are $j+2$, at least $j$, and at least $j-2$;
their radius ratios to $R$ are respectively at least $4$, $4/3$ and
$(4/9)(1-2/j)\ge20/51$. The top two child heights are outside this
interior calculation. The
[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/failures|coprime scalar atom]]
shows that scalar propagation itself is false, rather than merely
poorly bounded by this calculation.

## Exact first tests and uniform sector

The [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/evidence/_index|evidence]] tests every admissible
window with $j\le20$ at child horizons
$11,13,22,55,120,240,400$. It checks literal-source domination, the
continuous upper bound, and the price plus a rational upper tail.
The same fixed ordinary sources are used across horizons.
The source interval $(16,32]$ is included literally wherever the head
contains it; a head-restricted interval sum is not labeled as the full
interval sum.

The stronger
[[theory/models_computation/pair_trace/L7794_six_weight_bounded_scale/_index|all-horizon sector certificate]]
pays UP for every $j\le32$. Larger $j$ remain open. The
[[theory/models_computation/pair_trace/L7793_bounded_scale_time_budget/_index|bounded-sector time budget]]
does not pay that growing-scale regime, because its constants grow
exponentially with the sector width.
