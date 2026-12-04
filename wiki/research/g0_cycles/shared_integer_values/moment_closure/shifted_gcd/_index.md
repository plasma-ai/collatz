---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd
title: "Global shifted gcd and cyclic closure"
desc: "An open global gcd bound, exact cell and pair reductions, a four-block exclusion, failed window bounds and the uniform block-count gap."
tags: []
sources: []
created: 2026-10-27T10:24:13Z
updated: 2026-12-04T02:00:45Z
---

# Global shifted gcd and cyclic closure

[[research/g0_cycles/shared_integer_values/moment_closure/_index|..]]

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/adaptive_residue_closure|adaptive_residue_closure]]: The low-phase bound is complete; fixed floors and minimum-only adaptive selection fail, while arbitrary-word phase or commutator selection remains open.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/block_merging_and_shadow_returns|block_merging_and_shadow_returns]]: A fixed-denominator merger identity, its primitive counterexample, and an exact paired-return construction with a missing small-cell shadow.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/certificate_tests|certificate_tests]]: Closed counterexamples to the raw, normalized and union certificates, with exact limited repairs and zero-sum controls.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closing_depth/_index|closing_depth/]]: The exact limit of fixed-depth residue floors, a weighted two-sided length bound, and the unclosed consumer excursions.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closure_route|closure_route]]: Exact crossing transport, complete partial return exclusions, failed local repairs, and the remaining uniform crossing and height obligations.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/complete_return_components|complete_return_components]]: Exact finite component exclusion, failed global state-bound templates and the full-domain continuation.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/context_closure/_index|context_closure/]]: Exact limits of spacing, period bounds, rational controls and zero-offset tails.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/cyclic_sum_factors|cyclic_sum_factors]]: Exact compressed cyclic sums, a primitive obstruction to uniform power saving, and the remaining full-divisor and switching gaps.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|evidence/]]: Exact closed counterexamples, complete residue-cover certificates, digit-potential duals, control cycles and the qualified class checks.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/graph_tests|graph_tests]]: Finite first-descent tests, fixed-period core bounds, and exact failures of local ranks and core propagation.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/guarded_returns|guarded_returns]]: A low-level cross-section, local finite exponent lists, exact failures of three-class closure, and the open rank on whole ordinary returns.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/mixed_closing_repairs|mixed_closing_repairs]]: Two-run, interval and cyclic-lattice exclusions, with exact coverage failures and the remaining unrestricted closing equation.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/mixed_returns|mixed_returns]]: An unbounded family of expanding and contracting returns, its valuation repair, exact rational cycles and an open mixed closing denominator.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/_index|same_radius_switching/]]: An open ordinary-cycle exclusion with complete neighboring sources, primitive-ray reconstruction and exact reference-cost controls.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/schedule_repairs/_index|schedule_repairs/]]: Exact denominator bounds from defects, lattices and boundary valuations, with explicit failed coverage suppliers.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/shadow_boundary_rank|shadow_boundary_rank]]: Exact shadow horizons, nonzero rational returns, two sibling absorptions and complete exclusions of three residual cylinders.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/window_obstructions|window_obstructions]]: Exact whole-window divisibility, refuted size repairs, a surviving gcd identity and the open ordinary lattice bound.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/zero_exit_returns|zero_exit_returns]]: Exact closing arithmetic excludes two binary word classes; whole-word norms and finite-prime controls isolate the remaining divisor gap.

***

The target is [[theory/g0_cycles/shifted_gcd/L2730_global_bound/_index|L2730]]: a primitive positive rational literal-unit cycle
of minimum greater than one, in common reduced odd form n_i/q, should have
G=gcd_i(n_i+q)<=2q. The target is open. No cycle refuting it is supplied.
The arithmetic uses one exact ordinary numerator sequence and every closing row.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/mixed_closing_repairs|The closing-repair sketch]] retains the
qualified two-run theorem, elementary paired-block theorem and exact
supplier refutations. It also gives the sharp cyclic lattice criterion
and its arbitrary adjacent-swapped block grammar.
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closing_depth/_index|The closing-depth argument]]
separates the infinite fixed-depth obstruction from these successful
whole-cycle arithmetic methods and retains the two-sided length bound.
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/complete_return_components|The complete
component argument]] excludes finite internal itineraries, with external
excursions and global coverage explicitly open.

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/cyclic_sum_factors|compressed cyclic-sum argument]]
retains the exact gcd threshold, a primitive counterfamily to every
uniform power saving, single-defect factor removal, and the full-radius
periodic restriction. Its exceptional-family and arbitrary-switching
obligations remain open.

