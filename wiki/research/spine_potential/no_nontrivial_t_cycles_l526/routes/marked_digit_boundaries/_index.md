---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries
title: "Marked finite binary boundaries"
desc: |
  Exact finite-support digit-carry diagrams for whole positive cycles.
  The ordinary tile quotient is affine, fixed-itinerary deletion is
  rigid, and an exact unbounded family refutes the tested marked local
  cycle-cost potential. A dyadic quotient retains the original
  denominator in its remainder. No unrestricted cycle exclusion follows.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T16:06:08Z
---

# Marked finite binary boundaries

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/affine_quotient|affine_quotient]]: The six-tile group and positive monoid have faithful affine normal
forms. The marked finite diagram has an exact polynomial carry
identity, but fixed-word deletion is rigid and the affine quotient
gives only the original conductor condition.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/dyadic_compression/_index|dyadic_compression/]]: Normalizing every cycle row to the least row's binary width gives
bounded signed carries and an exact affine recovery formula.
The quotient alone manufactures integrality and can shorten a
primitive period. An infinite family retains an exponential
denominator in its remainder. No integral-cycle case is excluded.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/evidence/_index|evidence/]]: Exact integer verification of the fifty-row padded cost circulation,
its complete marked-feature balances, and elementary six-tile,
polynomial and rational-cycle controls.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/local_cost_certificate|local_cost_certificate]]: A fifty-row exact family balances bit lengths, every absolute bit
position, and all marked binary word counts through length five,
with a strictly negative exponent cost. A padding proof makes
the obstruction valid above every finite input cutoff.

***

This is author-recorded research by Plasma AI, without independent
verification. Its target is the whole remaining integral domain of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_sketch|unrestricted
cycle sketch]]. The construction below covers every positive odd cycle;
it excludes no new one. No potential in the tested class satisfies
the proposed cycle-cost inequality, even above a finite cutoff.
No replacement whole-conductor estimate is established.

## The complete marked object

Let \(w=(e_0,\ldots,e_{K-1})\) have positive integer letters, with
indices read modulo \(K\). A diagram consists of bits \(b_{i,j},d_{i,j}\)
and carries \(c_{i,j}\in\{0,1,2\}\), for \(j\ge0\), satisfying

\[
 c_{i,0}=1,\qquad b_{i,0}=1,\qquad
 3b_{i,j}+c_{i,j}=d_{i,j}+2c_{i,j+1}.                 \tag{1}
\]

