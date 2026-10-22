---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/frame_completion
desc: |
  Unit-core bordered minors repair both first unresolved cells, but fixed
  edge-hole closure fails on cyclic-shift Toeplitz matrices. A propagated
  inverse coordinate is supplied by two-vector unit carriers; a bounded
  description of their growing geometry remains open.
tags: []
sources: []
created: 2026-10-20T23:44:35Z
updated: 2026-10-20T23:44:35Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/frame_completion

**Standing: self-contained author derivations by Plasma AI, tier 0.**
The complete scalar-tile frame mechanism remains open. A uniform graph
algorithm with growing carriers is proved below. This page tests one
precise enlargement of the
[[theory/g2_divergence/L790_unit_skip_wall_identity/_index|unit-skip rule]],
then identifies the supported replacement coordinate.

## A ring-safe unit-core formula

Let A be an N by N matrix over a commutative ring. Choose increasing row
and column lists I,J of length N-d, with d>=1, such that
B=A[I,J] has unit determinant p. Let R,C be the increasing complementary
lists. Put

\[
 K_{uv}=\det A[I\mathbin{\Vert}u,J\mathbin{\Vert}v],
 \qquad u\in R,\ v\in C,                           \tag{1}
\]

where the core indices precede the appended index; they are not resorted.
Let eps be the product of the signs of the permutations I||R and J||C.
Then

\[
 \det A=\operatorname{eps}\,p^{1-d}\det K.          \tag{2}
\]

To prove it, reorder A into its core-first block form and eliminate the
off-diagonal blocks using B inverse. The Schur complement H has
K=pH entrywise, so det K=p^d det H. The reordered determinant is
p det H and differs from det A by eps. Only the unit p is inverted.
Equivalently, the cleared identity is a universal polynomial identity
proved first with generic invertible B and then specialized. This proof
does not divide by a possibly even condensation pivot.

For fixed d,q, (2) is a finite operation on d^2+1 residues modulo
2^q when p is odd. If d>=2, each K entry is a determinant of order
strictly less than N. They are generally gapped minors, not ordinary
contiguous number-wall entries. For d=1, K is the original determinant
up to the displayed ordering: that case alone is not a propagation rule.

If A has nullity d modulo 2 and B has order N-d and odd determinant,
every K entry is even. Otherwise an (N-d+1)-minor would be nonzero
modulo 2. For d<q, therefore,

\[
 \det A=\operatorname{eps}\,2^d p^{1-d}\det(K/2)
       \pmod{2^q}.                                \tag{3}
\]

Only K/2 modulo 2^(q-d) is needed, so K modulo
2^(q-d+1) suffices and is available from its q-bit residue. For d>=q
the determinant vanishes modulo 2^q. This is a justified precision
calculation, not cancellation of 2 in Z/(2^q). Selecting and propagating
the needed unit core and gapped minors remains a separate problem.

## The first unresolved cells

Use zero-based matrix indices for the 9 by 9 Toeplitz matrix at (m,n)=(8,76).
The two original frame branches have even denominators there for both signs.
The following d=2 cores nevertheless have odd determinants.

| Target base | I | J | p | R | C | K | eps | det A |
|---:|---|---|---:|---|---|---|---:|---:|
| 2201 | 1,...,7 | 0,...,6 | -5 | (0,8) | (7,8) | ((-8,5),(-7,-5)) | -1 | 15 |
| 4952 | 2,...,8 | 0,...,6 | -3 | (0,1) | (7,8) | ((-2,-7),(-4,-2)) | +1 | 8 |

Both identities are checked exactly and modulo 2^q, q=1,2,8,16.
The index lists, border minors and permutation signs are retained as input
witnesses. This is a successful local algebraic completion at these cells;
the K entries have not thereby acquired a closed update from neighboring
wall data. In particular they cannot silently be treated as supplied tiles.

## Why fixed edge holes do not close universally

An attractive bounded alphabet would label minors obtained by removing
rows and columns only within B positions of either edge, for one fixed
B. Both first tests above fit B=2. That proposal fails for every B>=1,
even over F_2 and even for a periodic rational binary digit stream.

Take N=4B, h=2B and the bilateral stream
theta_t=1 exactly when t=h modulo N. Its N by N Toeplitz matrix
A_(ij)=theta_(j-i), 0<=i,j<N, is the permutation matrix sending row
i to column i+h modulo N. It has determinant (-1)^h=1. The digit
stream is the expansion of -2^h/(2^N-1); its anchor is a unit and is
strictly between zero and the odd denominator. This is a valid rational
control, not an identified canonical Collatz rung or eligible orbit event.

Let

\[
 E_B=\{0,\ldots,B-1\}\cup\{N-B,\ldots,N-1\}.
\]

For a proper square submatrix obtained by deleting nonempty equal-size
row and column sets R,C, its determinant can be nonzero only if
C=R+h modulo N: otherwise a retained row has its unique nonzero
entry in a deleted column. But E_B and E_B+h are disjoint. Hence
R,C both contained in E_B is incompatible with a nonzero minor.
Every proper core using only those edge holes is singular, although
the target determinant is a unit. The claim holds for any nonempty
number of deleted rows allowed by that edge restriction.

