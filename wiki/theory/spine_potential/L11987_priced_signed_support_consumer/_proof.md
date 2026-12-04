---
name: theory/spine_potential/L11987_priced_signed_support_consumer/_proof
desc: "Author argument for L11987 at its stated scope."
tags: []
sources: []
created: 2026-10-29T13:45:00Z
updated: 2026-10-29T13:45:00Z
---

# theory/spine_potential/L11987_priced_signed_support_consumer/_proof

***

[[theory/spine_potential/L11987_priced_signed_support_consumer/_index|L11987]] states the precise claim.


Assume the complete finite supplier
[[theory/spine_potential/L11988_uniform_priced_coarsening_supplier/_index|L11988]],
with the explicit prices and inequalities in
[[research/spine_potential/late_source_green/class_coarsening/suppliers|RC]].
Induct on n simultaneously for all N>=1 and all four classes, with
beta=(70,95,95,129). The n=0 assertion and the full N<=512 base are
paid independently by L11986. For N>512 the first three rows of L11979
have earlier clocks and close by its rational supersolution.

In the R row let m=max(n-2,0). For m=0 the continuation vanishes.
For 1<=m<h_N it is paid by the finite preceding-window condition of
RC. If m>=h_N, put s=m-h_N<n. The actual shared vector u_z=H_s(z)
is nonnegative. For z<=1024 its full finite base price is available.
For a nonbase group I in B_J intersect X, the induction hypothesis at
s gives

```text
sum_(z in I)H_s(z)
 <=sum_(z in B_J intersect X)H_s(z)
 <=(2^J+1)F_X^s(2^J+1)<=beta_X(2^J+1).
```

L11985's exact support formula and the M-th RC inequality therefore give

```text
A_M+sum_z alpha_M(z)u_z
 <=eta_M [D_M+sum_z d_M(z)u_z].
```

The denominator is positive because h_N>=1 and every active pool is
nonempty. The affine identity identifies this fraction with
q_M xi_M^m. Summing yields S_m(N)<=sum eta_M<=27/20. This supplies
the R row at the current clock without assuming CS at all clocks in
advance. L11986's rational supersolution closes the induction.

As in the direct coarsening consumer, B_K subset J_(2^K+1) gives
G^n(K)<400 for K>=9; the finite base pays smaller K. Applying L11956
to the individual multiplier rows gives L529 and exponent 6. Its
positive-integrality step is unchanged. Every comparator future, prefix
and shared positive integer has been retained; the result is conditional
on the full quantified RC family, which is still open.
