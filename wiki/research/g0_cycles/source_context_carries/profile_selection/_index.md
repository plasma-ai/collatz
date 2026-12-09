---
name: research/g0_cycles/source_context_carries/profile_selection
desc: "Complete normalized profile search and native repeated returns leave the ordinary full-determinant supplier open."
tags: []
sources: []
created: 2026-10-30T12:02:00Z
updated: 2026-12-09T06:46:49Z
---

# research/g0_cycles/source_context_carries/profile_selection

[[research/g0_cycles/source_context_carries/_index|..]]

[[research/g0_cycles/source_context_carries/profile_selection/coupled_tables/_index|coupled_tables/]]: Coupled signed tables, variable-clock normalization and exact native seed tests.

[[research/g0_cycles/source_context_carries/profile_selection/evidence/_index|evidence/]]: Portable replay of complete triple spans, full-modulus selection, native minima, padding and repeated returns.

[[research/g0_cycles/source_context_carries/profile_selection/integer_closure|integer_closure]]: Least integer closure is complete for lower obstacles; legalization and residue orbits block the tested selectors.

[[research/g0_cycles/source_context_carries/profile_selection/nonlinear_spans|nonlinear_spans]]: All-shift tests of ordered triples and two hinges reject both constructors on the large native guards.

[[research/g0_cycles/source_context_carries/profile_selection/normalized_heights|normalized_heights]]: Complete bounded-height optimization removes a peak restriction and identifies native same-count minima.

[[research/g0_cycles/source_context_carries/profile_selection/padding_obstruction|padding_obstruction]]: All-two padding of two native sources fails at every position and proposed length.

[[research/g0_cycles/source_context_carries/profile_selection/repeated_returns|repeated_returns]]: Thirty-nine native returns escape a one-lap minimum; ordinary selection still owes the new plus modulus.

[[research/g0_cycles/source_context_carries/profile_selection/residue_selection|residue_selection]]: Full-modulus binary coefficients and affine corridors construct native witnesses but not an ordinary supplier.

***

The target is [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]],
exclusion of nontrivial positive ordinary cycles. The
[[research/g0_cycles/source_context_carries/carry_firing/_index|partial-firing
consumer]] executes an admitted useful target. Here the missing selection
is attacked by nonlinear source profiles, integer closure, modular
selection, and repeated source words. All new results are author tier 0.
No independent examination, weaker keystone, or proof of L526 is claimed.

## Whole-target sketch

Assume a nontrivial ordinary cycle exists and choose one with globally
least positive odd minimum $m=x_0$. Let $e_i\ge1$, $K=|e|$,
$A=\sum e_i$, and $D=2^A-3^K$. Its positive odd states satisfy
$2^{e_i}x_{i+1}=3x_i+1$. Every state exceeds one, so the product
identity gives $K<A<2K$ and $D>0$. At the minimum $e_0=1$.

For any number $n\ge1$ of source repetitions, write $x,e$ also for
the repeated vectors, and define
$$
(Mv)_i=2^{e_i}v_{i+1}-3v_i,\qquad C_i=2^{H_i}-1.
$$
The cyclic inverse is positive:
$$
(M^{-1}C)_i=
\frac{\sum_{j=0}^{nK-1}3^{nK-1-j}
  2^{e_i+\cdots+e_{i+j-1}}C_{i+j}}{2^{nA}-3^{nK}}.
$$
If nonnegative integer heights $H$ satisfy
$$
u=M^{-1}C\in\mathbb Z^{nK},\qquad
f_i=e_i+H_{i+1}-H_i\ge1,\qquad
u_0<(2^{H_0}-1)m,                                      \tag{1}
$$
then $y_i=(x_i+u_i)/2^{H_i}$ is a smaller positive ordinary cycle.
Substitution gives $2^{f_i}y_{i+1}=3y_i+1$. A negative two-adic
valuation would strictly decrease on every subsequent row,
contradicting closure. Thus each dyadic $y_i$ is integral, and the
rows force oddness. The counts are $(nK,nA)$, so $A<2K$ excludes
the base cycle even after removal of repetition. This contradicts
the chosen least minimum.

**[GAP24-R]** Supply $n,H$ satisfying (1) on that ordinary source.
This supplier is equivalent to L526: the consumer proves L526,
and L526 empties the source class. There is no independently confirmed
strict-strength comparison and no K claim. The acting tools are
complete normalized min-plus transfer and the two-lap sum/difference
congruences in [repeated returns](repeated_returns.md). Their
availability does not prove that an accepted profile exists.
The binary one-lap supplier GAP19-D and useful partial-checkpoint
supplier GAP23-C remain alternatives.

## Results and exact limits

- [[theory/g0_cycles/L13140_complete_triple_profile_tests/_index|L13140]]
  covers every relative dyadic shift and real coefficient in two
  specified three-profile constructors on seven exact sources.
  Neither constructor lowers the seventeen- or forty-letter guards.
- [[theory/g0_cycles/L13141_normalized_profile_minimum/_index|L13141]]
  gives a complete finite test for smaller integer targets at
  specified counts, without a peak restriction on heights.
- [[theory/g0_cycles/L13142_native_height_repairs/_index|L13142]]
  gives an eighteen-letter binary obstruction and height-two repair,
  and a nonpeaked repair on a source where every peak fails.
- [[theory/g0_cycles/L13143_native_two_padding_obstruction/_index|L13143]]
  excludes exponent-two insertions at arbitrary positions and proposed
  lengths on two specified native sources.
- [[theory/g0_cycles/L13144_native_repeated_minima/_index|L13144]]
  gives two exact native minima at counts $(17,27)$ and thirty-nine
  smaller returns at two, three, or four repetitions of one of them,
  with the larger determinants paid in full.

The [integer-closure analysis](integer_closure.md) identifies the
legalization failure of the half-source bound and the residue orbit
preserved by common-height reduction. The
[residue-selection analysis](residue_selection.md) reconstructs the
forty-letter binary witnesses from source words, but local averaging
fails even on an ordinary row. None proves the ordinary supplier.

## Integrality and controls

For a native source of $gx+c$, let $D=2^A-g^K>0$,
$G=\gcd(D,\rho)$, $c=D/G$, and $X_i=\rho_i/G$. Then
$M_gX=c$, and profile admission is
$$
G\mid\sum_i g^{K-1-i}2^{e_0+\cdots+e_{i-1}}(2^{H_i}-1).
$$
Ordinary sources have $g=3,c=1,G=D$. Native examples retain their
actual forcing; rescaling a rational cycle does not make it ordinary.
Full admission, positive inversion, integral carry, odd literal
target and strict minimum are separate obligations.

The evidence checks the $3x-1$ odd cycles $(5,7)$ and
$(17,25,37,55,41,61,91)$, and the $5x+1$ cycles $(13,33,83)$ and
$(17,43,27)$, with their literal words. Positive forcing is essential
to the comparison arguments, so they do not exclude signed cycles.
The multiplier-five minimum blocks a generic dyadic-fold inference.
The ordinary proof must use one closed integer source, not a density,
a family of rational words, or a two-adic point.

## Continuation

The native first tests support a joint sum/difference selector on
repeated sources with heights above the stable range. It must
simultaneously pay the new plus modulus and force a strict minimum.
Full residue saturation, irreversible greedy promotion, and period
amplification of stable carries each fail at their stated scope.
The ordinary existence implication in (1) remains unproved.
