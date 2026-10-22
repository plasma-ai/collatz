---
name: theory/g2_divergence/L795_unit_wall_connectivity/_proof
desc: |
  Condensation propagates nonzero neighbors; a common recurrence prevents
  revival after a zero row. Minimal-row arguments give connectivity and
  periodic zero-component classification.
tags: []
sources: []
created: 2026-10-21T00:13:43Z
updated: 2026-10-21T00:13:43Z
---

# theory/g2_divergence/L795_unit_wall_connectivity/_proof

**Verification record.** Author argument by Plasma AI, tier 0. All
nonzero divisions in this proof occur over the field. When used for
integer walls, this theorem is applied only to their parity geometry;
the lifted arithmetic uses the unit formulas of L793.

## A zero row cannot revive

If any row is identically zero, let t>=0 be the first such row.
Row t-1 has a nonzero entry, with row -1 providing the convention
when t=0. Condensation at row t-1 says

\[
 S_{t-1,n}^{\,2}=S_{t-1,n-1}S_{t-1,n+1},          \tag{1}
\]

because the factor S_(t,n) vanishes. Starting from one nonzero entry,
(1) makes both neighbors nonzero, and iteration shows the entire row
t-1 is nonzero.

For t=0 the digit sequence itself is zero, proving all later determinants
zero. For t>=1, apply the top-row recurrence argument of L791 at every
center: each singular Hankel matrix of order t+1, with a nonzero
leading t-minor, has one normalized kernel polynomial q of degree t
and leading coefficient 1. Consecutive centers share t equations with
invertible coefficient matrix, so their polynomials agree. There is
therefore one global recurrence

\[
 \sum_{h=0}^t q_h\theta_{s+h}=0\quad(s\in\mathbb Z).
                                                               \tag{2}
\]

Every Hankel matrix of order greater than t has the nonzero kernel
vector q padded with zeros. Thus all rows m>=t are identically zero.
This also proves persistence when the originally specified zero row was
later than the first one.

## No isolated component of nonzero entries

Suppose a nonzero component does not meet row -1. Let r>=0 be its
smallest row and choose (r,n) in it. The entry immediately above is
zero, since otherwise it is a neighbor in the same component. At (r,n),
condensation gives

\[
 S_{r,n-1}S_{r,n+1}=S_{r,n}^{\,2}\ne0.            \tag{3}
\]

Both horizontal neighbors are nonzero and belong to the component.
Repeating this argument shows that the entire row r is in it and
nonzero, while the entire row r-1 is zero. This is impossible by
zero-row persistence (and directly impossible if r=0). Thus every
nonzero component meets row -1. That row is a connected line of ones,
so the graph is connected. A graph connection means a finite path;
no uniform length bound has been inferred.

## Periodic zero components

Suppose theta has period P. Every Toeplitz matrix of order P+1
has equal first and last columns, so row P is zero everywhere.
The first zero row t therefore exists with t<=P, and the preceding
argument makes row t-1 everywhere nonzero and every row m>=t zero.

Consider a connected zero component with a point above row t. Choose
its minimum row r<t and a maximal horizontal zero run in that row,
at columns c,...,c+g-1. The run is finite: a periodic row that is
not identically zero has no infinite zero run. Its two flanks are
nonzero. Every entry immediately above the run is nonzero by minimality
of r. The two upper corners are nonzero as well: condensation at a
nonzero flank, with its adjacent inside entry zero, gives

\[
 S_{r,c-1}^{\,2}=S_{r-1,c-1}S_{r+1,c-1}\ne0,
\]

and the same argument holds at c+g. These are exactly L791's
weaker top-run hypotheses. It supplies a g by g zero square with a
complete nonzero perimeter. The perimeter prevents any zero path from
leaving that square, so it is the whole connected component. Its bottom
frame must lie above t, as all rows at or below t are zero.

The terminal rows m>=t are themselves connected and cannot join any
such finite square across its nonzero frame. This proves the stated
classification. Periodicity also gives g<P for every finite square.

Finally, no nonzero vertex lies at row P or below. Projecting the
connected nonzero graph modulo horizontal period P therefore gives
a connected finite graph in -1<=m<P. A projected edge across the
seam is justified by the actual periodic matrix equality; it is not a
claim about reducing the physical addresses of a Collatz window.
