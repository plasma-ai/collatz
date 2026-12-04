---
name: theory/models_computation/moving_height_blocks/L9743_minimum_source_bellman/_proof
desc: |
  Exact minimum-original-source dominance and finite parameter cutoffs for insertion families with a common native tail.
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:20:00Z
---

# theory/models_computation/moving_height_blocks/L9743_minimum_source_bellman/_proof

***

**Verification record.** Complete author-recorded argument at the stated scope; no external theorem premise or independent review.

## Minimum-source dominance

An unpaid (j+1)-block original x has an actual j-th endpoint y and satisfies
mu_j(y)<=x<=z. Conversely, when mu_j(y)<=z, the actual original attaining
that minimum has an unpaid j-block prefix ending at y and the next actual
block ends at z>=mu_j(y). Taking minima proves the recursion. Every nonempty
fibre has a least original because its elements are positive integers <=z.

The endpoint cap gives x<=U implies B^j(x)<=P_j(U), by induction. If
mu_j(y)<=z, apply it to the actual original attaining that minimum to get
y<=P_j(z). Thus the apparently infinite right-hand side has a finite exact
restriction. The source intervals of L9742 offer a direct computation of it.

In forward form retain at each endpoint y and fixed boundary number j the
smallest unpaid original label l, together with its native history if needed.
Move it to B(y); discard it exactly when B(y)<l, and minimize labels on
merger. Any larger original at the same y follows the same future and is paid
no later. The minimum history is itself actual. Its original is never reset
to y, and its full cumulative identity 2^A y=d^T l+C transports normally.
No carries are averaged and different boundary numbers are not merged.

If U=min(z,B(z),...,B^r(z)), then mu_J(z)>U proves payment by boundary J+r
for every original reaching z at J. Previously paid originals are already
settled; an unpaid original is at least mu_J(z)>U and the native tail hits U.
An empty query at cutoff U proves this guard, but proves mu_J(z)=infinity
only at the full cutoff U=z.

## Finite cutoffs on a fixed endpoint family

Let the first native block of z have prefix carry C_i and put D=d^i,
q=(d-1)d^(i-1). L9734 supplies the increasing positive integer family

\[
 z_m=2^{qm}z+(2^{qm}-1)C_i/D,\qquad B(z_m)=B(z).
\]

Fix an incoming length J>=1 and a following length r>=1. All lifted members
share the following tail, whose minimum is U=min(B(z),...,B^r(z)). If U=1,
every original x>1 pays in that tail. Otherwise any match remaining unpaid
through the following tail must have x<=U and therefore
z_m=B^J(x)<=P_J(U). Rearranging gives

\[
 2^{qm}(Dz+C_i)\le DP_J(U)+C_i.
\]

Here Dz+C_i=2^A_i n_i>0 by the actual prefix identity. If P_J(U)<z no
member contributes. Otherwise the exact bound on m is

\[
 m\le\left\lfloor\frac{\lfloor\log_2
 \lfloor(DP_J(U)+C_i)/(Dz+C_i)\rfloor\rfloor}{q}\right\rfloor.
\]

Integer bit lengths evaluate it. Each of the remaining members is tested at
cutoff min(U,z_m) with full native support. For simultaneous insertions of a
fixed positive-sign word, each operation multiplies the source by at least
2^(q_i m_i). Hence sum_i q_i m_i<=floor(log2(P_J(U)/z)) bounds all coordinates.
No uniform bound on base endpoint, word length, or tail is asserted.

## Limits and controls

The universal statement mu_16(z)=infinity for all odd z>1 is exactly D16 and
remains open. The operator alone contains no control-separating estimate.
The native 3x-1 labels 5,17 and 5x+1 labels 13,17,27 survive its finite tests.
They cannot be discarded just because larger members of their insertion
families pay earlier. Forward dominance at an identical endpoint does not
imply backward monotonicity of incoming fibres under endpoint insertion.
