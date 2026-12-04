---
name: research/models_computation/constructive_cycle_residuals/periodic_comparisons/minimum_pinning
desc: "Minimum-pinned comparison catalogues, failed finite suppliers and exact height-return repairs."
tags: []
sources: []
created: 2026-10-29T17:48:34Z
updated: 2026-10-29T17:59:06Z
---

# research/models_computation/constructive_cycle_residuals/periodic_comparisons/minimum_pinning

[[research/models_computation/constructive_cycle_residuals/periodic_comparisons/_index|..]]

[[research/models_computation/constructive_cycle_residuals/periodic_comparisons/minimum_pinning/catalogue|catalogue]]: Full mismatch-depth catalogue with minimum pins, finite counterexamples and literal coefficient costs.

[[research/models_computation/constructive_cycle_residuals/periodic_comparisons/minimum_pinning/evidence/_index|evidence/]]: Exact replay of full pinned catalogues, literal witnesses, cofactor counterexamples and fixed-mean returns.

[[research/models_computation/constructive_cycle_residuals/periodic_comparisons/minimum_pinning/height_fibres|height_fibres]]: A primitive maximal-cofactor counterexample and exact fixed-mean height catalogues with the ordinary component still open.

***

The target is exclusion of every nonterminal positive ordinary 3x+1
cycle. The proposed supplier uses the actual minimum of one complete
source, its original conductor and positive height before counting a
strict comparison band after exact zero subtraction. The explicit
comparison-length cap A+8 fails on positive rational sources. The
period-cofactor rigidity repair also fails. These are failures of
specific proposed sufficient premises, not counterexamples to the
ordinary-cycle target.

The [full comparison catalogue](catalogue.md) retains all mismatch
depths, including comparisons lost by source-prefix reduction. It
provides exact finite decisions, literal vectors and prices. The
[height-return analysis](height_fibres.md) replaces false period
rigidity with a valid finite reduction in possible minima for a fixed
exponent mean. Its four complete finite catalogues include primitive
cycles with more than the base period. The ordinary component remains
an exactly scaled copy of the original Collatz map.

These are author-recorded research arguments and finite checks. They
carry no independent review or new target standing. The
[[theory/models_computation/L12538_periodic_comparison_inverse_transfer/_index|reduced inverse transfer and literal compiler of L12538]]
provide the comparison interface, and
[[theory/models_computation/L12540_periodic_comparison_fibres/_index|the exact source-prefix fibre identity of L12540]]
explains why a prefix can preserve the residual without supplying one.
The [local evidence](evidence/_index.md) reconstructs every retained
finite conclusion from complete source words.

[[theory/models_computation/L12828_full_pinned_comparison_catalogue/_index|L12828 files the complete pinned catalogue and exact prefix price preservation]].
[[theory/models_computation/L12829_pinned_additive_cap_supplier/_index|L12829 refutes the explicit A+8 raw-band supplier]].
[[theory/models_computation/L12830_maximal_period_cofactor_rigidity/_index|L12830 refutes maximal period-cofactor rigidity]].
[[theory/models_computation/L12831_fixed_mean_height_return_reduction/_index|L12831 files the fixed-mean height reduction and four complete finite catalogues]].
Each has author-recorded tier 0 standing. Their conclusions do not
close the ordinary-source forcing gap.

## End-to-end sketch and exact gap

1. Assume a primitive nonterminal ordinary cycle. Its full original
   rotation and native block list consists of odd positive integers.
   An exponent-one edge gives a literal unit of coefficient mass five.
2. Retain the actual minimum m>1, its incoming exponent at least two,
   its outgoing exponent one, and the exact height inequality
   (3m+1)^K >= 2^A m^K.
3. Construct the complete finite comparison catalogue, or the actual
   source-affine endpoint transfer. Separate all exact zeros and retain
   literal mass, support and height. Complete source prefixes can repair
   comparison pins and conductor sign when a seed already exists.
4. **Open:** force a strict nonzero fibre from complete positive
   ordinary closure. The A+8 rational supplier is false, while its
   unspecified A+O(1) replacement is unproved. Neither longer rational
   witnesses nor the cofactor return catalogue supplies this input.
5. Compile a strict odd residual R and subtract it from the unit.
   Its even-sum coefficient vector has image 1-R in (0,2), contradicting
   the odd integrality of that same complete source.

Steps 1--3 and 5 are constructions or conditional implications.
Step 4 is the unresolved target link. On an ordinary source every
nonzero normalized comparison is an odd integer, so the strict table
is empty. The ordinary-domain universal supplier is equivalent to cycle
exclusion by its consumer and vacuity, and the Collatz conjecture implies
it by vacuity. It is not a weaker keystone. An assertion about all
positive rational sources is not substituted for that domain.

The tested full catalogue and height-return reduction remain usable
interfaces for a further attack. A continuation would need a
source-dependent estimate for primitive nonzero fibre mass, or an
invariant excluding the relevant ordinary return components uniformly
in the exponent mean. Neither estimate nor invariant is supplied here.
Increasing a finite comparison cap alone does not address this gap.
The counterexamples do not establish a general impossibility theorem
for nonlocal residual methods.
