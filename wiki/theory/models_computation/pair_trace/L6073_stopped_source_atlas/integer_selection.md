---
name: theory/models_computation/pair_trace/L6073_stopped_source_atlas/integer_selection
desc: "The two GE error intervals cover their full invariant interval; retaining one original integer is the unpaid restriction."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L6073_stopped_source_atlas/integer_selection

An infinite positive integer itinerary in the two blocks \(M_0,M_1\)
would diverge: each complete block expands by more than \(243/128\),
and each within-block prefix has clock greater than one. It is a
necessary unpaid instance for the occupation and improving-head routes.

## The fractional relaxation does not exclude it

Write \(y_k=x_{7k}\), \(\lambda=243/128\), and let \(L\) be the
limiting completion of a hypothetical infinite GE source. The block
error \(\delta_k=L\lambda^k-y_k\) obeys

\[
\delta_k=f_i(\delta_{k+1}),\qquad
f_i(d)=\frac{C_i+128d}{243},\quad (C_0,C_1)=(287,251).
\]

The tails lie in \(I=[251/115,287/115]\). Exact images are

\[
f_0(I)=[7237/3105,287/115],\qquad
f_1(I)=[251/115,7289/3105].
\]

Their union is \(I\), with overlap length \(52/3105>0\). Every point
in \(I\) therefore admits an infinite successive choice of inverse
branches remaining in \(I\). Interval pruning cannot remove it.

For \(\eta=L/128\), the fractions \(\{\eta\lambda^k\}\) must lie in

\[
W_0=[2264/3105,84/115],\qquad
W_1=[37/115,1003/3105].
\]

Each interval has length \(4/3105\), and their total length \(8/3105\)
is less than \(1/243\). Yet every point in their union survives the
relaxed relation that is allowed to choose its next integer digit.
Indeed its current window determines a current error in \(f_i(I)\);
inverting \(f_i\) yields an error in \(I\), and the covering supplies
at least one next branch.

For residues \((r_0,r_1)=(91,39)\), the actual integer block maps are
\(128u+r_i\mapsto243u+D_i\), with \((D_0,D_1)=(175,76)\).
The fractional digit in \(243f_k-128f_{k+1}\) for a transition \(i\to j\)
is \(D_i-r_j\):

| Transition | \(0\to0\) | \(0\to1\) | \(1\to0\) | \(1\to1\) |
|---|---:|---:|---:|---:|
| Digit | 84 | 136 | -15 | 37 |
| Least positive two-block source | 4699 | 5211 | 15015 | 15527 |

The finite arithmetic is checked by
[[theory/models_computation/pair_trace/L6072_finite_source_renewal/evidence/_index|the exact renewal and interval checks]].
A surviving fractional path may reselect integer parts at successive
overlaps. One fixed positive integer must instead obey the entire
recurrence at every depth. Total window length below \(1/243\) does
not supply that missing integer-selection theorem. No implication to
or from the classical Mahler \(3/2\) problem is claimed here.

## Complete first-intersection interface

Let \(E(y)\) be the maximum clock of all actual positive heads into
\(y\), including the empty head. On a nonrepeating original prefix
with \(A_j>1\) for every nonempty prefix, a strict gain must either
enter at time zero, with \(E(n)>1\), or first intersect at an endpoint
\(x_j\equiv2\pmod3\) using an alternate predecessor. The exact tests are

\[
E((2x_j-1)/3)>(2/3)A_j
\quad\text{if the original incoming step is even},
\]
\[
E(2x_j)>2A_j
\quad\text{if the original incoming step is odd}.
\]

Appending that edge and the remaining original suffix proves
sufficiency. For necessity take the first actual intersection of an
improving path with the original prefix. It cannot start at a proper
original suffix, whose relative clock is \(1/A_j<1\). If its incoming
predecessor were the original predecessor, it would have intersected
earlier. This gives exactly the two alternatives and the time-zero case.

The even-arrival test is vacuous on GE words: an isolated zero after
an odd step lands at residue 1 modulo three. An alternate odd
predecessor after an even arrival would require two consecutive zeros
or an initial even run. GE has neither. The odd-arrival and time-zero
cases are essential, but their inequalities are not supplied by naming
\(E\).

A restricted successful cell is

\[
n=91+10368u,\quad m=71+8192u,\quad u\ge0.
\]

The original follows 1101110, and the donor follows 1110101101110 to
the same endpoint, with relative clock \(81/64\). The incoming carry
is 36107 and divisor \(3^9\). In fact 111010 already takes \(m\) to
\(n\), with guard \(81m=64n-73\). The displayed progression guarantees
all its parities and integrality; it does not cover the other ternary
cells. It is a calibration for unequal counts and lengths, not a
universal selector.
