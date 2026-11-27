---
name: theory/models_computation/L9895_finite_peak_cone_obstruction/_proof
desc: "Author argument with literal-integer compatibility and explicit scope."
tags: []
sources: []
created: 2026-10-28T09:00:00Z
updated: 2026-10-28T09:00:00Z
---

# theory/models_computation/L9895_finite_peak_cone_obstruction/_proof

***

Use the width-two peaks Z_(v,p), moments M, and odd exit E,k of
[[theory/models_computation/L9893_complete_window_odd_lift/_index|L9893]]. Let V be all nonzero primitive vectors in {0,1,2}^4,
where primitive means the gcd of the coordinates is one; |V|=65.
Use either height power p=0,1. For S(1)=0, let S on even positives be
a finite nonnegative real combination of H, all 26 width-one/two
moments, and the peaks Z_(v,p), allowing separate coefficients for
each q. Add an arbitrary real function Phi(lambda(E(n)),k(n)) to
S(E(n))+k(n), with the matched local data of L9894. All native
endpoints used below avoid 1.

The shared input `peak_cone.json` retains 53 native paths and positive
rational weights summing to one. Its paths refer to the retained
`balanced_paths.json` and `shuffled_paths.json` parity words. The
checker recomputes every endpoint, every parity/unit/halt and continuation
guard, each actual exit and its matched local data, and every histogram.
The complete weighted feature-drop vector is componentwise nonpositive;
188 columns are strictly negative. Every local indicator cancels and
the clock drop is zero. Nonnegative coefficients therefore yield a
nonpositive weighted readout drop, inconsistent with strict payment
on every edge of every path.

For finite lexicographic tuples, weak descent of the first coordinate
and the nonpositive weighted sum force every path drop to vanish.
Repeat coordinate by coordinate as in
[[theory/models_computation/L9894_window_moment_balance/_index|L9894's positive-weight argument]]. The conclusion again needs no lower bound.

## Why the full peak family is still open

For q=33,p=0 the filter v=(0,3,1,0) has strictly positive weighted
drop on this 53-path certificate. The SAME filter has strictly positive
drop on the 21-path moment balance. The checker evaluates both gains
from the literal endpoint windows using exact rational weights. This
refutes any extension of either certificate to all nonnegative filters.
The first filter is outside V, but its peak remains natural; the
common-denominator lower bound and the odd-edge lift remain valid.

This is not global payment and does not even assert that a finite
packet fit exists for the unrestricted peak family. An exact exclusion
of that family on a finite set of endpoints would require checking

```text
F_(q,p)(v)=sum_i y_i [1_[q(E(n_i))=q] Z_(v,p)(E(n_i))
                     -1_[q(E(m_i))=q] Z_(v,p)(E(m_i))] <= 0
for ALL v>=0.
```

For fixed endpoints this is a homogeneous piecewise quadratic
function of four variables. Its pieces use actual maximizing heights,
with exact comparisons of their quadratic forms. A finite list of
directions is not this universal inequality. The displayed v is a
counterexample to it for the retained weights.
