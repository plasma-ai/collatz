---
name: research/g0_cycles/integer_cycle_divisibility
title: "Integer cycle divisibility and oriented carries"
desc: "An editable whole-cycle sketch: exact denominator recovery, nonzero actual heads, restricted shell exclusions, and the remaining uniform reduction."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T20:24:14Z
---

# Integer cycle divisibility and oriented carries

[[research/g0_cycles/_index|..]]

[[research/g0_cycles/integer_cycle_divisibility/evidence/_index|evidence/]]: Re-executable finite remainders, rational counterexamples, transform identities, and controls for L1090--L1107.

[[research/g0_cycles/integer_cycle_divisibility/limitations|limitations]]: Counterexamples to projected suppliers, their surviving repairs, the role of integer closure, and the exact limits of residual elimination.

[[research/g0_cycles/integer_cycle_divisibility/near_far_reduction|near_far_reduction]]: The sign dichotomy, parent-factor arithmetic, exact return-window failure, and the source-closure obstruction.

[[research/g0_cycles/integer_cycle_divisibility/norm_presentations|norm_presentations]]: Exact rational-word formula, coprime selected-conductor quotient, rotations, norm bounds, and a multiscale construction with its remaining nonvanishing gap.

[[research/g0_cycles/integer_cycle_divisibility/residual_reduction|residual_reduction]]: Exact block stripping, a restricted three-block exclusion, and failures of fixed-conductor paired and adaptive residual descents.

[[research/g0_cycles/integer_cycle_divisibility/spacing_limits|spacing_limits]]: Canonical near/far cells, exact rational counterexamples to spacing-only exclusion, and the precise scope of Fourier magnitude obstructions.

***

## Target and standing

The target is [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526:
every positive integer periodic point of the shortcut map is 1 or 2]], where
`T(x)=x/2` for even x and `T(x)=(3x+1)/2` for odd x. The argument below
is incomplete. All results filed here have author standing, tier 0; no
independent verification, Lean warrant, or proof of L526 is asserted.

The intended mechanism retains the divisibility of one actual parity-word
numerator by its full conductor, and uses ordered binary and ternary
divisibilities before forgetting that word. The calculations distinguish
integer closure from rational periodicity. They do not assume a finite-state
coalescence or a global basin identity.

The quantitative results L1092--L1095 and L1099 use
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's published
all-height lower bound]]. Its recorded source status is **claims checked;
proof not verified**. The source proof and computation are not reverified
here. This qualification applies to every conclusion that uses it.

## Notation and the different complexity counts

An anchored cyclic word has A shortcut steps, K odd positions
`0=q_0<...<q_(K-1)<A`, and `q_K=A`. Put

    Delta=2^A-3^K,
    rho=sum_(i=0)^(K-1) 3^(K-1-i)2^q_i,
    C_i=floor(Ai/K),       r_i=Ai mod K,
    d_i=q_i-C_i,           g=gcd(A,K).

The unique rational periodic point is `n=rho/Delta`. Its word is actual;
integer closure is exactly `Delta|rho`. For a nontrivial positive integer
cycle, `K<A<2K` and Delta>1. The product identity gives the range, and
Delta=1 is impossible for A>=3 by reduction modulo eight. The exceptional
positive cell A=2,K=1 is the orbit 1,2. Full derivations and the norm
presentations are in [[research/g0_cycles/integer_cycle_divisibility/norm_presentations|the arithmetic construction]].

The counts used in the sketch are different:

| Quantity | Meaning |
| --- | --- |
| K | Number of odd steps, counted with the displayed word's repetitions |
| m | Number of cyclic alternating nonempty odd/even runs in the literal parity word |
| Arc count | Components of a specified binary set in cyclic level order r, only when gcd(A,K)=1 |
| Defect count | Number of positions where a chosen deviation from the baseline is nonzero |
| J_h | Number of changes `d_i!=d_(i-h mod K)` for the specified permutation |
| Constant-valuation block count | Number of maximal cyclic runs of equal odd-to-odd valuation letters |
| Height span | `max d_i-min d_i`, allowing more than two levels |

