---
name: theory/models_computation/L9894_window_moment_balance/_proof
desc: "Author argument with literal-integer compatibility and explicit scope."
tags: []
sources: []
created: 2026-10-28T09:00:00Z
updated: 2026-10-28T09:00:00Z
---

# theory/models_computation/L9894_window_moment_balance/_proof

***

Use the histograms, moments M_(w,s,t,p), and literal E,k from
[[theory/models_computation/L9893_complete_window_odd_lift/_index|L9893's transport and odd-run lift]]. Let lambda(n) be the local data of n:
f, ternary length, six leading ternary digits, and the transient entry
path from L9883's machine. Consider

```text
R(n)=Phi(lambda(E(n)),k(n))
     +sum_(w=1,2;s<=t;p=0,1) a_(q(E(n)),w,s,t,p) M_(w,s,t,p)(E(n)).
```

There are 26 raw moments, six at width one and twenty at width two.
All coefficients and Phi are arbitrary real values. The coefficient
selector in the moment sum is q, not arbitrary lambda.

The shared input `shuffled_paths.json` has 21 positive rational weights
summing to one, attached to literal unit paths with 485 or 1054 steps.
The full parity words and source and target integers are retained.
Every path has equal lambda and equal k at its two endpoints, with
exit terminal state q=33. The checker replays every native interior
and 32 following parity guards, and recomputes the exit arithmetic,
local data and complete histograms from the integers.

For every one of the 26 moments, the weighted source-minus-target sum
is exactly zero. So are all q-guarded moment columns. The local term
cancels separately on each path, not merely in aggregate. Therefore
the weighted sum of R's path drops is zero. Strict drop on every
native edge would make every path drop positive, a contradiction.

For a finite lexicographic tuple, the first coordinate must have
nonnegative drop on each path. Its zero positive-weighted sum forces
every path drop to be zero. Apply the same argument successively to
the remaining coordinates. All endpoint tuples would be equal,
contradicting the strict endpoint decrease forced by the native paths.
No lower bound is used in either argument.

The local data vary across paths. For example their exit f-values are
(33,1151,1,0,3), (33,1152,1,0,3), (33,1151,1,0,6) and
(33,1152,1,0,6), with multiplicities 5,8,1,7. Thus the balance does
not permit arbitrary H- or valuation-dependent moment coefficients.
It also says nothing about nonlinear recovery of the moment vector,
other widths or weights, or functions of the entire histogram profile.

The peak Z_((0,0,0,1),0), guarded by q=33 and evaluated at E(n),
has positive weighted drop on these same 21 paths. The checker derives
that gain directly from the actual height rows. Thus even this exact
balance does not extend to the nonadditive peak family. That escaping
term alone is not a rank: its lifted value has zero drop at 2->1.
