---
name: theory/models_computation/L11859_positive_native_filter_price/_proof
desc: "A constant output of a nonnegative integer filter gives an exception-free bound on its original positive native source; proof."
tags: []
sources: []
created: 2026-10-29T10:15:00Z
updated: 2026-10-29T10:15:00Z
---

# theory/models_computation/L11859_positive_native_filter_price/_proof

***

**Standing.** Author-recorded.

Put r=9/8 and g=g_0.

Suppose c_j>=0 are integers, not all zero, and

    sum_j c_j e_(i+j)=s, 0<=i<=m.

Retain the native word through index m+d, where c_d is the last nonzero
coefficient. For A_i=sum_j c_j g_(i+j),

    8A_(i+1)=9A_i+s,
    8(A_(i+1)+s)=9(A_i+s), 0<=i<=m.

Because A_0>0 and s>=0, integrality gives

    8^(m+1) divides A_0+s, hence 8^(m+1)<=A_0+s.

Also 8(g_(j+1)+1)=9(g_j+1)-(1-e_j), so g_j+1<=r^j(g+1). Therefore

    A_0+s=sum_j c_j(g_j+e_j)<=c(r)(g+1),
    g >= 8^(m+1)/c(r)-1.                        (positive-cone price)

This has neither a root exception nor a tail-norm subtraction. For a
window starting at u, use x^u c(x); the factor r^u is charged to the same
original g, not absorbed into a new endpoint.

Existence is the finite integer-cone problem Qc=0, c>=0. Its real
separation alternative is a vector a with a dot Q_j>0 on every allowed
column, equivalently a strictly increasing score

    V_j=sum_(i<m)a_i e_(j+i)

on the sliding binary windows. A rational feasible ray must be cleared
to primitive integer coefficients before applying the price. A small
real normalized vector does not pay that coefficient cost.
