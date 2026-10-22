---
name: theory/g2_divergence/L793_compact_unit_frame_carrier/_proof
desc: |
  A Toeplitz commutator and persymmetry give the two-vector inverse
  recurrence; unit rank-one and border updates close a finite frame walk.
tags: []
sources: []
created: 2026-10-20T23:44:35Z
updated: 2026-10-20T23:44:35Z
---

# theory/g2_divergence/L793_compact_unit_frame_carrier/_proof

**Verification record.** Self-contained author proof by Plasma AI, tier 0.
All inversions in the finite ring are accompanied by an oddness condition.
The parity-window geometry is certified through L791; its integer lifts
are computed through unit matrices, not by lifting a field quotient at
a zero or even pivot.

## The two-vector displacement formula

Write J for reversal of N coordinates and Z for the lower shift,
Z_(i,i-1)=1. Directly from the Toeplitz entries,

\[
 TZ-ZT=e_0r^{\mathsf T}-s e_{N-1}^{\mathsf T},     \tag{1}
\]

where r_j=T_(0,j+1) for j<N-1, r_(N-1)=0, and
s_i=T_(i-1,N-1) for i>0, s_0=0. In particular s=Jr.
Multiplying by M=T inverse on both sides gives

\[
 MZ-ZM=-xu^{\mathsf T}+vy^{\mathsf T},             \tag{2}
\]

with x=Me_0, v=Ms, u^T=r^T M and y^T=e_(N-1)^T M.
Toeplitz persymmetry T=JT^T J implies M=JM^T J. Thus y=Jx
and u=Jv. Reading (2) at (i,j-1), for j>=1, proves

\[
 M_{ij}=M_{i-1,j-1}-x_i v_{N-j}+v_i x_{N-j},       \tag{3}
\]

with the out-of-range term at i=0 equal to zero. The first column is
x by definition. Formula (3) reconstructs all inverse entries without
division, even when every corner entry of M is even or zero. N=1
uses just its first column. The empty matrix is handled separately with
determinant 1 and two empty vectors.

The inverse array can therefore be expanded when needed and then
compressed again by x=M e_0, v=M ZT e_(N-1). This is an algebraic
representation of a known unit inverse, not a proof that arbitrary x,v
encode one. The initial carrier must be supplied with its unit-matrix
meaning; later updates preserve that invariant.

## Horizontal unit updates

For a one-column-center shift to the right, permute T's columns into
(1,...,N-1,0). For a left shift use (N-1,0,...,N-2). Let C=TP
and M_C=P^T M. In either case the new Toeplitz matrix T' differs
from C in one column j only, the last for a right shift and the first
for a left shift. With u that column difference,

\[
 T'=C+u e_j^{\mathsf T},\quad h=M_Cu,\quad
 \lambda=1+h_j.                                  \tag{4}
\]

The determinant lemma gives det T'=det C times lambda, with
det C=(-1)^(N-1)det T. If lambda is odd, direct multiplication
verifies

\[
 (T')^{-1}=M_C-h(e_j^{\mathsf T}M_C)/\lambda.      \tag{5}
\]

If lambda is even, (4) still computes the next determinant, but (5)
is refused. The unit-perimeter application below guarantees that every
actual horizontal carrier step has odd lambda. For N=0 a horizontal
step changes only the center coordinate and leaves the empty carrier.

## Vertical unit updates

To add one trailing row and column, write
T' with block rows (T,a) and (b^T,z). Set u=Ma, w^T=b^T M and
alpha=z-b^T Ma. Then det T'=det T times alpha, and if alpha
is odd,

\[
 (T')^{-1}=
 \begin{pmatrix}
 M+u\alpha^{-1}w^{\mathsf T}&-u\alpha^{-1}\\
 -\alpha^{-1}w^{\mathsf T}&\alpha^{-1}
 \end{pmatrix}.                                  \tag{6}
\]

Block multiplication verifies (6); its Schur determinant identity holds
even when alpha is not a unit. For the empty T this is just inversion
of the one supplied odd digit.

To remove the trailing row and column from a unit matrix T, partition
its inverse with block rows (E,f) and (g^T,h). The new principal determinant is
det T times h. If the new matrix is also unit, h is odd, and its
inverse is E-fg^T/h. This follows either by reversing (6) or by block
multiplication. Removing the last row of a one by one matrix gives the
empty carrier and determinant 1.

These formulas use only unit inverses and ring operations. Recompressing
the resulting Toeplitz inverse using (3)'s definitions preserves the
two-vector invariant at every step.

## A complete finite parity-window walk

For proposed top row r, left column c and side g, start with one valid
unit carrier at (r-1,c-1). Move across the top boundary to (r-1,c+g),
down the right boundary to (r+g,c+g), left across the bottom to
(r+g,c-1), and up the left boundary to the start. At each step use
(4)--(6) or their removal form, checking oddness before inversion.
This constructs all perimeter determinants and inverse carriers, or
rejects if a required unit is absent.

At top-boundary positions c<=n<c+g, the one-border determinant
formula using the top carrier computes S_(r,n) without inverting it.
Check that these g values are even. The two flanks S_(r,c-1) and
S_(r,c+g) are already unit carrier sites of the walk. Consequently
the completed walk and those top-run tests certify L791's weaker
top-run hypotheses over F_2. Its proof gives the full zero square and
the depth/nullity profile. Every inverse required by L792 is now an
output of the perimeter walk, so that theorem computes all interior
residues at the same q-bit precision.

This is not circular: the walk uses raw digit halos and its previous
carrier, not the unknown interior determinants or an asserted bottom
frame value. The geometry is a proposed finite input. Failure of a unit
or top-run test rejects that geometry; it is not silently repaired or
inferred from a finite list of successful windows. Infinite zero regions
and the selection of windows in a rung family lie outside this theorem.

## Local alphabet, coordinates and latency

For fixed q, each scalar cell holds a residue in R, a finite port-type
label and, when needed, a unit/validity bit. Addition, subtraction,
multiplication and odd-unit inversion are fixed finite functions. A dot
product is a chain of cells a_(t+1)=a_t+x_t y_t modulo 2^q, initialized
at zero. Copy cells broadcast vector entries; (3) then fills the inverse
grid by its diagonal recurrence. These give a bounded-degree arithmetic
circuit with graph radius one for every elementary relation. The
arithmetic identities above prove its propagation at every size.

At wall site (m,n), matrix coordinates are 0<=i,j<=m, the digit wire
is theta_(n+j-i), and vector coordinates are 0<=i<=m. The top,
bottom and side moves are the explicit unit steps above. Indices describe
wiring positions, not unbounded labels stored in a cell. Reversal,
column permutations and contractions are supplied wires or chains on
this growing graph; they are not asserted to be nearest-neighbor moves
on the original wall plane. Each relation can be subdivided by copy
cells without increasing the alphabet. The graph and its number of
evaluation stages depend on m and g; no conductor, multiplicative order
or target-output lookup table is used.

Combining this circuit with L789 supplies its digit wires from corrected
source digits. Where a source alignment n+ell is proved, the wire is
source column n+j-i+ell together with the correction and addition carry
at target column n+j-i. The first pair has ell=19. Another rung's
alignment and any negative-column boundary must be established separately.

Thus this is an unbounded-height arithmetic propagation mechanism on an
enlarged coordinate graph. It is not a fixed-radius code or finite
scalar tile system on the two-dimensional number wall. Establishing a
finite substitution description of these growing carriers, and forcing
nonzero witness coverage of the actual physical windows, remain separate
mathematical obligations.
