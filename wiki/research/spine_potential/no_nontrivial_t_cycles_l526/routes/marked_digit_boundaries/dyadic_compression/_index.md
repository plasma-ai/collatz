---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/dyadic_compression
title: "Dyadic normalization retains the original denominator"
desc: |
  Normalizing every cycle row to the least row's binary width gives
  bounded signed carries and an exact affine recovery formula.
  The quotient alone manufactures integrality and can shorten a
  primitive period. An infinite family retains an exponential
  denominator in its remainder. No integral-cycle case is excluded.
tags: []
sources: []
created: 2026-10-20T15:53:03Z
updated: 2026-11-25T14:15:46Z
---

# Dyadic normalization retains the original denominator

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/dyadic_compression/evidence/_index|evidence/]]: Exact rational checks of normalized carries, full-conductor recovery,
a falsely shortened primitive quotient, and an unbounded-denominator
family. These are controls for a failed descent, not cycle exclusions.

***

This is author-recorded research by Plasma AI. The construction applies
to every hypothetical cycle in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_sketch|surviving
integral domain]], and more generally to the positive rational cycles
specified below. It gives an exact quotient with bounded signed carries,
but no arithmetic descent. Retaining its remainders retains the original
divisibility condition; discarding them does not preserve that condition.
The rational controls are not counterexamples in the integral domain.

## Why use the least row?

For an actual positive odd cycle of minimal odd period \(K\), write
\(A=\sum e_i\), \(\Delta=2^A-3^K\), and \(m=\min_i x_i\).
The qualified L328-backed estimate in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_sketch|whole-conductor
sketch]] is

\[
 \frac{\Delta}{2^A}>\frac1{1024K^{14}}.
\]

On the other hand,

\[
 \lambda=A\log2-K\log3
 =\sum_{i<K}\log\left(1+\frac1{3x_i}\right)
 <\frac K{3m},\qquad
 \lambda=-\log(1-\Delta/2^A)>\Delta/2^A.
\]

Consequently the binary width of the least row obeys

\[
 m<\frac{1024}{3}K^{15},\qquad
 h=1+\lfloor\log_2m\rfloor<10+15\log_2K.                 \tag{1}
\]

This necessary estimate retains L328's tier and Rhin source-proof
qualification. It is not a new verification floor or cycle exclusion.
It suggests exposing only \(h\) high bits of every row. The question
is whether that operation also controls the arithmetic left in the
discarded low parts.

## The exact normalized object

Let \(w=(e_0,\ldots,e_{K-1})\) be a positive integer word with
\(\Delta>0\). Put

\[
 E_i=\sum_{j<i}e_j,\qquad
 \rho=\sum_{i<K}3^{K-1-i}2^{E_i},\qquad x_0=\rho/\Delta,
 \qquad 2^{e_i}x_{i+1}=3x_i+1.
\]

The indices are cyclic. Assume all \(x_i\ge1\), and choose an integer
\(1\le h\le1+\lfloor\log_2\min_i x_i\rfloor\). Define

\[
 \begin{aligned}
 M&=2^{h-1},&
 b_i&=\lfloor\log_2x_i\rfloor-h+1,\\
 q_i&=\left\lfloor x_i/2^{b_i}\right\rfloor,&
 r_i&=x_i-2^{b_i}q_i.
 \end{aligned}                                                 \tag{2}
\]

Thus \(b_i\ge0\), \(M\le q_i<2M\), and \(0\le r_i<2^{b_i}\).
The new exponent and carry are

\[
 a_i=e_i+b_{i+1}-b_i,\qquad
 \kappa_i=2^{a_i}q_{i+1}-3q_i.                               \tag{3}
\]

They satisfy

\[
 \begin{gathered}
 a_i\in\{1,2\},\qquad \sum_i a_i=A,\\
 2^{a_i}q_{i+1}=3q_i+\kappa_i,\qquad
 2^{b_i}\kappa_i=3r_i+1-2^{e_i}r_{i+1},\\
 1-2^{a_i}\le\kappa_i\le3.
 \end{gathered}                                               \tag{4}
\]

To check the exponent range, put \(z_i=x_i/2^{b_i}\in[M,2M)\).
Then \(2^{a_i}z_{i+1}=3z_i+2^{-b_i}\). Its right side is
greater than \(3M\) and less than \(6M+1\le7M\). An exponent at
most zero or at least three is therefore impossible. With
\(f_i=r_i/2^{b_i}\in[0,1)\), the second identity in (4) gives

\[
 \kappa_i=3f_i+2^{-b_i}-2^{a_i}f_{i+1},
\]

which proves the integer carry bounds. If the original rows are
integers, \(r_i\le2^{b_i}-1\), so the upper bound improves to
\(\kappa_i\le2\).

Negative carries occur even on genuine positive odd steps at arbitrarily
large inputs. For \(M=2^j\), \(j\ge2\), the step
\[
 2M-1\longmapsto3M-1,\qquad e=1
\]
has normalized data at width \(h=j+1\)
\[
 (b,b')=(0,1),\quad (q,q')=(2M-1,3M/2-1),\quad
 a=2,\quad\kappa=-1.
\]
This is a local-step obstruction to nonnegative-carry closure, not a
nontrivial cycle or a counterexample to a separately proved
cycle-specific restriction.