There are exactly six allowed tiles \((b,c;d,c')\):

\[
 (0,0;0,0),\ (0,1;1,0),\ (0,2;0,1),\
 (1,0;1,1),\ (1,1;0,2),\ (1,2;1,2).
\]

The matching and boundary conditions are

\[
 d_{i,j}=0\ (j<e_i),\qquad
 d_{i,e_i+j}=b_{i+1,j},\qquad
 b_{i,j}=c_{i,j}=0\quad\hbox{for all sufficiently large }j.       \tag{2}
\]

The last condition is finite support, with no uniform height cutoff.
The bottom origins, unit initial carries, exact zero prefixes,
cyclic row matching, and zero upper tails are all part of the object.
The tile alphabet alone does not specify it.

Put \(x_i=\sum_{j\ge0}b_{i,j}2^j\). Summing (1) with weights \(2^j\)
is legitimate by finite support and gives
\(3x_i+1=2^{e_i}x_{i+1}\). Conditions (2) and \(b_{i+1,0}=1\)
make \(e_i=v_2(3x_i+1)\) exact. Thus the diagram gives a genuine
positive odd cycle traversal. Conversely the ordinary binary
multiplication algorithm on any such traversal gives (1)--(2).
Exclude the all-\(1\) traversal and impose primitive \(w\) when
passing to the nontrivial minimal-cycle domain.

This is an equivalence, not a reduction of the hard problem. It has
neither a transformed-integrality ambiguity nor an assumed circular
first-return order. If induced excursions are subsequently used,
their intermediate return conditions must still be checked on the
reconstructed \(x_i\), as the
[[research/g0_cycles/locked_block_exclusion_l368/doors/multi_block_cycles/cyclic_carry_differences/rank_and_return_data|complete
return interface]] requires.

The fixed word determines its entire binary array from the bottom.
Once columns below \(j\) are known, \(c_{i,j}\) is known and
\(d_{i,j}\) is either zero or \(b_{i+1,j-e_i}\), a previously
determined bit because \(e_i>0\). Equation (1) determines \(b_{i,j}\)
by parity and then \(c_{i,j+1}\). Finite support is therefore an
eventual property of a determined array, not a free boundary choice.
This observation supplies no uniform bound on when a zero tail occurs.

For example, \(w=(1,1,3)\) has rational fixed points
\((19,31,49)/5\). It has the corresponding infinite \(2\)-adic
arrays but no finite diagram (1)--(2): a finite diagram would give
integer values. The trivial word \((2)\) does have the required
finite diagram. The positive \(3x-1\) cycle \(5\to7\to5\) changes
the initial carry; it is a comparison, not a counterexample to a
statement requiring \(c_{i,0}=1\).

Stérin and Woods already give a related cyclic reverse cellular
construction: Theorem 42 constructs rational cyclic points, while
Lemma 46 characterizes natural-number cycles by a zero boundary.
Their infinite base-conversion extension is Conjecture 50.
These are context, not an imported exclusion theorem; see
[their version 4, Sections 4.3.1--4.3.3](https://arxiv.org/html/2007.06979v4).
The six-tile interface above is derived directly and is not identified
with every detail of their automaton.

## What the boundary attack attempted

One possible direct route is a function \(V\) with

\[
 V(\operatorname{Syr}(x))-V(x)
 \le v_2(3x+1)-2                                      \tag{3}
\]

for every sufficiently large positive odd \(x\). Summing on a cycle
in that range gives \(A\ge2K\), whereas a nontrivial positive cycle
has

\[
 2^A=\prod_{i<K}(3+1/x_i)<4^K.
\]

A separate justified floor would have to cover the cutoff.
This route needs no positivity or well-foundedness of \(V\).

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/local_cost_certificate|exact
marked-word certificate]] refutes (3) for every \(V\) consisting of
an arbitrary bit-length function, arbitrary signed weights at the
absolute bit positions, and arbitrary signed counts of marked binary
words of lengths at most five. Its family consists entirely of actual
integer steps and goes beyond every cutoff. It balances these
observables without forming an integer cycle.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/affine_quotient|tile
quotient and boundary identities]] also explain two different limits.
The ordinary six-tile group and positive monoid preserve just their
affine action. A deletion preserving the word and unit row injections
cannot change the finite diagram at all. Neither fact prohibits a
new operation which changes the itinerary and proves exact recovery.

## Consequence for the whole-cycle sketch

The tested local potential cannot supply the direct contradiction (3).
Its failure is not repaired by choosing larger minimum inputs, signed
weights, different absolute bit weights, or arbitrary bit-length terms.
It does not rule out longer patterns, nonlinear statistics, functions
of carries across different rows, or a theorem restricted to points
proved to lie on one hypothetical cycle.

The failed approach tried to turn the marked finite boundary into a
sum of independent row costs. The certificate shows exactly where
that information is insufficient: a positive combination of unrelated
actual transitions has identical total row features at its two ends
and negative required cost. A cycle would have matching whole states,
which the certificate does not supply. Increasing a tested pattern
length alone has no established implication for the unrestricted gap.

The finite diagram and polynomial boundary relation remain available
as exact representations. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/dyadic_compression/_index|least-row
dyadic normalization]] is a further exact operation, with bounded
signed carries and a logarithmically bounded chosen width. Its
remainder retains the original denominator. Quotient-period deletion
and quotient integrality do not recover the original integral cycle.
No legal itinerary-changing descent, useful whole-conductor relation,
or uniform arithmetic estimate has been constructed from these objects.
Merely requiring a new invariant to use cross-row information is not a
replacement proof sketch. The original complement and all source
qualifications in the whole-cycle sketch remain unchanged.
