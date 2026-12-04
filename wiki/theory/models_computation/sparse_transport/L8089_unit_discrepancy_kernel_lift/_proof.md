---
name: theory/models_computation/sparse_transport/L8089_unit_discrepancy_kernel_lift/_proof
desc: "Complete author argument and exact limitations."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T03:12:43Z
---

# theory/models_computation/sparse_transport/L8089_unit_discrepancy_kernel_lift/_proof

***

Put E_(j,i)=epsilon_(i+j), 0<=j<w, 0<=i<=D. Let J have w columns,
column i being the coefficient vector of

    X^(q-w+1+i)(X^p-1), 0<=i<w.

These supports lie in 0,...,D. The entry (j,i) of T=EJ is
epsilon_(q-w+1+i+j+p)-epsilon_(q-w+1+i+j). It is zero before the
anti-diagonal i+j=w-1; on that anti-diagonal it equals the fixed first
discrepancy, +1 or -1. Every later entry has absolute value at most one.
After reversing rows, T is triangular with diagonal entries all equal to
that unit. Hence T is unimodular.

Successive substitution in a unit triangular system bounds each inverse
column's l1 norm by 2^(w-1): the successive absolute values are bounded
by the sum of the previous ones, starting with one. Put R=J T^-1 and

    P=I-RE.

Then ER=I, EP=0, and Pc=c for every integer kernel vector c. The
columns of P lie in the kernel and generate every such c through
c=sum c_i P_i. This establishes the full saturated kernel, not merely a
finite-index sublattice. Since each column of J has norm two and each
column of E has norm at most w,

    ||P_i||_1 <= 1+2w*2^(w-1)=1+w*2^w.

All later digits enter only through entries of absolute value at most one;
arbitrarily many later defects or different periods are allowed.

## Native scope

For positive integer endpoints obeying B Y_(j+1)=A Y_j+Md epsilon_j,
with A=3^40, B=2^63, M=A-B and d=3^19, the same repeated prefix gives

    B^q divides Y_p-Y_0>0,
    Y_p-Y_0 <= (rho^p-1)(Y_0+d), rho=A/B.

The divisibility follows by applying the recurrence to Y_(j+p)-Y_j
through the q agreeing digits and using gcd(A,B)=1. Positivity follows
from A>B and nonnegative offsets. At one fixed original source, p<=w
and q>=w-1 at unbounded widths would already contradict these bounds.
The full-kernel construction does not supply such repeated prefixes for
an arbitrary native code, so it does not prove their extinction.
