---
name: theory/models_computation/weak_proper_interpretations/L5307_algebraic_pump_test_counterexample/_proof
desc: "Two diagonal tracks and a Pell family separate pump growth from uniform properness."
tags: []
sources: []
created: 2026-10-26T16:30:00Z
updated: 2026-10-26T16:30:00Z
---

# theory/models_computation/weak_proper_interpretations/L5307_algebraic_pump_test_counterexample/_proof

***

Use max-plus initial and final vectors with both entries zero and diagonal
matrices

    F = diag(1,-1),       T = diag(-sqrt(2),sqrt(2)),

with off-diagonal entries minus infinity. The two path weights are
#f-sqrt(2)#t and its negative, so their maximum is

    J(w) = |#f(w)-sqrt(2)#t(w)|.

If y is nonempty then #f(y)-sqrt(2)#t(y) is nonzero, by irrationality,
and J(y^k)=k J(y) tends to positive infinity.

For j>=0 define positive integers p_j,q_j by

    p_j+q_j sqrt(2) = (1+sqrt(2))^(2j+1).

Their sum tends to infinity. Algebraic conjugation gives

    |p_j-q_j sqrt(2)| = (sqrt(2)-1)^(2j+1) -> 0.

Thus w_j=f^(p_j)t^(q_j) has unbounded length and J(w_j) tends to zero.
Every fixed pump grows but the minimum over all long words does not.
This uses exact algebraic weights; it is not an integer-weight counterexample
and does not satisfy the Collatz weak-rule hypotheses.
