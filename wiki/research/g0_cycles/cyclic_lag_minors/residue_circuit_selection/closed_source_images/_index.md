---
name: research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images
desc: "Paid affine-image decisions and complementary closed block constructions; uniform positive-source selection remains open."
tags: []
sources: []
created: 2026-10-29T04:23:05Z
updated: 2026-10-29T07:15:31Z
---

# research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images

[[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/_index|..]]

[[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/block_palettes|block_palettes]]: Arbitrary mechanical block mixtures, exact native controls and the gap-free partition obstruction.

[[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/closing_splices|closing_splices]]: An explicit rational obstruction to the geometric core cover and its charged closing-splice repair.

[[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/core_covers|core_covers]]: Minimum-rooted core witnesses and the gap between conditional height classes and uniform coverage.

[[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/evidence/_index|evidence/]]: Reproducible exact witnesses, complete fixed-input decisions and native controls for the closed-source image constructions.

[[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/fixed_odd_images|fixed_odd_images]]: Complete fixed-odd-part decisions, clearing corrections and the precise local rank obstruction.

[[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/prime_sum_tests|prime_sum_tests]]: Exact prime-power and signed-distribution first tests with their remaining ordered noncancellation gap.

[[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/shifted_images|shifted_images]]: Five charged homogeneous certificates, failed smaller repairs and the coefficient-dependent index guard.

***

The target is L526: every positive ordinary shortcut-Collatz periodic
point is 1 or 2. The target remains open. The current construction uses the
full affine image of paid cyclic contexts, with two strict independent forms
as the source exclusion. Its relation in difficulty to the target is unknown;
no strictly weaker keystone is asserted.

For one primitive ordinary source, use the ordered shortcut rows
2x_(i+1)=(1+2b_i)x_i+b_i and both cyclic seams. Every root class, phase,
coefficient, source height and divisor must come from that source. The complete
class for a window is retained, not just the graph's displayed precision.

## Current end-to-end sketch

1. Encode the full ordered source, closure Dm=S, the actual phases and their
   ordinary root class C. Held at its explicit source hypotheses.
2. Build an integer circuit form and its affine endpoint image. The prescribed
   two-odd-edge family uses [[theory/g0_cycles/L2991_primitive_shifted_circuit_nonvanishing/_index|L2991 for joint nonvanishing]],
   but its shifted divisor is paid separately.
3. Decide the actual image with all native fixed divisors.
   [[theory/g0_cycles/L2993_fixed_odd_divisor_geometry/_index|L2993 gives finite fixed-odd-part divisor bounds and exact feasibility]].
   [[theory/g0_cycles/L2992_native_saturation_affine_selector/_index|L2992 gives a complete homogeneous native-saturation repair]],
   retaining every nonnative index and lifting to actual integer coefficients.
4. [[theory/g0_cycles/L2997_minimum_seam_affine_basis/_index|L2997 supplies an index-one basis at the actual minimum seam]] in the
   full phase-difference span. [GAP 1] Supply a complete source window whose
   ordinary class misses its independently paid minimum interval, or exclude
   the possible common zeros using additional source structure. The basis
   theorem does not supply the located endpoint geometry. Its broader image
   does not assert membership in a prescribed fixed graph.
5. A second route uses [[theory/g0_cycles/L2995_paid_prefix_core_cover/_index|L2995's conditional paid core covers]],
   [[theory/g0_cycles/L2996_closed_splice_determinant/_index|L2996's closing-splice determinant]], or
   [[theory/g0_cycles/L2994_closed_block_palette_spacing/_index|L2994's palette/context spacing]]. [GAP 2] No uniform
   ordinary-source disjunction among these exclusion classes is proved.
6. [GAP 3] A transformation preserving unit forcing, positivity, ordinary
   integrality, nontriviality and both seams while strictly decreasing a
   well-founded rank has not been constructed outside the restricted
   exponent-coboundary class discussed by L2990.
7. Either supplier in step 4 or 5, or the valid descent in step 6, would finish
   the target after its required whole-statement examination. None is held.

## What the exact tests decide

The [[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/fixed_odd_images|fixed-odd-part calculations]] decide the
modified 306-state graph negatively for every integer even-flow adjustment,
and retain a positive 12066-bit coefficient witness on the long first source.
They correct the stronger class-emptiness inference: primitivity can exclude
an isolated local common zero even when the paid class interval is inhabited.

The [[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/shifted_images|homogeneous repair]] succeeds on nine actual
shifts of each of the five retained broader circuits. Its nonnative indices
are 19,1,1,1,1. Two independent strict forms supply nonvanishing on those
inputs. Every large coefficient, lift, degree-one clearing and window is paid.
This advances the finite selection link without treating finite coverage as
uniform selection.

The [[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/core_covers|minimum-rooted cover certificates]],
[[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/closing_splices|rational cover obstruction and splice repair]], and
[[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/block_palettes|arbitrary-mixture palette repair]] are complementary
source-conditioned constructions. The exact
[[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/prime_sum_tests|prime-power and signed-sum tests]] preserve their
ordered-word noncancellation gaps.

## Failure log and next construction

| Link | Missing input and standing | What would reopen it |
| --- | --- | --- |
| Local strictness implies class emptiness | False: the (1,2,2,2,2,2) seam pair has common local zero 1 | Keep source-primitivity or full-closure exclusion of common zeros |
| Complete class scales to qC under clearing | False: clearing gives qr+QZ | Recompute the forcing, class and full divisor |
| Affine rank guarantees fixed-odd-part native strictness | False in the retained local full-rank model | Full coefficient-dependent divisors and source information |
| A bounded nearest-plane radius decides a thin box | False, with the explicit corner witness | Exact rational line intervals after Gauss reduction |
| First independent shift or all F_shift+kF suffice | False on the declared finite families | Full homogeneous span; first tests succeed on all five inputs |
| Primitive cyclic filter gives bounded nonnative index without coefficient cost | False, even at fixed period five | Select a better filter and bound its charged index |
| Geometric core data force the paid cover | False for explicit primitive rational families | Ordinary arithmetic; the splice and palette repairs cover these families |
| Every source partitions into several contractions | False under the gap-free totals of all five stress sources | Mixed contexts with independently justified real heights |
| Uniform closed-source image/context supplier | Unknown | Derive a quantitative selection law from ordered rows, minimum and closure |

The [[research/g0_cycles/cyclic_lag_minors/closing_norms/_index|minimum-seam and closing-norm construction]] supplies the controlled
full-image basis and pursues the remaining endpoint and common-prime
estimates. Its norm pencils and native jets retain exact integrality and
all coefficient costs. The new open link is a source-conditioned quantitative
estimate; neither index one nor the successful finite paired norms supplies
it. No larger coefficient census is needed to decide a fixed selected span.

## Integrality, controls and evidence

Ordinary integrality forces the strict integer-valued forms to vanish, while
their independence or source primitivity forbids their joint zero. This is the
only exclusion; rational sources can meet the real and local congruence tests.
All 31 native/cleared controls, including 18 interleavings and offset 5077565,
keep their actual multiplier and forcing. The multiplier-five selector uses
primes two and five. Literal degree-d clearing scales raw forms by q^d and
changes forcing; it does not supply extra free class divisibility.

[[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/evidence/_index|The executable evidence]] preserves required raw
witnesses and recomputes the declared decisions. All results here are
author-recorded; no target standing or independent tier changes.
