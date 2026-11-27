---
name: theory/models_computation/L7711_run_and_budget_feature_balances/_proof
desc: "Positive exact feature cancellation contradicts strict lexicographic payment and uniform scalar parity payment."
tags: []
sources: []
created: 2026-10-27T15:49:09Z
updated: 2026-10-27T15:49:09Z
---

# theory/models_computation/L7711_run_and_budget_feature_balances/_proof

This is the author-recorded proof of
[[theory/models_computation/L7711_run_and_budget_feature_balances/_index|L7711]].
The evidence reconstructs each feature map, checks every source is an
ordinary integer \(n>1\) with \(3\nmid n\), computes its actual
image, and verifies positive rational coefficients \(a_i\) satisfying

\[
\sum_i a_i=1,\qquad
\sum_i a_i\bigl(\Phi(n_i)-\Phi(T(n_i))\bigr)=0.
\]

All coordinates are checked with exact rational arithmetic. The three
complete supports are respectively 19, 297 and 519 distinct sources. No
statistical extrapolation or optimizer verdict is needed for this identity.

Suppose a finite tuple of real linear forms \(W\Phi\) were strictly
lexicographically decreasing on every unit edge. Its differences on the
retained edges would all be lexicographically positive. In a finite
positive combination of such vectors, take the earliest coordinate that
is a first nonzero coordinate of one of the vectors. Every earlier
coordinate vanishes, and that coordinate has positive sum. Therefore
the combination is lexicographically positive. Applying \(W\) to the
displayed zero identity is a contradiction.

For a scalar weak rank, each difference is nonnegative. Each retained
support contains both parities, as the replay checks. Strict payment on
every edge of either chosen parity would make at least one summand
positive, again contradicting the zero identity.

These deductions concern the exact feature map, even when its readouts
are allowed arbitrary signs and arbitrary real values. They do not assume
that the readout is natural-valued. Conversely the feature equations do
not concatenate distinct sources into an orbit. The literal signed
and quinary cycles obstruct all well-founded ranks by actual cyclic
descent; the present certificates have the different, limited purpose of
excluding three ternary feature classes.
