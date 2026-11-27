---
name: theory/models_computation/fixed_source_rigidity/L11312_sparse_integral_geometric_lift/_proof
title: "L11312: an eventual integral separator on a supplied sparse support — proof"
desc: "Complete author argument, with the original-source and finite-scope limitations retained."
tags: []
sources: []
created: "2026-10-29T22:04:17Z"
updated: 2026-10-29T22:09:38Z
---

# L11312: an eventual integral separator on a supplied sparse support — proof

***

## Integral circuits on an already supplied support

More generally let ell be a rational functional on a rational left kernel
of a binary matrix. Given a kernel row with ell!=0 and support at most s,
circuit elimination finds a circuit on a subset of this support with
ell!=0: if a contained circuit has zero ell, subtract a rational multiple
to remove one coordinate while preserving ell, and repeat. This terminates
at a useful circuit. No acquisition of the initial support is asserted.

A circuit of size u has row rank u-1. Choose u-1 independent columns;
their signed maximal minors give its integer relation. Division by the
entire coefficient gcd makes it primitive. For an h-by-h binary matrix B,
border by a first row and column of ones and use interior 1-2B. The
bordered determinant is (-2)^h det B. Its entries have absolute value 1,
so Hadamard gives |det B|<=(h+1)^((h+1)/2)/2^h. Summing the u
cofactor bounds proves the stated C_s. A one-coordinate circuit has norm 1.
Apply this with ell the evaluation at p/q. The row coefficient gcd is
separate from the complete original affine gcd used in the price below.

## A uniform sparse polynomial gap, including leading cancellations

Let an integer polynomial f have at most s terms, l1 norm at most H>=1,
and f(r)!=0, where r=p/q>1 is reduced. Define a as in the statement,
t0=min{j>=0:r^j>=2H}, G_s=t0 sum_(j=0)^(s-2)a^j with G_1=0,
and K_s=aG_s+t0. There is an effective D0 between 0 and deg f with

    |f(r)|>=(1/2) r^D0 p^(-G_s).

Order terms by decreasing degree. Delete the longest initial block whose
evaluation is zero, if such a block exists. The remaining polynomial has
the same nonzero value and every nonempty initial partial sum is nonzero.
Let its degree be D0. Normalize its partial sums as

    P_j=sum_(i=1)^j b_i r^(-g_i), 0=g_1<...<g_u, u<=s.

The denominator of P_j divides p^(g_j), so |P_j|>=p^(-g_j).
If there is a first gap g_(j+1)>=a g_j+t0, the remaining tail is at
most H r^(-g_(j+1))<=(1/2)p^(-g_j). Before that gap the offsets
satisfy g_j<=t0(1+a+...+a^(j-2))<=G_s. Subtract the tail from
P_j to obtain the claimed bound. If no such gap occurs, the last
offset is at most G_s, and the full rational sum has the stronger lower
bound p^(-G_s). Finally r^K_s>=2H p^G_s, so every k>=K_s gives

    |f(r)|>=r^(-k)||f||_pm.

The deletion is essential: (qX-p)X^(D-1)+1 evaluates to 1 at r for
arbitrarily large D. These polynomials have effective D0=0, not D.
If no leading partial sum vanishes one may keep D0=deg f and use
k+deg f>=K_s instead. The condition q not dividing the leading
coefficient suffices for that improvement by the rational-root denominator
criterion. The assumption f(r)!=0 is also essential, as qX-p shows.

## Paid native consequence and its missing acquisition

Apply the gap result with f the primitive circuit and H=C_s. The
[[theory/models_computation/fixed_source_rigidity/L11310_finite_geometric_consumer/_index|finite geometric consumer and exact original refund]]
give nonzero Phi_m and W<C_s(y0+1)r^(m+R). Its price identity makes
the displayed original-price condition contradictory. One may replace
odd(g) by 1 for a guarantee independent of a favorable odd refund.
All endpoints through m+R+k belong to the unchanged original. GE_bin
retains h=36 and its odd factor 9; no effective original-source credit is
automatically supplied.

When R<=2k, fixed m and fixed s, the price eventually holds if
q^3>p^2, since r^2/q=p^2/q^3<1. This applies at 9/8,243/128
and 2187/2048. For varying s, log C_s=O(s log s) and
K_s=O(a^s s log s). Since q>=2 forces a>1, the stated logarithmic
support condition gives K_s=o(k) and log C_s=o(k), proving the
conditional extension. Growing shifts still cost m log r; for example
m<=mu k is admissible if (2+mu)log r<log q. Arbitrary shifts and
unrestricted term count are not covered.

For s=5, C_s=20. Exact integer comparisons give K_s=4401952,
44286 and 11145486507 at the three native ratios. These deliberately
coarse constants do not claim practical finite cutoffs. They do explain
why a short finite positive rational zero reading does not refute eventual
bounded-sparsity separation.

The infinite q=2,p=3 control has q^3=8<p^2=9 and fails the real
price condition. The signed fixed points 0,-1 fail positive ordinary
source hypotheses. The exact 3x-1 cycles through 5,17 use the other
carry sign/chart, and the 5x+1 cycles through 13,17 have complete
multiplier 125/128<1. None is excluded by this conditional native result.