## Current argument

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/adaptive_residue_closure|phase-floor and adaptive-residue sketch]]
restricts any failure to high words. It proves all-phase reconstruction,
refutes minimum-only selection with a complete high rational control,
and retains an exact full-block commutator. Its unbounded selection
problem remains the full closing-divisor gap.

1. [[theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator/_index|The exact cyclic normalization]] gives rho=G/(2q)=M/d,
   with M=2^H-1, H=gcd(e_i-1), d=D/gcd(D,T_0), and
   2^e_i U_(i+1)=3U_i+d t_i for positive ordinary integers of common gcd one.
   Failure is equivalent to d<M and automatically has minimum greater than one.
   [[theory/g0_cycles/shifted_gcd/L2753_integer_cell_decomposition/_index|The rational-content decomposition]] identifies failure with a positive ordinary cycle in some delta>=2, odd 0<d<2^delta-1 cell. It includes the open integer cell (2,1); the consumer alone does not.
   [[theory/g0_cycles/shifted_gcd/L2763_integer_cell_residue_classes/_index|The integer case is a family of special cases of the cycle conjecture]]:
   for q=1 the bound says that no nontrivial positive integer cycle has every odd
   element congruent to -1 modulo an odd prime p. For p=3 this means every exponent is odd.
2. A failure must have H>=2 and log_2(3)<E/K<2. The
   [[theory/g0_cycles/shifted_gcd/L2732_cyclic_block_bound/_index|cyclic run and block bounds]] retain closure and bound rho,
   but their constants deteriorate exponentially with the block count.
3. [[theory/g0_cycles/shifted_gcd/L2733_one_two_block_exclusion/_index|The one- and two-block exclusions]] close those complete
   classes, retaining the published-source qualification on L328's logarithm tail.
   They do not replace the arbitrary-block obligation.
   [[theory/g0_cycles/shifted_gcd/L2762_four_block_exclusion/_index|The bound holds for every word with at most four blocks]],
   by enumerating the 95 cases the block bound leaves open. For each fixed block
   count the obligation is a finite decision, but its list grows quickly: five
   blocks leave 268 pairs with K<=94, and eight leave 8309 with K<=612.
4. [[theory/g0_cycles/shifted_gcd/L2734_rotation_defects/_index|Full-rotation defects]] give tau=1 whenever two full rotations
   differ by one adjacent unit swap. Coprime floor-coded words provide such a
   family at arbitrarily large block counts. Other words are not asserted to
   lie in it. Divisibility cannot be split over arbitrary intermediate swaps.
5. [GAP 1] Prove D/gcd(D,T_0)>=M for residual primitive words, or construct a
   word violating it. [[theory/g0_cycles/shifted_gcd/L2739_union_certificate/_index|The union of the raw and normalized size recipes is false]]:
   one primitive 15601-letter closed rational word defeats every candidate.
   It has tau=1 and does not refute the global bound. Complete four-core tests
   among its least 160 distinct cores fail too; no all-arity obstruction is claimed.
6. A separate sufficient route is [[theory/g0_cycles/shifted_gcd/L2737_strict_rounding_embedding/_index|the strict rounding graph]].
   [GAP 2] Prove global acyclicity, or find a closed graph path and then test
   whether its forcing ratios can be equal. The graph has forgotten that
   constraint, so a graph cycle alone is not a target counterexample.
   [[theory/g0_cycles/shifted_gcd/L2738_bounded_height_rank/_index|A bounded correction to logarithmic height is impossible]];
   an unbounded arithmetic or cycle-only certificate remains possible.
   [[theory/g0_cycles/shifted_gcd/L2741_fixed_period_graph_exclusion/_index|Four fixed periods have exact arbitrary-height exclusions]].
