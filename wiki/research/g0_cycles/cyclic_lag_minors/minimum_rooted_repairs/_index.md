---
name: research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs
desc: "Minimum-root residues, context quotient targets and guarded polynomial certificates, with the uniform closed-source selection gap explicit."
tags: []
sources: []
created: 2026-10-27T19:34:40Z
updated: 2026-10-27T22:15:54Z
---

# research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs

[[research/g0_cycles/cyclic_lag_minors/_index|..]]

[[research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/comparisons|comparisons]]: Full cyclic exchanges, an elementary mechanical-word certificate, and exact pair and mixed-product tests with their height costs.

[[research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/evidence/_index|evidence/]]: Exact affine rows, localization comparisons, conductor witnesses, descent words and forcing-dependent certificate checks.

[[research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/residues_and_pins|residues_and_pins]]: Exact prefix residue wraps, their digit charge, and the closed-source real pin with every cyclic context divisor retained.

[[research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/root_cover|root_cover]]: Descent guards extend to infinite residue tails, while long expanding paths obstruct a fixed-horizon cover; the closed-source cover remains open.

***

The target is the exclusion of nontrivial positive ordinary cycles of
the unit Collatz map. A single such source supplies all ordered odd rows,
both cyclic seams, its minimum and every integrality condition below.
The arguments are author-recorded. They do not solve L526.

## Current proof sketch

1. A nonzero ordinary integer has two-prime norm at least one.
2. Exact residue append laws describe the ordinary minimum's binary
   digits; [[theory/g0_cycles/L2958_first_contraction_localization/_index|localization at first contraction]]
   identifies its least lift and supplies a qualified prefix height.
3. The [[research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/residues_and_pins|closed-source pin]] and exact context
   divisors give finite pair and mixed-product certificates.
4. For an interior contraction, [[theory/g0_cycles/L2961_first_contraction_split_denominators/_index|the exact shorter-target denominators]]
   retain the missing ordinary-target guard. Moving to quotient labels
   does not solve it: [[theory/g0_cycles/L2959_context_quotient_target_bound/_index|bounded quotient targets]]
   cannot be nontrivial unit cycles.
5. [[theory/g0_cycles/L2960_descent_guarded_context_polynomials/_index|Descent-guarded polynomials]]
   cross a context-only height ceiling with fully charged degrees and
   forcing. Their finite closed-source test succeeds.
6. **Open:** uniformly select a context, justified height and nonvanishing
   guard for every hypothetical source, or construct a strict ordinary
   nontrivial target with every denominator retained. The
   [[research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/root_cover|root-cover construction]] states this input and
   its tested open-path obstruction.
7. Such a nonzero subunit certificate contradicts step 1. This last
   implication is proved conditionally; step 6 has not been supplied.

The supplier over hypothetical countercycles is equivalent to the whole
cycle exclusion, not an independently established weaker keystone.
[[research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/comparisons|Exact rotation and mixed-product comparisons]]
explain why a pair-family failure is not a failure of all selected
minors. The [[research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/evidence/_index|shared evidence]] retains exact
inputs and ordinary controls.

## Failure points and the live repair

The nonnegative wrap sum is a digit expansion and freezes; it is not a
closed-source sign law. The smaller fixed point at a split can be
nonintegral. A quotient changes its forcing. A local short polynomial
must vanish at ordinary local lifts; a strict descent of such a lift
can exclude it as a cycle minimum, but those guards are not supplied
uniformly by increasing degree.

One live construction is a recursive cover by these guarded contexts
and the [[theory/g0_cycles/L2956_repeated_expanding_contexts/_index|charged repeated-block thresholds]].
Its first tests are the explicit descent tails and the long-one paths
in the root-cover analysis. The finite tests do not establish a cover
of arbitrary switching words; the full closing seam and the source
height must enter that missing implication.

The [[research/g0_cycles/cyclic_lag_minors/sparse_green_minors/_index|sparse cubic and coupled-residue continuation]]
adds exact cofactor heights, finite cubic certificates and a paid basis
repair attaining the positive-affine context ceiling. It then couples
the actual contexts at every phase. The full unit-source quotient
exclusion is open: native and offset excursions refute generic
carry-only laws, while the complete ordered unit constraints remain
available. A bound for closed sources cannot be transferred to all
integers of their local context; that false quantifier extension is
not a barrier to the guarded cover.
