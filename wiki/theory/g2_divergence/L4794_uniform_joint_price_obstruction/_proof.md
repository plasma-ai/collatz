---
name: theory/g2_divergence/L4794_uniform_joint_price_obstruction/_proof
desc: "Complete author proof with its exact hypotheses and limitations."
tags: []
sources: []
created: 2026-10-28T17:07:03Z
updated: 2026-10-28T17:07:03Z
---

# theory/g2_divergence/L4794_uniform_joint_price_obstruction/_proof

[[theory/g2_divergence/L4794_uniform_joint_price_obstruction/_index|..]]

***

Iteration of the ordinary recurrence, followed by a 2-adic limit, gives

    a y_i+M F_i(b/a)=0 in Z_2.

All later states are ordinary integers, so the iterated remainder has
valuation at least the length times t. Distinct positive cut states are
strictly increasing. Identical tails would give identical states in Z_2
and hence as integers, so the selected tails are pairwise distinct.
A first binary difference is +1 or -1. Since a and M are odd,

    v_2(y_i-y_j)=t ell_ij.

The same-class hypothesis gives M|(y_i-y_j). Coprimality with b therefore
gives M b^ell_ij|y_i-y_j. The difference is nonzero and smaller in absolute
value than y_* because both states are positive. This proves the spacing
bounds.

Set D_i=sum_(j!=i) ell_ij and D=max D_i. Lagrange interpolation over
Q((X)) for a polynomial of Y-degree at most K yields

    P(X,Y)=sum_i P(X,F_i) product_(j!=i)(Y-F_j)/(F_i-F_j).

Each coefficient of the right side has X-order at least m-D. A nonzero
coefficient polynomial of degree at most d therefore forces d>=m-D if
m>D; when m<=D, d+D>=m holds automatically. On the other hand spacing
at each of the K other cuts gives

    b^D <= (y_*/M)^K.

Combining d+D>=m with this bound proves

    b^m <= b^d (y_*/M)^K.

Since a>b and M>=1, the proposed uniform rectangle is empty. If P has
actual Y-degree K, one nonzero highest-Y coefficient contributes at least
b^d(a y_*)^K to U_*: for h<=d, a^(d-h)b^h>=b^d. Thus

    U_* >= b^d(a y_*)^K >= (a M)^K b^m > b^m.

This also covers sparse monomial supports at the stated common precision.
It does not cover cancellation between monomials after evaluation,
unequal target orders, or divided coordinates with paid denominators.

Ordinary integrality is used to turn common-prefix divisibility into the
positive real spacing inequality. The statement remains true for complete-digit systems satisfying its premises and does not falsely exclude them.
A signed cycle lacks the selected distinct positive expanding states.
A literal quinary prefix supplies only its actual finite guarded data,
not an infinite bank with these hypotheses. No control is replaced by
fabricated binary-tail cuts.
