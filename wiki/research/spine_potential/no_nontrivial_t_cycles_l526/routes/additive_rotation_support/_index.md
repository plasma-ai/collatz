---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/additive_rotation_support
title: Subset sums of the actual cycle numerators
desc: |
  Subset-sum spacing bounds the entire original gcd. Cardinality marking
  retains the unit carry and gives an explicit conditional consumer.
  Transporting collisions introduces a full hierarchy of markers;
  full transport rank does not imply the required support growth.
  Rounding the exact dual carries returns whole-conductor multiples.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T10:38:07Z
---

# Subset sums of the actual cycle numerators

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/additive_rotation_support/dual_rounding|dual_rounding]]: The exact denominator is the order of the sum functional on the full
dual carry quotient. A bounded collision has a positive fractional
representative of integer height, but its rounded certificate is
the original conductor times that height. The quotient gives no
quantitative fiber bound or positive-cone extraction.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/additive_rotation_support/evidence/_index|evidence/]]: Reconstructs the retained rational cycles and original gcds, computes
the small marked supports, checks the failed collision transport and
strict mass descent, and certifies the large support capacity and
the explicit conditional-consumer thresholds. Exact dual quotients
and rounded carry controls test the denominator-one extraction.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/additive_rotation_support/joint_binary_fibers/_index|joint_binary_fibers/]]: An exact binary carry transfer recombines all compatible digit profiles
and recovers the original subset-sum distribution. Independent digit
estimates and uniform stepwise contraction fail on explicit controls;
the conditional operator still lacks a quantitative unit-forcing bound.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/additive_rotation_support/marker_transport|marker_transport]]: A weighted cyclic shift transports subset collisions through an
explicit hierarchy of cardinality markers. Its rank is determined
by a polynomial gcd and is full in coprime cells. Exact positive
rational controls have full rank but very small marked support,
refuting the rank-to-growth step without refuting integral cycles.

***

**Target and standing.** Author-recorded work by Plasma AI on the
[[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_sketch|exact
remaining integral domain for L526]]. The spacing and transport identities
below are proved. The proposed passage from transported collisions to
exponential support growth fails under the stated relaxed hypotheses.
No new integral cycle class is excluded, and no uniform inverse theorem
is supplied. The conditional consumer retains the qualified L328 input.

## The object and the direction of the bound

Let \(w=(e_0,\ldots,e_{K-1})\) be a positive exponent word,
\(A=\sum_i e_i\), and \(\Delta=2^A-3^K>0\). Put
\(r_i=\rho(\operatorname{rot}_i w)\), with the numerator convention
of the combined sketch. Then
\[
 2^{e_i}r_{i+1}=3r_i+\Delta,\qquad
 x_i=r_i/\Delta,\qquad
 g=\gcd(\Delta,r_0)=\gcd(r_0,\ldots,r_{K-1}).              \tag{1}
\]
All indices are cyclic. The first gcd divides every rotated numerator:
the rotation equation divides only by a power of 2, and \(g\) is odd.
Conversely, a common divisor of the rotated numerators divides
\(2^{e_i}r_{i+1}-3r_i=\Delta\). This proves the last equality
without a period or integrality assumption. It retains every prime power.

Define
\[
 S(w)=\left\{\sum_i\epsilon_i r_i:\epsilon_i\in\{0,1\}\right\},
 \quad C(w)=|S(w)|,\quad R(w)=\sum_i r_i.
\]
Every sum is a multiple of \(g\) in \([0,R]\). Hence
\[
 g(C-1)\le R,\qquad
 \boxed{\frac g\Delta\le\frac{\sum_i x_i}{C-1}.}          \tag{2}
\]
This is an upper bound on the **original gcd**. A count
\(C>1+\sum_i x_i\) proves \(g<\Delta\). The count is invariant
under common scaling of all numerators, but both \(R\) and \(g\)
scale in (2). No denominator or conductor factor has been deleted.

## Keeping cardinality during branch transport

The polynomial
\[
 P_w(Y,Z)=\prod_{i<K}(1+YZ^{r_i})
\]
records both the subset cardinality and its sum, with multiplicities.
For each occurring exponent \(e\), group the **target** numerators
of its actual incoming edges:
\[
 P_e(Y,Z)=\prod_{i:e_i=e}(1+YZ^{r_{i+1}}).
\]
The complete branch identity is
\[
 \boxed{P_w(YZ^\Delta,Z^3)=\prod_e P_e(Y,Z^{2^e}).}        \tag{3}
\]
A subset of size \(s\) receives the carry \(s\Delta\).
After dividing the numerators by their exact common gcd, set
\(a_i=r_i/g\) and \(q=\Delta/g\). The corresponding identity
has shift \(q\), not an unspecified forcing constant. On the target
\(q=1\). Discarding the first coordinate before pricing the shift
would lose that distinction.

Let \(C_*(w)=|\operatorname{supp}P_w(Y,Z)|\). Projection gives
\[
                   C\le C_*\le(K+1)C.                    \tag{4}
\]
Thus a marked support count cannot be used as an unmarked count
without charging the possible \(K+1\) cardinalities above a sum.
The product has \(K\) factors, but expanding it may require
\(2^K\) subsets. Its notation supplies no uniform finite parser.

