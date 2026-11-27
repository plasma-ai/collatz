---
name: theory/g0_cycles/nonlinear_supported_generation/L9124_short_packet_lattice_saturation/_proof
desc: "Local recurrences and finite pair graphs prove the stated short-packet lattice saturation."
tags: []
sources: []
created: 2026-10-29T03:47:02Z
updated: 2026-10-29T03:47:02Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9124_short_packet_lattice_saturation/_proof

***

Write a length-j block as u=(a_0,...,a_(j-1)), with prefix sums s_i, total A(u), and carry

\[
C(u)=\sum_{i=0}^{j-1}3^{j-1-i}2^{s_i},\qquad
T_u(x)=\frac{3^jx+kC(u)}{2^{A(u)}}.
\]

All state coordinates below are actual integer states satisfying every source recurrence. Replacing them by independently chosen formal residues would invalidate the proof.

## Binary two-letter columns

The four projected pair points (2^(a+b),3+2^a) are

| Pair | Point |
|---|---|
| 11 | (4,5) |
| 12 | (8,5) |
| 21 | (8,7) |
| 22 | (16,7) |

The graph visited by a cyclic binary exponent word has these pairs as vertices and triples abc as edges ab to bc. It is strongly connected on its visited vertices. If each vertex has only one outgoing edge, it is a directed cycle on at most four vertices; the exponent word then has primitive period at most four. Otherwise it contains a minimal strongly connected branched subgraph.

There are eight possible edges, hence 256 edge subsets. The complete subset test, using only reachability and outdegree, gives 21 strongly connected branched graphs and the following eight inclusion-minimal ones. The last two columns are gcds of all maximal minors of the indicated matrices.

| Triple edges | Augmented recurrence gcd | Projected feature gcd |
|---|---|---|
| 111,112,121,211 | 8 | 8 |
| 112,121,211,212 | 16 | 8 |
| 111,112,122,211,221 | 8 | 8 |
| 112,121,122,211,221 | 16 | 8 |
| 121,122,212,221 | 32 | 16 |
| 112,122,211,212,221 | 16 | 8 |
| 112,122,211,221,222 | 16 | 8 |
| 122,212,221,222 | 64 | 16 |

The evidence reconstructs this table from all edge subsets; this is a finite reduction of arbitrary word length, not an extrapolation from short cycles. For each graph the first three feature rows have rank three at every odd prime p. If the full four-row packet matrix had rank less than four, the state would be an affine function of the pair features modulo p. Parameterize its possible pair values by

\[
f_{11}=u,\quad f_{12}=u+v,\quad
f_{21}=u+v+w,\quad f_{22}=u+3v+w.
\]

This parameterization is valid over every field of odd characteristic; the powers of two in the feature differences are invertible. Each triple abc requires

\[
2^a f_{bc}-3f_{ab}-k=0.
\]

Use variables (u,v,w,k) to form its augmented row. The fourth-column entry is -1. The augmented-minor gcd in every row of the table is a power of two. Consequently the augmented matrix has rank four modulo every odd p, forcing k=0 modulo p. This contradicts p not dividing k and proves the first assertion.

## Three-letter local criterion

Take all available length-three columns of the integer source. The patterns in the statement supply types 111,112,121, whose first-three-coordinate determinant is 32. A rank failure modulo an odd p would therefore give

\[
x_i=u+v2^{S_3(i)}+wC_3(i)
\]

at every such column. The recurrence between the two triple starts inside each specified four-letter pattern gives the following equations in (u,v,w,k):

\[
\begin{pmatrix}
-1&8&-19&-1\\
-1&-16&-11&-1\\
-1&16&-11&-1\\
1&-16&-11&-1
\end{pmatrix}
\begin{pmatrix}u\\v\\w\\k\end{pmatrix}=0.
\]

The determinant is -512, invertible modulo every odd p. Thus k=0 modulo p, impossible for k=1. Only the four actual local recurrences are used, so the source need not be binary elsewhere and need not be closed.

## Localization and positivity

For an integer matrix of full row rank, the finite index of its column lattice in the ambient integer lattice is the gcd of its maximal minors. Rank four modulo every odd prime makes this index a power of two. Inverting two therefore makes the column lattice all of Z[1/2]^4.

Let b have first coordinate one and belong both to this localized lattice and to the relative interior of the convex hull of all columns. The lattice condition gives a solution alpha_0 over Z[1/2] to N alpha=b; the first row enforces sum alpha=1. Relative interior gives a real solution with every coefficient strictly positive. To see the latter even with redundant columns, average all columns to obtain an interior point and use a sufficiently small positive multiple of that average in a representation of b.

The integer kernel of the rational matrix spans its real kernel. Its Z[1/2]-span is dense there, since dyadic numbers are dense in the reals. Perturb alpha_0 by this kernel to reach the relatively open set of positive solutions. This proves the coefficient assertion, including the zero-dimensional case where the unique solution is already dyadic.

A proper face restricts the allowed columns. Its lattice need not equal the full matrix lattice. Nor does a local representation impose the next target's integer state, literal carry or closing endpoint. The result permits these arithmetic questions to be asked without asserting their answers.

The argument also applies at k=-1 at its stated primes, and it does not exclude a native control cycle. For multiplier five the carry features and recurrence matrix differ. None of these lattice facts alone is a cycle-descent theorem.
