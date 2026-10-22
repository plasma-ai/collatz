---
name: theory/g2_divergence/L796_periodized_halo_wall_code/_proof
desc: |
  An auxiliary halo period bounds the unit graph; connectivity and zero
  geometry make its finite exploration complete. Terminal rank bounds
  and binary precision refinement finish every target determinant.
tags: []
sources: []
created: 2026-10-21T00:13:43Z
updated: 2026-10-21T00:13:43Z
---

# theory/g2_divergence/L796_periodized_halo_wall_code/_proof

**Verification record.** Author proof by Plasma AI, tier 0. Field geometry
is applied only modulo 2. Integer lifts use proved unit operations in the
finite ring; no quotient by an even determinant is taken.

## Auxiliary coordinates preserve the target

Let h_j=theta_(n-m+j), 0<=j<P=2m+1. Define the auxiliary bilateral
sequence a_j=h_(j mod P). Its Toeplitz matrix of order N=m+1
at center m has entries

\[
 a_{m+j-i}=h_{m+j-i}=\theta_{n+j-i},\qquad 0\le i,j<N,
                                                               \tag{1}
\]

since 0<=m+j-i<P. It is exactly the target matrix. The rest of the
auxiliary sequence is a chosen periodic extension and need not agree
with the original sequence. P depends on the matrix order alone.

## Empty-state exploration terminates with every unit

Work first at fixed precision q. By L795, the nonzero parity-wall
vertices lie in -1<=r<P and their quotient modulo P is connected.
Start with the empty inverse and determinant 1 on row -1. At an
adjacent candidate vertex, L793's horizontal or vertical formula computes
its determinant from the known unit carrier and raw auxiliary digits.
If the result is odd, its unit inverse update is legal and produces its
carrier. If it is even, the candidate is not entered as a unit vertex.

Every recorded carrier is correct by induction on these steps. Conversely,
a parity-unit vertex has a finite unit path from the empty row in this
same cylinder. Induction along that path shows it is eventually reached.
There are at most P(P+1) vertices, so a finite queue exploration ends
and has found precisely the units. It uses no direct determinant of an
unvisited matrix, no Gaussian seed solve, and no property of the original
sequence's multiplicative order. Inverses and determinants of a unit
matrix are unique, so choices among multiple arriving paths are consistent.

The finite-ring unit test is exact: a determinant is a unit modulo 2^q
if and only if its parity is nonzero. Thus exploring at precision q gives
the same unit graph as exploring over F_2.

## All nonunit target cases are covered

The completed unit mask identifies the first entirely zero parity row t,
with t<=P; if no earlier row is empty, row P is zero by periodicity.
L795 states that row t-1 is everywhere unit and all finite zero
components above t are framed squares.

For a target in such a square, its entire unit perimeter has already
been reached. Apply L792. Depth at least q forces residue zero; at
smaller depth its formula needs one determinant of order below q,
using a supplied unit-frame inverse. These small determinants may be
evaluated by the division-free permutation polynomial.

It remains to handle a target of order N with row m>=t. The proof
of L795 gives a global linear recurrence of order t over F_2.
Its shifted coefficient vectors supply N-t independent kernel vectors
in the target Hankel matrix. Thus its parity rank is at most t, and
integer row elimination modulo 2, lifted to integer row operations,
shows

\[
 2^{N-t}\mid\det T.                              \tag{2}
\]

If N-t>=q the residue is zero. Otherwise the leading principal
matrix B of order t, at the same center, is on unit row t-1.
Its inverse is in the explored graph. Partitioning the target as
the two block rows (B,U) and (V,W) gives

\[
 \det T=\det B\det(W-VB^{-1}U),                   \tag{3}
\]

where the remaining determinant has order N-t<q. The empty core
t=0 is allowed. Formula (3) is the unit Schur identity, not division
by the possibly zero or even target determinant. This proves the complete
q-bit calculation. Since m=(P-1)/2<P, the finite cylinder always
contains the target row.

## Exact-zero refinement for binary digits

For a binary N by N matrix, the determinant's permutation polynomial
gives |det T|<=N!. Also N!<=N^N<=2^(N^2). Choose

\[
 p=N^2+q+2.
\]

Then 2^(p-1)>N!, so the signed representative of det T modulo
2^p in [-2^(p-1),2^(p-1)) is its exact integer value. Apply the
proved algorithm at precision p. The residue modulo 2^q, capped
valuation and exact-zero flag follow from that integer. This larger
working precision is an explicit cost; a fixed q-bit residue alone
would not distinguish zero from a nonzero multiple of 2^q.

## Fixed primitive alphabet, growing geometry

At fixed q the macro arithmetic uses q-bit residues. For the exact-zero
refinement, represent every p-bit residue as p separate binary cells.
Ripple addition/subtraction and shift-and-add multiplication use Boolean
gates and binary carry/borrow cells of bounded degree. An odd unit u
can be inverted without an unbounded-value primitive by the finite sum

\[
 u^{-1}=\sum_{j=0}^{p-1}(1-u)^j\pmod{2^p},         \tag{4}
\]

because u times the sum equals 1-(1-u)^p and 1-u is even.
This uses only the same binary addition and multiplication circuits.
Oddness is read from the low bit before an inverse output is consumed.
The signed-representative and zero/capped-valuation outputs also have
finite Boolean circuits. The number of stages depends on p; the cell
alphabet does not.

Exploration control can be realized without storing absolute coordinates
inside a cell. Place reached flags on the P-column cylinder and initialize
its empty row. At each stage unreached vertices receive candidate updates
from reached neighbors, with a fixed priority for simultaneous arrivals.
At most P(P+1) rounds suffice by the path bound in this finite graph.
Each candidate arithmetic circuit is attached to its vertex; inactive or
nonunit candidates leave its reached flag unset. Array scans and component
selection can likewise be unrolled into finite Boolean circuits on this
supplied geometry. Copy cells bound fan-out. Every elementary relation
then has fixed alphabet, bounded ports and graph radius one.

These are enlarged-coordinate circuits: a wall vertex has an inverse-vector
fiber, arithmetic workspace and a precision axis. The source digit wire
at auxiliary coordinate j is the supplied halo position j modulo P;
equation (1) identifies the target output with the original wall point.
If L789 supplies the digits through a proved source shift ell, its actual
input indices are n-m+j+ell together with the correction data at n-m+j.
This formula is independent of the original conductor and order.

The required original halo radius is m, and the circuit size, precision
axis and latency grow with m. The result is not a fixed-radius code on
the ordinary wall plane and does not assert a finite substitution of its
tiles. Nor does the auxiliary period P justify changing an original
physical address: it certifies only the equality of the one target matrix
in (1). Nonzero original determinants may then enter the physical-cover
interface, but their sufficient occurrence is not proved here.
