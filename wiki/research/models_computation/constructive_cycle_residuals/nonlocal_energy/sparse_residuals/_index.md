---
name: research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals
desc: "Bounded signed suppliers fail; guarded affine transfer and explicit literal costs leave source selection open."
tags: []
sources: []
created: 2026-10-28T13:33:53Z
updated: 2026-10-29T01:34:44Z
---

# research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/_index|..]]

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/block_transport|block_transport]]: Exact run transport and mixed-block counterexamples leave odd nonlocal norm supply open.

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/evidence/_index|evidence/]]: Exact source, finite-coefficient, literal-cost and native-control evidence.

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/family_bounds|family_bounds]]: One-block finite coverage and conditional external corollaries of the two-block bound.

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/_index|guarded_transfer/]]: Mixed affine families retain exact zeros and literal costs; complete-source strict-band selection remains open.

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/signed_selection|signed_selection]]: Backward descent, local realization and exact zero relations preserve the unresolved norm-selection input.

***

The target is exclusion of every nonterminal positive integer 3x+1 cycle.
All source calculations retain one complete word, the original D=2^A-3^K,
its rotations, and all maximal-block quotients. No rational counterexample
below is a cycle counterexample.

## Current proof sketch

1. An ordinary nonterminal source has odd integral coordinates, rotations at
   least five, 4A<7K and an exponent-one unit u of mass five.
2. [[theory/models_computation/L9652_s_adic_residual_compilation/_index|The norm consumer and literal compiler]] turn a nonzero
   norm certificate into an even-sum vector with literal image in (0,1),
   retaining explicit mass, height and support.
3. **[GAP 1.]** Supply such a certificate on the ordinary source without
   assuming nonintegrality. On that class the unrestricted supplier is
   target-equivalent by the consumer and vacuity, not a weaker keystone.
4. PS OR PS_3 is false on complete positive rational sources, by
   [[theory/models_computation/L9660_pair_triple_supplier_counterexample/_index|the full 15601-letter counterexample]]. Here PS means a nonzero
   pair norm below one, and PS_3 means an odd-sum support-three,
   height-two norm below one. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/_index|guarded affine repair]] allows growing coefficients and
   has no zero fibre. Its complete-source selection condition remains open.
5. [[theory/models_computation/L9659_dual_carry_two_fibre_constructor/_index|Dual carries]] alternatively construct D explicit even vectors
   of source-dependent finite cost, with g exact zeros and D-g strict
   literal images below one, where g=gcd(D,rho_0). **[GAP 1 remains.]**
   The entire ordinary fibre has g=D. Neither positive height nor an
   odd-parity lift supplies a strict nonzero image there.
6. A supplied certificate contradicts the integrality in step 1. No
   density statement, generic concentration or positive zero-fibre count
   supplies the missing strict nonzero band.

## Exact failures and repair

[[theory/models_computation/L9653_two_block_local_sparse_failure/_index|The 41-letter locality counterexample]] fails PS, every odd
support-two test and every two-block-local PS_3 test, but has a nonlocal
triple of norm below one and a compiled literal vector. Thus the pair
supplier alone and the local repair are both false universally.

[[theory/models_computation/L9654_odd_triple_shadow_counterexample/_index|The compressed shadow counterexample]] fails the entire
PS_3 family: its exact minimum is one. Its pair certificate is explicit.
These two sources are complementary calibration tests. The complete
15601-letter source refutes their combined bounded alternative, while
retaining a mass-four guarded quad and growing-coefficient certificates.

[[theory/models_computation/L9655_fixed_mass_shadow_barrier/_index|The fixed-mass shadow barrier]] also defeats every fixed odd
mass bound on some thin positive rational source. Growing coefficients,
nonlocal support and the pair compiler remain outside that obstruction.
The implication from failure of every bounded odd triple to existence
of a small-norm pair is false on the complete counterexample. The live
repair seeks an explicitly costed growing-coefficient residual from
source-dependent guarded orbits. A general selection theorem is missing.

