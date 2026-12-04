---
name: theory/models_computation/moving_height_blocks/L9762_paired_source_budget_cut/_proof
desc: |
  Argument for L9762, with exact native guards and its stated limitations.
tags: []
sources: []
created: 2026-10-28T12:55:00Z
updated: 2026-10-28T12:55:00Z
---

# theory/models_computation/moving_height_blocks/L9762_paired_source_budget_cut/_proof

***

## Paired transfer

The reference and companion edges are
n'=(2^a n-1)/3 and m'=(2^b m-1)/3. Substitute m=2^delta n+d:

\[
m'=2^{\delta+b-a}n'
 +\frac{2^b d+2^{\delta+b-a}-1}{3}.
\]

Thus delta'=delta+b-a and the stated d' preserve the full pair relation.
If the first different companion valuation is b=a+2q, q>=1, then
at that divergence delta=2q and d=(4^q-1)/3>0. This is because two
admissible inverse valuations at the same endpoint differ by an even
integer.

These algebraic states do not by themselves imply native positive
integrality. Both paths must retain their exact inverse congruences
and positive odd intermediates. In particular a rational pair shadow
is not automatically a path of one integer.

## Safe budget cut

At each subsequent paired edge a<=2 and b>=1, so delta decreases
by at most one. Starting at delta>=R, all first s<=R continuations
have delta_s>=R-s>=0. If d_s>0, then

\[
d_{s+1}=(2^b d_s+2^{\delta_{s+1}}-1)/3>0
\]

because delta_(s+1)>=0. Induction therefore keeps
m_s=2^delta_s n_s+d_s>n_s. Each n_s is at least the minimum of the
full reference path. No companion ending at any such s can improve
that minimum.

The reference must actually have all R remaining native edges. A
multiple of 3 may terminate it; the assertion does not bypass that
event. Nor does it prune longer companion paths beyond R.

## Why temporary dominance fails

The [[theory/models_computation/moving_height_blocks/L9759_greedy_inverse_minimum/_index|native counterexample to greedy inverse pruning supplies two explicit paths]].
At paired depths 14 through 18 their (delta,d) values are

\[
(0,6),\ (0,4),\ (-1,5/2),\ (-1,3/2),\ (-2,3/4).
\]

Thus a positive carry and zero exponent deficit can precede an
improving companion. At depth 14 the remaining reference budget is
7, so delta=0 does not meet the valid cut. The paired family ultimately
gives p=(27x+43)/32<x and reaches the actual first boundary three
edges sooner than x.

The evidence checks every paired identity on the exact input words
and on positive integer lifts. The safe cut itself follows for every
budget R by the induction above; no bounded-state search is used as
a universal argument. A uniform rule selecting an improving native
pair on every remaining source is open.