## Recovery and the unchanged conductor

Put \(P_i=\sum_{j<i}a_j=E_i+b_i-b_0\), and form the signed numerator

\[
 R=\sum_{i<K}\kappa_i3^{K-1-i}2^{P_i}.
\]

The exact global identities are

\[
 R=\Delta q_0,\qquad
 \rho=2^{b_0}R+\Delta r_0.                                \tag{5}
\]

One proof sums (4) with the indicated weights. Equivalently, for
\[
 F_i(x)=\frac{3x+1}{2^{e_i}},\qquad G_i(u)=2^{b_i}u+r_i,
\]
the new maps are
\[
 G_{i+1}^{-1}F_iG_i(u)=\frac{3u+\kappa_i}{2^{a_i}}.
\]
Their cyclic composition is conjugate by \(G_0\) to the original
one. Comparing constant terms gives (5).

The quotient \(q_i\) is integral for every rational input in this
domain. In particular, \(\Delta\mid R\) is automatic and does not
imply \(\Delta\mid\rho\). If
\[
 g=\gcd(\Delta,\rho),\qquad d=\Delta/g,
\]
then the reduced denominator of \(r_0\) is **exactly \(d\)**:
subtracting the integer \(2^{b_0}q_0\) from \(\rho/\Delta\)
cannot change its reduced denominator. Thus original integrality
holds exactly when \(r_0\) is an integer. At a least row with
the maximal allowed width, \(b_0=0\) and \(0\le r_0<1\), so this
condition is precisely

\[
 r_0=0.                                                     \tag{6}
\]

Conversely, retain the positive word \(e\), the nonnegative heights,
the width conditions, and the full cyclic remainder equations (4).
Then \(x_i=2^{b_i}q_i+r_i\) recovers every original transition.
For the integral domain the reconstructed rows must be positive odd
integers; this also makes each \(e_i\) the exact valuation.
The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/uniform_closure|positive-word
bridge]] shows that \(\Delta\mid\rho\) suffices for those original
integer rows. It does not make arbitrary normalized quotient rows
odd, replace their carries by one, or justify deleting remainder data.

Every cyclic change of affine coordinates preserves the full
composition's multiplier \(3^K/2^A\): the coordinate multipliers
cancel. This particular normalization therefore leaves \(K,A,\Delta\)
unchanged before any period deletion. A second multiplicative
relation does not follow from the coordinate change itself.
This statement concerns coordinate changes, not every nonlinear
operation that might use the retained data.

## A primitive word with a falsely shortened quotient

The word
\[
 e=(1,1,1,2,1,4)
\]
is primitive, with
\[
 K=6,\quad A=10,\quad\Delta=295,\quad\rho=745,\quad g=5,
 \qquad
 x=\frac1{59}(149,253,409,643,497,775).
\]
At width \(h=2\), its exact normalized data are
\[
 \begin{aligned}
 b&=(0,1,1,2,2,2),\\
 q&=(2,2,3,2,2,3),\\
 a&=(2,1,2,2,1,2),\\
 \kappa&=(2,0,-1,2,0,-1),\\
 r&=\frac1{59}(31,17,55,171,25,67).
 \end{aligned}                                              \tag{7}
\]
Here \(R=590=2\Delta\), and even the sharper integral carry bound
\(\kappa_i\le2\) holds. The quotient rows, new exponents and carries
all have period three. Deleting their second copy leaves a valid
signed-carry quotient with \(K'=3,A'=5,\Delta'=5,R'=10\).
The original word and remainder data do not have that period.
The omitted denominator 59 is not recovered from the shortened
quotient. Primitivity of the original itinerary is therefore
insufficient to justify this deletion.

Endpoint matching has the same problem for induced paths. The actual
integer excursion
\[
 23\longmapsto35\longmapsto53\longmapsto5
\]
has \(e=(1,1,5)\). At width \(h=3\) its successive heights and
quotients are
\[
 b=(2,3,3,0),\qquad q=(5,4,6,5).
\]
The quotient returns to 5, but the original endpoints differ.
The new exponents are \((2,1,2)\), with sum 5 rather than 7,
because \(b_{\rm end}\ne b_{\rm start}\). The corresponding
carries are \((1,0,2)\). This agrees with the
[[research/g0_cycles/locked_block_exclusion_l368/doors/multi_block_cycles/three_band_rank_rotation|integer
first-return counterexample]]: quotient matching neither identifies
the full endpoint nor establishes circular first-return order.
All intermediate itinerary and return conditions remain necessary.

## An unbounded denominator behind a one-bit quotient

