---
name: theory/g0_cycles/L2790_positive_convolution_rational_maximum/_refutation
desc: "An explicit positive dyadic convolution raises the rational maximum and fails both integer-spacing guards."
tags: []
sources: []
created: 2026-10-27T13:22:00Z
updated: 2026-10-27T13:22:00Z
---

# theory/g0_cycles/L2790_positive_convolution_rational_maximum/_refutation

Take source w=(1,2,2) and target f=(1,1,3), both with D=5. Choose

```text
beta=(193131/16777216,11/8,2428309/2097152),
c=(15,3,0), H=(0,1,2), H_(j+3)=H_j+5.
```

Every beta is positive dyadic and thus has denominator coprime to D.
The labels j-c_j have distinct residues. Direct substitution gives
Z_j=3^c_j 2^H_(j-c_j) in every row, so the full transport hypotheses
hold. The literal rational cycles are

```text
(23/5,37/5,29/5) -> (19/5,31/5,49/5).
```

Their primitive periods are three. The maximum increases from 37/5 to
49/5. At forcing five the same words give ordinary integer phases
(23,37,29) and (19,31,49), and again the maximum increases.

The full lifts of the carries matter, even though their residues are
small. For the unit-forcing rational phases, the exact guard maxima are

\[
 \max_j(E_j-\delta_j)=\frac{1350737}{524288}>2,
 \qquad
 \max_j(E_j-\delta^{\rm ord}_j)
       =\frac{4285359}{2097152}>2.
\]

Thus neither guard in
[[theory/g0_cycles/L2788_integer_spacing_carry_descent/_index|L2788's ordinary conditional theorem]]
admits this counterexample. Conversely, failure of the rational maximum
principle does not refute that theorem or every source-dependent rewrite.