Two level arcs are not m=2. Word-order intervals and level-order intervals
also differ. [[research/g0_cycles/integer_cycle_divisibility/limitations|The
failure analysis]] gives an exact example and the retained controls.

## End-to-end sketch

1. **Held: exact word and positive integer range.** A hypothetical
   nontrivial cycle supplies an actual finite word and a positive integer
   `rho/Delta`. Rational words alone do not give `A<2K`.
2. **Held: preserve the full denominator.** The coprime field presentation
   retains individual odd entries. Grouping those entries in the same field
   can lose integrality when g>1, as
   [[theory/g0_cycles/L1097_noncoprime_grouped_coordinate_loss/_index|L1097
   demonstrates]]. The all-cell word-coordinate transform avoids grouping.
   [[theory/g0_cycles/L1091_adjacent_transform_denominators/_index|L1091
   recovers the original reduced denominator from two adjacent transforms]],
   including the noncoprime case. This is an exact representation, not a
   finiteness argument.
3. **Held base calibration: m<=2.**
   [[theory/g0_cycles/L1095_one_two_block_calibration/_index|L1095]] combines
   positive block-height growth with exact block divisibility, the stated
   logarithmic input, and a complete finite remainder. Only the trivial
   orbit and its double remain. This reconstruction is not a new small-m
   literature result and gives no uniform bound on m.
4. **Held restricted exclusion: one and two level arcs.**
   [[theory/g0_cycles/L1093_one_arc_coprime_shell/_index|L1093 excludes an
   admissible two-level one-arc word at every coprime cell in its stated
   range, for either conductor sign]].
   [[theory/g0_cycles/L1094_two_arc_coprime_shell/_index|L1094 excludes one
   or two nonempty proper cyclic level arcs for positive conductor]]. The
   proofs retain the cyclic seam and the exact finite exceptions. They do
   not assert that every cycle belongs to these shells.
5. **Held arbitrary-height identity and necessary bound.**
   [[theory/g0_cycles/L1090_full_tail_head_nonvanishing/_index|L1090 proves
   that every head formed from the actual full-tail quotient is nonzero]],
   for arbitrary heights and all cells. Under positive integer closure,
   [[theory/g0_cycles/L1092_cycle_jump_complexity_bound/_index|L1092 turns
   this into a quantitative bound]] involving g and J_h. For fixed g,J_h
   the possible K are effectively finite. No exclusion of all those finite
   remainders or bound on g,J_h is supplied.
6. **Held sign dichotomy.** [[theory/g0_cycles/L1098_near_far_cycle_dichotomy/_index|L1098 separates near and far Bezout choices]].
   In a near cell 3^h>2^u, the actual transformed coordinates are positive.
   In a far cell, y_min<Kh/(3g ln 2); a stronger necessary source bound
   uses no logarithmic-forms input. Neither conclusion uses positivity
   as a substitute for denominator one.
   [[theory/g0_cycles/L1104_near_cell_upper_approximation/_index|L1104 makes the least-choice partition canonical]]:
   a reduced cell is near exactly when it is a best upper approximation
   in the stated one-sided denominator sense. Other choices can have a
   different sign in a noncoprime cell.
7. **Held restricted residual exclusion.** [[theory/g0_cycles/L1099_three_valuation_block_exclusion/_index|L1099 excludes 3^p 1^q 2^r]]
   by a complete finite remainder after integer growth and Rhin. This is
   a base family and supplies no bound on arbitrary-word complexity.
8. **[GAP R: near-cell arithmetic closure].** Construct a new positive
   integer word or a closed integer residual class with a proved terminating
   order. [[theory/g0_cycles/L1103_farey_complement_two_branch_return/_index|The complementary-window return has three types]]
   and preserves the original monodromy. The parent conductor is coprime
   to the original conductor when g=1, so it cannot simply be cancelled.
   The [[research/g0_cycles/integer_cycle_divisibility/near_far_reduction|source-closure analysis]]
   retains the extra hypotheses missing from broad signed-source controls.
9. **[GAP F: far-cell uniform exclusion].** Exclude an integer cycle with
   y_min<Kh/(3g ln 2). The necessary head bound still permits unbounded
   gcd and jump count; a minimum described by O(log K) bits does not bound
   its return time. No uniform finite remainder follows.
   [[theory/g0_cycles/L1105_far_cycle_spacing_counterexample/_index|A far rational cycle passes all two-sided unit-spacing bounds]],
   so replacing integrality by those real bounds does not supply F.