7. [[theory/g0_cycles/shifted_gcd/L2745_restricted_digit_potential/_index|Fixed additive digit potentials fail even on the exact common-q domain]].
   This leaves cycle-dependent or nonadditive arguments available. The
   [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closure_route|two-centering route]] retains the common forcing and both continuing paths.
8. [[theory/g0_cycles/shifted_gcd/L2757_higher_pair_exclusion/_index|Complete residue covers exclude every crossing level through four at delta=3,d=5]], together with L2748, and 32 of the 51 fifth-level shadow survivors as cycle pairs. The general sibling and terminal rules provide unbounded families. [GAP 3] Exclude or classify all remaining levels and cells. [[theory/g0_cycles/shifted_gcd/L2759_unbounded_same_state_returns/_index|Same-state expanding first returns]] refute uniform size descent. Their shifted valuation excludes repetition of one map but leaves [[theory/g0_cycles/shifted_gcd/L2761_mixed_return_nondivisibility/_index|mixed-return ordinary divisibility]] open.
9. [[theory/g0_cycles/shifted_gcd/L2750_crossing_free_rotation/_index|Absence of all crossings forces a coprime rotation count]]
   and a balanced word after changing integer heights. Its forcing becomes
   r/(4 B^h_i). [GAP 4] Control these heights with the ordinary closing rows;
   dropping the height factors does not give the unit-cancellation lemma.
   [[theory/g0_cycles/shifted_gcd/L2751_crossing_free_cancellation/_index|The unrestricted no-crossing-to-tau-one implication is false]]. [[theory/g0_cycles/shifted_gcd/L2756_aligned_window_supplier/_index|Aligned single- and double-defect size suppliers also fail]]. Their r>1 controls do not refute a bound that uses the ordinary lattice at r<1. GAP 3 and GAP 4 together would prove the global bound; neither alone has a confirmed strict-weaker status.

## Hardest gap

[GAP U] Exclude failures with every block count m>=5. Together with L2762,
this is equivalent to the target. GAP 1 to GAP 4 are its decompositions.
The block-size estimates L2732 and L2733 compare a block-dependent bound
with a linear-form lower bound. That gives a finite decision for each block
count and no uniform exclusion. It is a limitation of these estimates, not
a barrier theorem against other mechanisms. In the
integer cell the gap contains the open case of cycles with every exponent odd.
By L2763 every ordinary solution of the mixed-return problem is such a cycle,
so that family lies outside the consumer's cells. The census-supported
[[theory/g0_cycles/shifted_gcd/L2764_sharp_shifted_denominator/_index|sharp form d>=2^(H+1)-3]] records the extremal words (H+1),
(1,1,3) and (1,1,1,1,4). The consumer's least cell delta=3,q=5 remains a
useful place to test a mechanism uniform in the block count; the integer
cells remain part of the global bound.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/block_merging_and_shadow_returns|Fixed-total merging and zero-shadow returns]] test two such mechanisms. A merger keeps D unchanged but can destroy the common divisor at every adjacent pair of a primitive cycle. A zero-shadow construction recovers the expanding integer-cell return; moving it to the least consumer cell leaves a precise negative-orbit and tail compatibility problem. Neither construction supplies the missing uniform bound.

[[theory/g0_cycles/shifted_gcd/L10112_residual_coalescence/_index|Complete residual covers close the six-cylinder branch at S(6,66280)]]
and every sibling lift. Other roots and the general zero-offset family
still require complete ordinary closing arguments.

[[theory/g0_cycles/shifted_gcd/L10115_zero_exit_return_reduction/_index|Complete zero-exit covers reduce a twelve-state component to two boundary states]]
and force the first odd S(4,0) branch into one of them. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/zero_exit_returns|complete boundary-return argument]]
has an exact increasing original-source return, refuting universal rank
descent. Centered positive-level descent and finite weighted covers
survive; the full cyclic divisor and levels 6 and 8 remain open.

