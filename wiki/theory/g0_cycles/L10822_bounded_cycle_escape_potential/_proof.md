---
name: theory/g0_cycles/L10822_bounded_cycle_escape_potential/_proof
desc: "Under no smaller actual cycle, visit potentials are bounded, phase independent in the limit and pointwise eventually stable."
tags: []
sources: []
created: 2026-10-29T06:50:00Z
updated: 2026-10-29T06:50:00Z
---

# theory/g0_cycles/L10822_bounded_cycle_escape_potential/_proof

***

Use the odd-coordinate graphs supplied by
[[theory/g0_cycles/L10820_unit_reset_cycle_graph/_index|L10820's unit-reset
representation]]: vertices (i,y) have y positive odd, c<y<2^(J+1)x_i,
and a retained edge is the actual successor S_c(y) at phase i+1 if it
still satisfies the next cutoff. Base and upper exits have potential zero.
Choose the least nonnegative graph potential, with value zero on every
bad-free directed cycle.

## Bounded visit potential and stabilization

Work with any positive odd forcing c, an actual source wholly
above c, minimum m, and the killed odd map: stop at the first value <=c.
Let

    B={c+2,c+4,...,m-2},    b=|B|=(m-c)/2-1.

Assume there is no actual cycle wholly above c with minimum below m. Then
any killed trajectory visits each value of B at most once. Indeed a repeated
value creates an actual periodic orbit; every value between the visits is
above c, and its minimum is below m. Thus every trajectory makes at most b
bad visits, even if its subsequent trajectory diverges or enters a larger
cycle.

Define Psi(y) to be this total number of bad visits, with Psi(y)=0 for y<=c.
Then, without assuming convergence of arbitrary orbits,

    0<=Psi(y)<=b,
    Psi(y)-Psi(S_c(y))=1_B(y)  for y>c.                       (6)

This is an existence proof, not an algorithm to compute an arbitrary Psi.
For the ordinary least-minimum source, its hypothesis is exactly the
leastness premise already in the whole-target argument.

The graph at J is a subgraph of that at J+1 in odd coordinates. In band
coordinates the inclusion is U->2U, h->h+1, and every formerly retained
edge keeps its reset nu. An old upper exit may be extended; a base exit
remains an exit. Therefore the least finite potentials are nondecreasing
on their common odd vertices. Under the global hypothesis above,

    0<=Phi_J(i,y)<=Psi(y)<=b,
    lim_(J->infinity) Phi_J(i,y)=Psi(y).                      (7)

To prove equality in the limit, take the finite trajectory prefix through
its last bad visit. It fits all source cutoffs once J is large enough.
Every finite prefix has a finite maximum; no bound on the entire future
orbit is needed. Because there are at most b bad visits, each individual
integer sequence Phi_J(i,y) eventually stabilizes. The limit is independent
of source phase. A common stabilization scale exists for the finite set
of all phase-tagged bad seeds, but no effective bound for it is supplied.

The global no-smaller-cycle hypothesis matters. A finite phase graph with
no bad cycle can still show the same bad odd value more than once before
an upper exit if the actual smaller cycle does not yet fit every phase.
The value-only bound b is not inferred merely from finite graph acyclicity.
Without the global hypothesis the elementary finite bound is K*b, the
number of phase-tagged bad vertices.

For the native19 control the complete first-return forest on B is

    17 -> 7 -> 13 -> 11 -> good cycle (19,31,49),
    9 -> base,
    15 -> 25 -> base (5).

The costs at 7,9,11,13,15,17 are respectively 3,1,1,2,1,4.
These six literal trajectories prove that no wholly-above-5 cycle has
minimum in B. They imply a global bound of 4 and are already represented
far enough to determine all bad-seed costs at J=0. The finite scale tests
recompute this, rather than extrapolating a numerical plateau.

**Consequence for scale arguments.** Scale coherence is real, but it supplies bounded potentials
under the very leastness premise used by the proof. Growing graph volume,
phase multiplicity or an increasing number of positive adjoint defects
cannot by itself force divergence of Phi. A c=1 source-conditioned identity
could still contradict (6); none has been derived. The next construction
must act on actual returns or on arithmetic tying distinct trajectories
together, rather than expect scale growth alone to close GAP17.

## First-return compression

For y in B, define H(y) as its next visit to B after a positive number of
actual odd steps, provided no value <=c has appeared first. If there is no
such finite return, leave H(y) undefined. This is a partial function on the
finite set B; defining it does not decide whether an unknown orbit returns.

A directed cycle of H is equivalent to an actual cycle wholly above c with
minimum below m. A cycle of H concatenates its finite literal excursions to
an actual closed walk. Conversely, the successive B-visits of any such
actual cycle give a cycle of H. For an acyclic H its finite height gives
Psi(y)=1+Psi(H(y)), with the terminal value zero after the last visit.

This removes artificial phase copies and identifies the exact missing event:
a repeated smaller odd value along an actual killed trajectory. The source
orbit itself lies outside B and supplies no edge of H by this construction.
An arbitrary upper exit cannot be declared terminal, and an unknown future
cannot be assigned to the base basin. No uniform bound on an excursion's
length or peak follows from this finite-state formulation.

Thus this is an exact computational reduction and a sharper diagnostic of
the flux attempt, not a new proof of recurrence. The source-marked constructions in the linked research page test actual
candidate trajectories; a transient smaller value does not force an H-cycle.

**Verification record.** Author-recorded proof. No independent or formal verification is asserted. The seven native graph tests illustrate the theorem; the general implication is the trajectory argument above.