10. **Conditional conclusion.** Steps 8 and 9 together would exclude all
    nontrivial positive cycles. Their conjunction carries the whole remaining
    target; neither gap is certified strictly weaker. L526 remains open.

## The residual repair and its exact failure point

[[theory/g0_cycles/L1100_fixed_conductor_residual_transport/_index|The block residual identities give a first smaller nonzero integer]]
under original integer closure. The next different block has an inhomogeneous
correction. Retaining its target preserves the original gcd obstruction;
pivots 4 and 8 are congruentially dependent. [[theory/g0_cycles/L1101_paired_target_strict_descent/_index|The paired normalized-state controls]]
and [[theory/g0_cycles/L1102_adaptive_dyadic_residual_ceiling/_index|the all-dyadic valuation ceiling]]
locate the failures of exact, canonical, and adaptive normalization.

The [[research/g0_cycles/integer_cycle_divisibility/residual_reduction|residual post-mortem]]
does not offer another fixed-block census as a uniform reduction. A change
of word or conductor must transport source one and positive integrality,
as well as decrease a proved order. Modular inversion supplies a smaller
integer but not that transport; affine branch conjugacy cannot restore it.
No concrete replacement supplier is constructed. This is an arithmetic
gap, not an assumed global basin or finite-state identity.

## Spacing and counting do not supply the missing closure

[[research/g0_cycles/integer_cycle_divisibility/spacing_limits|The spacing analysis]]
retains the canonical cell classification, rational counterexamples, and
the exact scope of the remaining arithmetic requirements. The near transform
has a varying source; its integer coordinates are not a new unit-offset
orbit. [[theory/g0_cycles/L1106_near_joint_spacing_counterexample/_index|Original
and transformed spacing can both pass at one near anchor]].
[[theory/g0_cycles/L1109_all_anchor_near_spacing_counterexample/_index|An exact
(27,17) word]] passes every anchor, and
[[theory/g0_cycles/L1110_finite_power_near_spacing_counterexample/_index|a
(65,41) word]] also passes every anchor for powers 1 through K-1.
The [[research/g0_cycles/all_anchor_near_spacing/_index|all-anchor supplier
and its finite power strengthening are therefore false]]. No statement
about all positive powers is established. These bounds do not construct a
smaller admissible integer word or close the near integer-cycle branch.

[[theory/g0_cycles/L1107_rotation_magnitude_certificate/_index|Rotation multiplicity limits the proposed Fourier obstruction]]:
a magnitude certificate can exclude a word family by falling below its
least possible nonzero count. No uniform estimate independent of the
original nonintegrality is available here. Neither this correction nor
the spacing conditions supplies the missing residual continuation or
unit-offset transport.

## Literature and relation to other routes

[[../library/lagarias_1990_rational_cycles/theorem_2_1|Lagarias's periodic-word
formula]] and [[../library/halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds/equation_2|Halbeisen--Hungerbuehler's
cycle numerator]] identify the rational point being tested. Their role here
is contextual as well as a check on the independently derived composition.
[[../library/simons_2005_no_two_cycles/_index|Simons's no-two-cycles theorem]]
is the published calibration target, not an exclusion premise in L1095.
[[../library/hercher_2023_no_mcycles_91/_index|Hercher's small-m results and
corrigendum]] provide the stronger literature context at that card's stated
qualifications; none of their computational exclusions is needed here.

[[theory/g0_cycles/L974_binary_unit_ternary_kernel/_index|L974 transfers an
exact kernel]] without giving finiteness, while
[[theory/g0_cycles/L975_periodic_basin_restriction_rigidity/_index|L975 uses
an ultimate-periodicity/state-equality input]]. Neither supplies gaps R and F.
The present identities do not build or assume that missing basin input.

All finite claims can be re-executed through the
[[research/g0_cycles/integer_cycle_divisibility/evidence/_index|exact evidence
entry point]]. The proof pages state which deductions are unbounded and
which remainders the programs exhaust.