For every \(K\ge8\), take the primitive word
\[
 e=(1,\underbrace{2,\ldots,2}_{K-1}),\qquad A=2K-1.
\]
Direct summation gives
\[
 \Delta=2^{2K-1}-3^K,\qquad
 \rho=2^{2K-1}-3^{K-1},\qquad
 \gcd(\Delta,\rho)=1.                                      \tag{8}
\]
The gcd assertion follows from
\(\rho-\Delta=2\cdot3^{K-1}\) and \(\gcd(\Delta,6)=1\).
Set
\[
 \eta=\frac{2\cdot3^{K-1}}{\Delta}.
\]
Since \(2(3/4)^K<1/4\) for \(K\ge8\),
\[
 \Delta>2^{A-1},\qquad 0<\eta<2/9.
\]
The original rows are
\[
 x_0=1+\eta,\qquad
 x_i=1+(3/4)^{i-1}(1+3\eta/2)\quad(1\le i<K).             \tag{9}
\]
They obey the prescribed transitions and close because
\(\eta=(3/4)^{K-1}(1+3\eta/2)\). The least row is \(x_0\);
only \(x_1\) is at least 2, and it is less than \(7/3\).
Thus \(h=1\) gives
\[
 \begin{aligned}
 q&=(1,\ldots,1),&
 b&=(0,1,0,\ldots,0),\\
 a&=(2,1,2,\ldots,2),&
 \kappa&=(1,-1,1,\ldots,1),\\
 R&=\Delta,& r_0&=\eta .
 \end{aligned}                                             \tag{10}
\]
The new exponent word is still primitive. Both the least-row width
and the number of nonzero heights stay fixed. Nevertheless \(r_0\)
has denominator exactly \(\Delta>2^{A-1}\).

There is also a quantitative failure if the automatically divisible
normalized numerator is substituted for the original gcd. Suppose
\(u,v\in\mathbb Z\) and
\[
 2^u3^v\equiv\pm1\pmod\Delta,\qquad N=|Av+Ku|>0.
\]
The vectors \((A,-K)\) and \((2u,2v)\) generate a lattice of
index \(2N\) in the exponent plane. Its image in the group generated
by 2 and 3 modulo \(\Delta\) is trivial. The group consequently has
order at most \(2N\). Taking
\(s=\lfloor\sqrt{2N}\rfloor\), the \((s+1)^2\) distinct integers
\(2^i3^j\), \(0\le i,j\le s\), have two congruent values.
Their nonzero difference is less than \(6^s\), whence
\[
 \Delta<6^{\sqrt{2N}}<2^{3\sqrt{2N}}.
\]
Together with \(\Delta>2^{A-1}\), this proves
\[
 N>\frac{(A-1)^2}{18}.                                    \tag{11}
\]
No fixed bound \(N\le CAh\) can therefore hold on this relaxed
normalized class, for which \(h=1\).

The limitation is exact: the original gcd in (8) is 1, not
\(\Delta\), and these words are not integral survivors. They
disprove obtaining a relation from these normalized features
alone while replacing \(g=\gcd(\Delta,\rho)\) by
\(\gcd(\Delta,R)=\Delta\). The bound (11) reaches further than
the family. It uses only \(\Delta>2^{A-1}\), and an integral word
in one of these cells has original gcd \(\Delta\), so (11) applies
to it: modulo the gcd of an integral word there, no relation has
\(0<N\le(A-1)^2/18\). A valid use of original integrality
must retain and exploit condition (6), and its output cannot be
such a relation.

## Consequence and next obligation

The attempted operation normalized all rows to the logarithmically
bounded least-row width, then sought arithmetic descent from its
small quotient and bounded carries. The first failure is sign:
nonnegative carries are not preserved on actual integer paths.
Allowing signs gives the exact object (2)--(5), but neither its
conductor nor its original-denominator recovery condition decreases.
Deleting a repeated quotient loses the original itinerary, and
discarding a small real remainder can lose an exponentially large
denominator. Equations (7)--(11) retain those failure tests.

The complete data still cover every element of the exact complement
\(\Omega\setminus\mathcal E\) in the whole-conductor sketch. They
exclude none. No bound on the original gcd, uniform in height and
run count, is obtained. In particular, this result does not justify
reopening the failed circular-order or cofactor-only inductions.

A relation modulo the **original** \(g>1\) with
\[
 0<|Av+Ku|\le CAh
\]
and effective uniform \(C\) is a sufficient certificate for a single
word. By (1) and the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse/source_comparison|whole-gcd
lattice bound]], it gives \(\log g=O(\sqrt{A\log A})\).
It is not an output on integral cycles. There \(g=\Delta\) and
\(K>A/2\), and by (1) the bound \(CAh\) is \(O(A\log A)\), on
qualified L328. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/relation_margin|relation-margin
page]] proves on the same input that every signed relation modulo
\(\Delta\) with \(0<N\le AK\) has \(N>AK-(22+28\log_2K)K\). So no
integral cycle has such a relation once \(A\) passes a threshold that
depends only on \(C\), and supplying it there is the exclusion itself.
No construction of this relation from the retained remainders is
supplied. Merely declaring \(r_0=0\), or naming a nonlinear invariant
without an operation and estimate, leaves the original gap intact.

The exact rational identities, named examples, bounded family controls,
and mutation tests are checked by the local
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/dyadic_compression/evidence/_index|evidence
entry point]]. The all-\(K\) statements follow from the displayed
algebra, not from finite sampling. No independent verification or
standing promotion is claimed.