[[theory/models_computation/L9656_two_block_quotient_bound/_index|The complete two-block height bound]] gives an unconditional
family inequality and a literal consumer under an explicit conductor gap.
The [family discussion](family_bounds.md) separates its finite coverage
and conditional external corollaries from an all-word supplier.

## Retired endpoint-balance repair

[[theory/models_computation/L9651_q01_component_decomposition/_index|The Q01 component decomposition]] shows that the three
selected balances telescope on cycles. Q01 nonexistence is exactly cycle
exclusion conjoined with a nonclosed-path exclusion. Q01 remains open,
but its cyclic component has no extra constraint. This does not prove a
blanket impossibility for other potentials or for linear programming.

## Integrality, controls and standing

For odd coefficient sum the original numerator is odd and nonzero, so
the deciding norm has only a three-adic saving. Pair differences may
also gain a two-adic factor; their exact nonzero condition must be checked.
On an ordinary source every nonzero integer combination has norm at
least one. Native 3x-1 and 5x+1 controls satisfy the same fact using their
native {2,p} norm and quotient ((p-2)x+c)/2^k. Terminal repetitions also
retain no forbidden literal gap.

All filed results are author-recorded tier zero. The bounded combined
supplier is refuted on rational sources. The growing-cost supplier has
no universal proof, independent verification, or claim to be a strictly
weaker target. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/evidence/_index|exact evidence]] retains the
complete finite inputs and the reduction for the compressed word.

## Block transport

[Exact block transport](block_transport.md) gives a strict nonzero pair
criterion within identical-block runs. The 41-letter source has such
runs but lies outside that criterion. It also defeats the adjacent and
four-coordinate nonlocal mixed-defect constructions, with all 289
ordered block-edge pairs checked and minimum nonzero norm one.
Its odd nonlocal certificate survives as a cross-block affine expression.
The missing simultaneous size and valuation bound remains part of GAP 1.

## Signed selection and exact fibre subtraction

[[theory/models_computation/L9657_bounded_crude_supplier_counterexample/_index|The 971-letter counterexample]] refutes the proposed bounded
crude-size shortcut on complete positive rational sources. Every pair
norm exceeds two and every odd support-three, height-two crude ratio is
at least one. Its actual odd triple q_970-x_11+x_968 has norm below one.
Thus this source does not refute the combined norm supplier; cancellation
cannot be replaced by that crude bound. The larger complete source does
refute the bounded combined supplier.

[[theory/models_computation/L9658_signed_cut_transfer/_index|Weighted cut transfer]] gives exact positive averages and a
signed jump estimate. An interior average does not force a coherent cut,
as the five-edge counterexample shows. Full-cycle winding eventually
gives a cheap affine representation only when a small norm was already
supplied. Its costs and the unit substitution are explicit.

[[theory/models_computation/L9659_dual_carry_two_fibre_constructor/_index|The dual recurrence]] retains complete closure and subtracts
the zero fibre exactly. It produces a literal residual of mass 46 on the
unchanged 41-letter source and mass 1226 on the 971-letter source. Its
linear-cost dilute-shadow specialization also handles the unchanged
compressed source. The exact collision guard is still g=D, so none of
these constructions establishes noncollision on the ordinary source.

The [signed-selection analysis](signed_selection.md) retains backward
coefficient descent, matching-window criteria, the local-realization
consumer, the zero-relation lattice, and their precise failure points.
The live next link is source-dependent band selection for the
[[theory/models_computation/L9662_guarded_affine_orbit_selection/_index|guarded affine family]], whose zero fibre is empty. The
[[theory/models_computation/L9663_source_local_smooth_division/_index|source-local compiler]] retains explicit literal costs. Complete
ordinary source closure has not been shown to force a small norm.
No recognized external open-problem implication of that exact gap is
known here, beyond its stated cycle-exclusion equivalence.
