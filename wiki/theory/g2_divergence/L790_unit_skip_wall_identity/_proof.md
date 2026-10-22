---
name: theory/g2_divergence/L790_unit_skip_wall_identity/_proof
desc: |
  Desnanot-Jacobi proved as a universal polynomial identity, then eliminated
  to cancel the problematic pivot symbolically before specialization.
tags: []
sources: []
created: 2026-10-20T23:44:35Z
updated: 2026-10-20T23:44:35Z
---

# theory/g2_divergence/L790_unit_skip_wall_identity/_proof

**Verification record.** Self-contained author proof by Plasma AI, tier 0;
no independent review. The calculation is over a polynomial ring until
the final specialization, so no nonunit is cancelled in Z/(2^q).

## The polynomial condensation identity

For a generic square matrix, keep its central submatrix B and border it
by the first/last rows and columns. Over the fraction field of the
polynomial ring, B is invertible. Eliminating the two border column
vectors gives a two by two Schur complement C, with
det(A)=det(B)det(C). Each one-border minor is det(B) times the
corresponding entry of C, with the row/column order retained. Expanding
det(C) therefore gives the Desnanot-Jacobi identity. Clearing the power
of det(B) gives an equality of integer polynomials. It holds after any
specialization to any commutative ring. Size two is the ordinary two by
two determinant formula, with the empty determinant equal to 1.

For the contiguous Toeplitz minors this says

\[
 S_{r,n}^{\,2}-S_{r,n-1}S_{r,n+1}
   =S_{r-1,n}S_{r+1,n}.                            \tag{1}
\]

The conventions at rows -1 and below also satisfy (1) when used here.
For example its r=-1 instance is 1-1=0.

## Eliminating the even-pivot quotient

Use the notation of the statement. Equation (1) gives

\[
\begin{aligned}
 b_0d&=c^2-c_{-1}c_1,\\
 a_{-1}c_{-1}&=b_{-1}^2-b_{-2}b_0,\\
 a_1c_1&=b_1^2-b_0b_2,\\
 a_0c&=b_0^2-b_{-1}b_1,\\
 a_{-1}a_1&=a_0^2-tb_0.
\end{aligned}                                                   \tag{2}
\]

Here c_j denotes S_(m-1,n+j) in the first three lines only. Multiply
the first line by a_(-1)a_1, and use the next two lines to remove
c_(-1)c_1. The result is

\[
\begin{aligned}
 a_{-1}a_1b_0d
 &= (a_0^2-tb_0)c^2
    -(b_{-1}^2-b_{-2}b_0)(b_1^2-b_0b_2)\\
 &= b_0\bigl(-tc^2-b_0^3+2a_0b_0c
       +b_{-1}^2b_2+b_{-2}b_1^2-b_0b_{-2}b_2\bigr),             \tag{3}
\end{aligned}
\]

where the last equality uses
(b_(-1)b_1)^2=(b_0^2-a_0c)^2.

Regard all digits in the finite support as independent indeterminates
over Z. Their polynomial ring is an integral domain, and b_0 is a
nonzero polynomial: setting theta_n=1 and every other digit in its
support to 0 makes its Toeplitz matrix the identity. Cancel b_0 in
this polynomial ring. The resulting identity has integer coefficients,
so it specializes to every commutative ring, even when the specialized
b_0 is zero or a zero divisor. This proves the asserted identity.

## Finite-ring use and scope

In Z/(2^q), an odd element is a unit. If a_(-1),a_1 are odd, invert
their product in the proved identity. If b_0 is odd, invert it in
the first line of (2). Every read is in one of the four preceding
rows and within two columns, so Chebyshev radius four suffices. The
operation table for fixed q is finite and independent of row height.
Rows 0 and 1 are initialized from digits and the ordinary condensation
formula respectively.

Knowing a residue modulo 2^q determines its capped valuation, including
the value q at residue zero. It does not determine the integer
exact-zero flag: 0 and 2^q remain different integers with the same
residue. This limitation is not removed by either formula. At bounded
height the separate factorial precision bound of L789 is available.

If b_0 is an isolated zero in the parity wall, its earlier diagonals
a_(-1),a_1 lie on the nonzero immediate parity frame; that explicit
frame condition implies the skip rule's unit condition. No shape or
completeness theorem for arbitrary parity-zero regions is needed or
asserted here.