## A fully priced conditional consumer

On the qualified
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 width
input]], the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/small_box_phase/_index|positive
orbit height argument]] gives
\[
        0<x_i<B=2^{11}K^{15}(3/2)^K.                      \tag{5}
\]
This also holds on positive rational fixed orbits; the minimum need
not be at least one there. Suppose first that
\(C\ge(8/5)^K\). For \(K\ge2\), (2) and \(C-1\ge C/2\)
give
\[
             \frac g\Delta<2^{12}K^{16}(15/16)^K.         \tag{6}
\]
The right side is less than one for every \(K\ge2048\).
The exact endpoint and decreasing-ratio comparisons are
\[
 2^{12}2048^{16}15^{2048}<16^{2048},\qquad
                  15\,2049^{16}<16\,2048^{16}.
\]
The function \((1+1/K)^{16}\) decreases, so the second inequality
controls every subsequent integer ratio.

If only \(C_*\ge(8/5)^K\) is supplied, (4) instead gives
\[
 \frac g\Delta<2^{13}K^{17}(15/16)^K\qquad(K\ge8).        \tag{7}
\]
Indeed \((8/5)^K\ge2(K+1)\) for \(K\ge8\), by the
endpoint and its successive ratios. Thus
\(C-1\ge(8/5)^K/(2(K+1))\), and \(K+1\le2K\).
The endpoint and ratio for (7) are strictly below one at
\(K=4096\), as the exact evidence checks. Their decreasing-ratio
argument controls the entire tail.

The base \(8/5\) is a sufficient trial threshold, not a proved
growth law. A different explicit base greater than \(3/2\),
with controlled subexponential losses, could use the same height bound.
For an all-cycle consequence, the smaller period range would still
need the separately qualified Hercher all-period floor stated in the
combined sketch, or a replacement finite argument. Neither the
L328/Rhin source qualification nor Hercher's claims-checked standing
is strengthened here.

## The attempted inverse step and its failure

For a fixed ordering of the numerators let \(S_0=\{0\}\) and
\(S_{j+1}=S_j\cup(S_j+r_j)\). Then
\[
 |S_{j+1}|=2|S_j|-|S_j\cap(S_j+r_j)|.                    \tag{8}
\]
The attempted operation was to transport the ternary collision
vectors supplied by these overlaps through the actual branch
equations, retaining cardinality. The hoped-for inverse conclusion
was support growth as in (6)--(7), unless a persistent collision
gave a lower-rank structure treatable by a separate exclusion.

The [complete transport calculation](marker_transport.md) identifies
the missing step. A transported collision acquires new weighted
cardinalities. In a coprime cell their full hierarchy has rank
\(K\), with no nonzero persistent collision. Nevertheless a retained
primitive positive rational word at \((K,A)=(6687,13210)\) has
\[
         C_*\le196828426912128<2^{48}<(8/5)^{6687}.
\]
Its reduced denominator is 373019, not one. Its original gcd is
\(\Delta/373019>2^{A-20}\), and the full-rank lift has
\(2^K\) distinct subset images. At least one fiber of its projection
to the marked support therefore has more than \(2^{K-48}\) subsets.
No passage from full transport rank to large projected support is valid.
The control is above both consumer thresholds; it is not an integral
survivor and does not refute a theorem using exact unit integrality.

Even full dissociation fails on the small positive primitive word
\((1,1,1,3,1,3)\). Its numerators are
\((905,1505,2405,3755,1445,2315)\), and
\[
                  905+1505+3755=2405+1445+2315.
\]
Both sides have three terms. Keeping cardinality does not remove
this collision. The existing
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/large_gcd_families|two-period
family]] also has subexponential support capacity as \(K\) grows.
The full-rank control shows that a common polynomial factor of the
transport is not a necessary explanation of small support.

The held
[[../library/bedert_2023_unique_sums_abelian_groups/_index|additive-dimension
source]] supplies general upper bounds for subset spans and a compression
onto dissociated supports. Those statements do not give the lower bound
needed here or constrain the projection fibers above. They are context,
not premises of (1)--(8); no novelty claim is made.

**Post-mortem and remaining obligation.** The spacing consumer works.
The proposed inverse step fails before it can use that consumer:
independence after adjoining all carry markers does not control the
fibers when the markers are forgotten. Repeating the transport or
counting more independent markers does not repair this step. A retry
needs a quantitative fiber or overlap estimate that uses exact
\(q=1\), or a proved extraction of an already excluded actual-word
structure. Neither is provided. The [dual rounding attempt](dual_rounding.md)
supplies a further exact operation: all coordinate sums in the dual lattice
are integers precisely at denominator one, but rounding a zero collision
produces the conductor times an integer height, never a smaller nonzero
certificate. Its positive-lattice repair has an unresolved existence step
and an insufficient volume bound. There is no proved uniform inverse
supplier here, and the unrestricted link in L526 remains open. The
[evidence description](evidence/_index.md) states the finite checks
and retains the exact controls.