For the binary common-coast subfamily, the
[[theory/g0_cycles/shifted_gcd/L10122_common_coast_binary_exclusions/_index|qualified whole-word exclusions]]
settle mechanical and two-run words at arbitrary length. The
[[theory/g0_cycles/shifted_gcd/L10121_common_coast_word_resultant/_index|resultant and complete boundary identities]]
retain a necessary divisor condition for other words. The
[[theory/g0_cycles/shifted_gcd/L10123_common_coast_finite_places/_index|finite-prime closing controls]]
exclude fixed local integrality tests as a replacement for that
divisor. A cycle-dependent prime power at the actual closing root,
or a uniform whole-word norm-intersection bound, remains unproved.

[[theory/g0_cycles/shifted_gcd/L2765_mixed_closing_length/_index|The mixed-closing odd-integer recurrence]]
has a
[[theory/g0_cycles/shifted_gcd/L10106_two_sided_length_floor/_index|two-sided ordinary floor]]
which combines with
[[theory/g0_cycles/shifted_gcd/L10110_context_length_floor/_index|context spacing to force at least 992331170 returns]].
[[theory/g0_cycles/shifted_gcd/L10111_binary_context_floor/_index|The binary alphabet has a stronger minimum and period bound]].
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/context_closure/_index|The complete-closing continuation]]
records an exact barrier for the uniform-floor spacing relaxation and
the narrowed ordinary zero-offset problem. Full divisibility remains open.
[[theory/g0_cycles/shifted_gcd/L2766_coalescing_sibling_closure/_index|The coalescing-cover interface]] transfers the retained 59-state conclusions through all sibling lifts. Its [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/shadow_boundary_rank|finite boundary test]] retains a sibling-only remainder of 98 cylinders at three fifth-level roots; [[theory/g0_cycles/shifted_gcd/L10132_three_residual_cylinder_exclusions/_index|ten exact rejecting leaves]] completely exclude three of them, leaving 95 parent cylinders not wholly excluded. Canonical level can grow on an ordinary prefix; a rank on complete returns remains unproved.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/guarded_returns|The guarded cyclic-return construction]] supplies a low-level cross-section, a bounded expanding-component consumer, and exact local exponent bounds from rejected signed shadows. Ordinary first returns refute closure of the next crossing in the three original roots; two new targets are excluded by complete covers, and two others remain open. The local graph has 1059 complete successor lists and 270 unexpanded targets. The missing implication is a rank or incompatible closing equation on entire returns to an original signature, allowing intermediate new classes. This acts on GAP 3 and does not settle GAP U or the crossing-free branch.

## Scope of the consumer

[[theory/g0_cycles/L2180_all_phase_prefix_realization/_index|L2180 realizes every finite allowed prefix]];
finite prefix realizability is therefore not an obstruction to the class.
In the comparison domain M=2^delta-1, q<M, n_i+q=2M u_i, a closed
minimum-greater-than-one cycle would have G>=2M>2q. A proof of the target
would supply this precise exclusion branch of the
[[research/g0_cycles/shared_integer_values/moment_closure/_index|shared-value moment sketch]].
[[theory/g0_cycles/shifted_gcd/L2744_consumer_exclusion/_index|The exact consumer statement]]
allows delta to be a proper divisor of H. At this modulus it requires
d_delta=q and does not require the ordinary shifted values to have gcd one.
The further implication that every hypothetical ordinary cycle enters this
class or has a valid residual certificate remains open. Neither the adaptive
zero construction nor the bounded annular alternative is asserted to cover
all cycles. No whole-conjecture or whole-pillar result follows here.

## Exact failures and repairs

[certificate_tests.md](certificate_tests.md) records the closed 41-letter
witnesses, the union refutation, its scoped repairs, and exact pair compression.
[graph_tests.md](graph_tests.md) records the first-descent tests and local
ordering failures. [closure_route.md](closure_route.md) states the coupled return
argument, its finite-prefix obstruction and the precise height gap.
[window_obstructions.md](window_obstructions.md) keeps the exact crossing-free failures and surviving identities. [mixed_returns.md](mixed_returns.md) gives the full scalar closing recurrence and the tested ordinary-divisibility continuation.
These are different uses of evidence: witnesses refute
universal assertions, while successful finite tests leave global claims open.
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|the shared exact evidence]] provides ordinary-clone replay inputs and one entry point.
All new results have author standing; no independent examination or Lean
verification is claimed.
