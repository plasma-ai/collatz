---
name: theory/models_computation/pair_trace/L7802_record_sampling_counterexample/_proof
desc: "Proof of L7802: The actual record pair 27 and 82 defeats unit-factor sampling by the all-depth conditional Green mean at endpoint 4616."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7802_record_sampling_counterexample/_proof

***

The complete first-hit paths of 27 and 82 have length 45 to endpoint
4616, odd counts 33 and 32, and all preceding states strictly below
4616. They subsequently enter the cycle \(1,2\); in particular 4616
is noncyclic. The retained program follows the integer paths and checks
these facts, including every parity guard. Put \(c=3^{33}/2^{45}\).
Integer comparisons give

\[
c^3>1985^2,\qquad(c/3)^3>382^2.
\]

Hence the two terms alone give a strict lower bound \(1985+382=2367\).

For completeness, the upper certificate for \(J_8\) encloses (2) of
[[theory/models_computation/pair_trace/L7801_ternary_green_boundary/_index|L7801's exact conditional recurrence]].
Set \(D=10^{12}\). The integers 1414213562374 and 2449489742784,
divided by \(D\), are strict upper bounds for \(\sqrt2\) and
\(\sqrt6\); squaring their numerators and the preceding integers
checks both intervals. Round the resulting upper bounds for \(a,b\)
upward to denominator \(D\), and start from the upper bound for
\(C=(1-q)^{-1}\).

At each level \(k=1,\ldots,8\), form the guarded right side
\(1+bJ_{k-1}\) with upward rounding. Perform 40 substitutions of the
even resolvent \(v(r)\mapsto\mathrm{rhs}(r)+av(2r)\), starting
from zero. Every partial sum is bounded above by this rounded computation.
The true remaining tail is bounded above by
\(a^{40}3^kC\), because \(\max J_k\le3^kC\); use the enclosed
upper parameters and round this remainder upward as well. The resulting
bound at residue 4616 is exactly

\[
\frac{455320354935587}{200000000000}<2277.
\]

All comparisons and roundings use integers or rational numbers. There is
no floating-point sign decision, no omitted even-resolvent remainder,
and no truncation of the mathematical Green function. The strict gap
therefore refutes the displayed unit-factor claim even after restricting
to actual record paths. It does not refute any differently quantified
estimate.
