---
name: theory/g2_divergence/L792_unit_frame_inverse_completion/_proof
desc: |
  Rank-depth divisibility, unit Schur complements, complementary inverse
  minors and column replacement give the four finite-ring formulas.
tags: []
sources: []
created: 2026-10-20T23:44:35Z
updated: 2026-10-20T23:44:35Z
---

# theory/g2_divergence/L792_unit_frame_inverse_completion/_proof

**Verification record.** Self-contained author derivation by Plasma AI,
tier 0, with the rank-depth theorem L791 as its one stated dependency.
All arithmetic below is in R=Z/(2^q). Write A=T_(m,n), N=m+1.

## Depth and unit data

L791 says the nullity modulo 2 is
d=min(i+1,g-i,j+1,g-j), so 2^d divides the integer determinant.
This proves the case d>=q. Otherwise d<q. A frame matrix B has
odd determinant, hence is invertible over R. Its full inverse may be
supplied or calculated by unit-pivot elimination: an invertible matrix
modulo 2 has an odd entry in the current pivot column after previous
unit pivots, and row swaps move it to the diagonal. This calculation
uses q-bit entries and unit inverses only. It is not asserted to be
a local update of one number-wall tile.

The empty matrix on row -1 has determinant 1 and an empty inverse.
This convention includes top-frame computations for r=0.

## Top and bottom

If d=i+1, the top frame at (r-1,n) has matrix B of order N-d,
the leading principal block of A. Partition A as

\[
 A=\begin{pmatrix}B&U\\V&W\end{pmatrix}.
\]

Multiplication by the block triangular matrix with lower-left block
-VB^(-1) and diagonal identity gives

\[
 \det A=\det B\det(W-VB^{-1}U).                   \tag{1}
\]

The remaining determinant has order d. This formula uses the full
border blocks U,V,W; knowing det B alone would not suffice.

If d=g-i, the bottom frame at (r+g,n) has matrix B of order N+d,
with A as its leading principal block. Let J be the last d indices.
The complementary-principal-minor identity gives

\[
 \det A=\det B\det((B^{-1})[J,J]).                \tag{2}
\]

For completeness, over the fraction field of a generic matrix with
invertible A, eliminate A to get a Schur complement H. The bottom-right
block of B inverse is H inverse, while det B=det A det H, proving
(2). Express inverse entries through the adjugate and clear powers of
det B. This is a polynomial identity, so it holds over any commutative
ring when det B is a unit, even if the specialized A is singular or
has an even nonzero determinant. No inverse of A is taken after
specialization.

## Left and right

For a left frame, B=T_(m,c-1) has the same order N as A and its
column-center difference is d=j+1. If d>=N, directly use det A,
a determinant of order N<=d. Otherwise, take the column permutation
P with order (d,...,N-1,0,...,d-1), and write C=BP. Its first
N-d columns already equal the first N-d columns of A. With E the
N by d matrix of the last d coordinate vectors, set
U=A[:,N-d:N]-C[:,N-d:N]. Then

\[
 A=C+UE^{\mathsf T},\qquad
 \det A=(-1)^{d(N-d)}\det B
        \det(I_d+E^{\mathsf T}C^{-1}U).            \tag{3}
\]

For a right frame B=T_(m,c+g), use the order
(N-d,...,N-1,0,...,N-d-1), replace the first d columns, and let
E consist of the first d coordinate vectors. The same formula (3)
holds. C inverse is obtained by permuting the rows of B inverse.
All needed new columns are specified target digits.

The determinant lemma used in (3) follows by taking the determinant of
the block matrix with blocks I_N, -C^(-1)U, E^T, I_d in two
orders of block elimination. It says
det(I_N+C^(-1)UE^T)=det(I_d+E^T C^(-1)U), over any commutative
ring. The sign in (3) is the sign of moving d columns past N-d
columns. Thus no determinant of even valuation is inverted here either.

## What is, and is not, bounded

Every branch uses one determinant of order at most d<q, ring operations
at q-bit precision, and frame data at wall distance d. These bounds
are independent of the size of the parity window and the row number.
The products in (1) and (3), however, contract vectors whose lengths
can grow with N. The inverse array has quadratic size in its matrix
order. Representing those entries as q-bit cells gives bounded cell
alphabets, but their dot products still require propagation along a
growing coordinate array. This proof is not a fixed-radius code on the
ordinary number-wall plane and supplies no closed update of that array.

Residues determine capped valuations, including the cap q for residue
zero. They do not decide whether the exact integer determinant is zero.
For nonzero-witness covers the residue is sufficient; for the full
alphabet with an exact-zero flag an additional argument is required.