This refutes universal availability of the proposed unit cores, not the
unit-core identity and not all finite local wall algorithms. In particular
the zero windows and long-range frame paths of a geometric construction
are outside its hypothesis. It also supplies no counterexample to a
restriction proved only on the actual consumer family.

## Supported replacement: a distributed inverse carrier

A moving interior-pivot path is one possible repair, but its closure would
need a new theorem. The selected replacement avoids that selection problem:
[[theory/g2_divergence/L793_compact_unit_frame_carrier/_index|L793]] carries
two vectors for a unit Toeplitz inverse. If T has order N, M=T inverse,
Z is the lower shift, x=M e_0 and v=M ZT e_(N-1), then

\[
 M_{i0}=x_i,\qquad
 M_{ij}=M_{i-1,j-1}-x_i v_{N-j}+v_i x_{N-j}\quad(j\ge1),
\]

with the out-of-range term at i=0 set to zero. This reconstructs the
inverse without any division. Unit horizontal shifts and vertical border
steps update the vectors by rank-one and Schur formulas. These steps use
q-bit arithmetic and invert only checked odd elements, even when all
corner inverse entries vanish. The cyclic-shift controls that defeat the
edge-hole scheme are handled by this representation.

The actual finite-window algorithm has two stages.

1. Starting from one upper-left unit carrier and raw digit halos, walk
   the unit perimeter. Test the proposed zero top run by one-border
   determinants without inverting them. L791's self-contained top-run
   theorem certifies the complete parity-square geometry. This constructs
   every needed perimeter inverse; it assumes no unknown bottom value.
2. [[theory/g2_divergence/L792_unit_frame_inverse_completion/_index|L792]]
   fills every interior residue. Depth at least q is zero modulo 2^q.
   At smaller depth, the closest unit frame is fewer than q wall steps
   away, and a Schur, complementary-inverse or column-replacement formula
   needs only a determinant of order below q. No precision above q is
   consumed.

For plus, walking from (4,75) generates S_(8,76)=15 on the bottom
frame. For minus, walking from (3,74) generates the 5 by 5 frame,
and its interior formula gives S_(8,76)=8. These are the cells where
the four-row rule stalls. Their inputs are L789's corrected digits,
small initial seed inverses, and the specified geometry. The target
determinants themselves enter only the independent control.

This is unbounded-height propagation on an enlarged coordinate graph:
residues occupy individual vector/circuit cells, and each arithmetic
relation has bounded ports and radius one. The two vectors have length N;
inverse expansion and dot products traverse growing arrays. Thus it is
not a fixed-radius code or bounded scalar tile alphabet on the ordinary
wall plane. This fixed-precision perimeter theorem alone does not handle
infinite parity-zero regions or an exact-integer-zero flag. Certified
nonzero residues already suffice for the physical-cover implication.

## Removing the seed and terminal-region gaps

[[theory/g2_divergence/L795_unit_wall_connectivity/_index|L795]] proves that
every parity-unit wall entry is connected by unit steps to row -1. Its
proof uses condensation and the fact that an entirely zero row has a
global recurrence and cannot revive. For a periodic sequence, every
nonterminal zero component is a finite framed square, and there is a
terminal zero half-plane.

[[theory/g2_divergence/L796_periodized_halo_wall_code/_index|L796]] applies
this to an auxiliary period 2m+1 made by repeating the one target
halo. The target matrix is unchanged, so its determinant is unchanged.
All unit carriers are found in a finite cylinder from the empty state;
no seed inverse is given. Finite windows use the preceding formulas.
The terminal region uses its parity recurrence rank bound, or a small
Schur complement from its last unit row. This computes every residue.
Increasing working precision to (m+1)^2+q+2 also recovers the exact
integer zero flag for binary digits, with a separate binary precision
axis of growing length.

The periodized construction is a complete arithmetic instrument on its
stated enlarged graph. It is not a claimed pattern theorem for the actual
wall away from the supplied halo. Its auxiliary period and seams never
replace the original physical address; only the certified target value
is exported. The first-pair four outputs are generated this way from
empty state, using auxiliary period 17 in each case.

## Remaining geometry and next discrimination

[[theory/g2_divergence/L794_word_loop_reciprocal_gluing/_index|L794]] gives
a fixed concatenation grammar for the arithmetic digit paths when exponent
coordinates undergo mediant addition. It does not by itself describe how
the parity windows, seed locations or inverse-vector patterns change.
The remaining ordinary-wall NW-RUNG-SUB question is whether those growing
coordinate arrays admit a finite substitution compatible with the same
source alignment and physical addresses. A new candidate must specify its
initial data, update and coordinate map, then reproduce both signs of
the original collision and the complete frame construction; merely relabeling
the stored vectors or enumerating their observed values is insufficient.

The independent NW-TO-WCM question is whether that construction forces
nonzero determinant halos to cover every required backward zero block,
with lengths giving a floor above the same C(n,V) on the common cofinal
eligible event set. The finite covers on the window-interface page are
an executable acceptance format, not the missing theorem. The general
arithmetic construction is now available, so a further pure evaluator
does not address the remaining input restriction. The next useful
invariant must constrain the actual corrected digit halos at the actual
eligible positions. Neither graph gluing nor a ring-safe calculation
establishes their nonzero-witness coverage.
