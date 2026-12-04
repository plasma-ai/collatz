---
name: theory/g0_cycles/L7902_ordinary_unit_rectification_supplier
desc: "The odd-half-period changing-height unit source still needs a positive ordinary half target with full D-integrality."
tags: []
sources: []
id: L7902
statement: |
  Every positive ordinary literal 3x+1 cycle avoiding 1, with
  primitive odd period 2t for odd t, exponent total 2a, and
  nonconstant absolute half-height
  H_i=abs(sum_(j=0)^(t-1)e_(i+j)-a), supplies a positive ordinary
  literal 3x+1 cycle represented by a positive t-letter word v
  of total a. Equivalently, some such v has
  (2^a-3^t) dividing rho(v). The target avoids 1 and has strictly
  smaller original primitive odd and shortcut periods.
status: open
depends_on: []
created: 2026-10-27T09:25:43Z
updated: 2026-10-28T07:53:27Z
---

# theory/g0_cycles/L7902_ordinary_unit_rectification_supplier

[[theory/g0_cycles/_index|..]]

***

This is the restricted source-to-target assertion. The source is
one ordinary positive integer cycle with literal forcing one;
a rational cycle, a separately integral S loop, or an independently
chosen sign row is not an antecedent.

**Standing.** Open. The statement is not a proof of L526, and no
strictly weaker keystone or independent verification is claimed.
Even half periods, constant absolute height, the availability of
an even-even reduction, and omitted odd-gcd or coprime coverage
remain separate obligations.

[[theory/g0_cycles/L7900_cyclic_unit_rectification_identity/_index|L7900 supplies the target consumer and an equivalent unrestricted height formulation]].
It proves that existence of a positive t-word v of total a with
$D\mid\rho(v)$ suffices, with all rank and positivity conditions.
It does not supply v.

## Roadmap

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/_index|editable rectification argument]]
keeps the missing selection implication explicit.
The [[theory/g0_cycles/L7901_compatible_one_cut_seam_obstruction/_index|compatible one-cut protocol is excluded]].
The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/finite_correction|finite joint-source correction procedure]]
constructs all targets in its positive box and verifies the finite
upper bit boundary. The source box R<S is
[[theory/g0_cycles/L7915_forcing_general_source_box_completeness/_index|incomplete at positive general forcing]];
its closed-unit specialization remains open. The
[[theory/g0_cycles/L7914_complete_canonical_target_envelope/_index|complete canonical envelope]]
supplies unconditional bounds for the target search, leaving nonemptiness
for an eligible unit source as the unresolved implication.
Exact-zero switch charge is excluded by
[[theory/g0_cycles/L7903_nonzero_boundary_switch_charge/_index|L7903]].
[[theory/g0_cycles/L7904_ordinary_u_denominator_descent/_index|L7904 refutes dropping ordinary S]].
The separate [[theory/g0_cycles/L7906_ordinary_unit_seam_nonreversal/_index|finite-path non-reversal assertion]]
would establish the implication by source exclusion and is also open.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/crossing_shift|crossing encoding]] retains both conductors;
restoring the two ordinary traces is equivalent to the source input.
[[theory/g0_cycles/L7908_literal_absolute_fold_obstruction/_index|Absolute folding alone cannot literalize the forcing]].
The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/carry_rounding|tested carry-edit repair]]
permits changes at source agreement bits and outside the original source
support. Local marginal rounding has ordinary unit counterexamples,
and [[theory/g0_cycles/L7910_normalized_source_flow_obstruction/_index|source-supported normalized flow is fractional]].
The exact open obligation is to force a new ordinary target row using
the actual joint source; minimizing an edit score does not supply it.

[[theory/g0_cycles/L7911_positive_equal_total_half_words/_index|An equal-total half-word cut is always available]],
and [[theory/g0_cycles/L7912_ordinary_ternary_quotient/_index|the joint source gives an ordinary periodic ternary seed]].
Neither result forces a literal target. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/thirding_bounds|correction-bound tests]]
retain stable thirding and exact integer block amplitudes, while
refuting the tested local shadow bounds and forcing-covariant strip
completeness. The
[[theory/g0_cycles/L7917_cyclic_correction_compatibility/_index|exact cyclic correction criterion]]
includes wrapped homogeneous blocks and conditional positive integer paths.
It still requires a legal full-D endpoint; its paths need not stay in the
canonical envelope or preserve literal intermediate forcing.
[[theory/g0_cycles/L7918_one_factor_source_controls/_index|The finite one-factor controls]]
show why neither ordinary mode alone supplies that endpoint. Selection from
both modes of the same closed unit source remains open. A fixed target
predicate does not rule out a source-dependent construction, and no
whole-source unit counterexample is supplied.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/source_shadow/_index|literal gap-shadow and all-phase repair]] supplies
complete changed-forcing target equations and a local ordinary unit lemma,
but still lacks joint-unit nonemptiness. The source-quotient attempt selects
candidate endpoints before testing closure. Neither its finite successes
nor the separate conditional seam bound changes this claim's open standing.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/branch_rectification/_index|source-built branch and ordinary-orbit constructions]]
produce full native targets on 5063, 2617 and 4371895, including targets
outside the source-sum box. Their joint-unit reachability remains open.
[[theory/g0_cycles/L7923_attached_literal_component_obstruction/_index|Attached literal repairs cannot leave the source's functional component]],
even through new predecessor vertices. The ordinary-orbit repair permits
detachment; its remaining obligation is to force the required component
and ranks from both closed ordinary unit modes.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/_index|whole-phase correlated rounding construction]]
retains both modes in its simultaneous seeds and exact cyclic projections.
Its baseline native-coverage extension is
[[theory/g0_cycles/L7924_native_rounding_graph_completeness/_index|false even in an inhabited half cell]];
a common-threshold sweep repairs that example. The
[[theory/g0_cycles/L7926_cyclic_binary_rounding_criterion/_index|cyclic binary-rounding criterion]]
and [[theory/g0_cycles/L7925_adjacent_unit_strip_collapse/_index|total adjacent-strip theorem]]
provide exact consumers for proposed integer corrections. Each still needs
its compatibility hypotheses from the two modes of the same ordinary unit
source. Neither local edge feasibility nor minimal nonnegative defect
supplies those hypotheses. This leaves the present assertion open.
