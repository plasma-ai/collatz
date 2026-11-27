---
name: research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence
desc: Exact retained polynomial witnesses, full-lattice norm certificates, complete prefix contents and literal border checks.
tags: []
sources: []
created: 2026-10-29T12:20:23Z
updated: 2026-10-29T21:26:42Z
---

# research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence

[[research/spine_potential/g1_tower_kill_l527/direct_confluence/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/produce.py|produce.py]]: ...

***

The entry point is main.py. From the repository root run:

    uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/main.py

The default check uses exact integer and rational python-flint arithmetic.
It verifies seven retained quotient rows and their full actual-root input
bases, every contact coefficient, exact D division and derivative selection,
both complete contents, and all stated primitive original values. It also
checks five full-lattice Gram-Schmidt norm certificates, full fixed and
diagonal border lattices, value-index and affine-coset compatibility, the
literal triple direction, signed and quinary cycle roots, and the inflated
relation control. The default additionally reconstructs the native full
contact bases at stages 4 and 5 and checks their odd-saturated complete
original images; complete truncations use stages 3 through 6.

Dependencies are repository tools, python-flint, and the existing retained
short_spaces and full_lattice owners used by util/native.py. Runtime is
normally a few minutes. The optional --quick omits only the native-stage
checks; it does not weaken the literal coefficient and value checks.

The accepted inputs are assets/literal_witnesses.json and
assets/norm_certificates.json. The first retains every coefficient of each
quotient, its full rooted input basis and its integral relation. The second
retains complete coefficient bases whose exact Gram-Schmidt pivots certify
the stated norm lower bounds. main.py rebuilds the source and entire integer
contact kernels independently of the discovery reduction and checks these
assets. Cached output is not an input or warrant.

The optional produce.py explores precision cosets and writes candidates
only under ignored output/. Its candidates become evidence only after
deliberate retention and independent checks by main.py. Neither a finite
search nor a short reduced basis row proves coefficient optimality.

This evidence supports the finite and algebraic clauses of
[[theory/g1_tower/L12372_literal_root_triple_content/_index|L12372's complete triple contents]],
[[theory/g1_tower/L12373_useful_root_quotient/_index|L12373's useful divided relations]],
[[theory/g1_tower/L12374_literal_zero_border_price/_index|L12374's literal border counterexample]],
[[theory/g1_tower/L12375_filtered_value_coset_border/_index|L12375's value compatibility]], and
[[theory/g1_tower/L12376_literal_filtered_quotient_witness/_index|L12376's finite selected quotient]].
The mathematical proofs carry their general quantifiers. No whole-L527,
cofinal source acquisition, or universal correction-height assertion is
established by computation.


## Complete boundary evidence

The same entry point also runs util/boundary.py in both default and quick
modes. The accepted inputs and their exact roles are:

- assets/contact_image_counterexample.json: the complete original seed-62
  source, two full coefficient basis rows and both cleared images.
- assets/two_pulse_witnesses.json: all eighteen two-run border cases and
  their exact global weighted nonroot minima.
- assets/prefix_witnesses.json: four complete original prefixes, full image
  bases, selected coefficient vectors and finite coefficient-box comparisons.
- assets/selected_boundaries.json: five short three-run tests, three first
  independent borders and three growing-boundary tests. Every record carries
  the original positive integer, entire parity head and local word, full
  local coefficient basis, complete original source, selected coefficients,
  contents and primitive images. The checker reconstructs the full integer
  lattice and validates the selections without replaying or trusting LLL.
- assets/constant_boundary.json: the fixed rational coefficient clusters,
  their complete denominator and norms, and exact independent pairs at
  d=13,14,15,16,17,20,24,32,64,128,256. The six-cluster certificate
  proves the stated uniform norm through the written disjoint-support
  reduction; the finite d tests are corroboration.
- assets/boundary_prices.json: seven fixed complete original heads and their
  original integers, old and new directions, full contents, actual values
  and common-floor prices at d=17,24,32,64,128,256,512.
- assets/bezout_witnesses.json: complete primitive output coefficients and
  denominator, grade and original-price data on the three growing-boundary
  sources. Exact division and every contact row are recomputed.
- assets/chain_controls.json: nine complete finite chain tests and five
  inflated-bank trajectories, with exact positive seeds, completion lengths
  and tested present-dominated anchors. The checker runs them through the
  known terminal cycle; cached trajectory lengths alone warrant nothing.

All these witnesses come from exact literal-source construction, polynomial
elimination and finite integer-lattice searches. Their provenance is the
construction specified in the claim proofs and
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/boundaries|the
boundary research account]]. No previous-run file or private path is needed.

The checker additionally tests 303 distinct-state zero windows and 555
fixed-seed integer-lattice ternary classes. All mathematical obligations use
the shared Checker and exact integer/rational arithmetic, including under
`python -O`. Every obligation failure gives a nonzero exit. Nothing is written
by the boundary checker. The native leg retains its declared disposable output.

This additional coverage supports
[[theory/g1_tower/L12377_strict_contact_image/_index|L12377's full image witness]],
[[theory/g1_tower/L12378_literal_orbit_floor/_index|L12378's orbit identities]],
[[theory/g1_tower/L12379_two_pulse_contact_lattice/_index|L12379's complete border lattices]],
[[theory/g1_tower/L12380_constant_norm_boundary/_index|L12380's fixed polynomial certificate]],
[[theory/g1_tower/L12381_prefix_ternary_strata/_index|L12381's exact prefix and class interfaces]], and
[[theory/g1_tower/L12382_coprime_boundary_jet/_index|L12382's fully reduced construction]].
The finite selections assert no shortest coefficient representative or optimum
primitive price. No source acquisition from arbitrary H1 is tested.

## Complete selected geometry

Both default and quick modes also run util/cross_section.py,
util/selected_geometry.py and util/integer_controls.py. The cross-section
checker reconstructs the three complete rational modules, intersects all
integral congruences, compares full coefficient HNF with the direct contact
kernel, and checks all nine earlier selections and their cancellations.

The additional accepted input assets/selected_geometry.json contains:

- Fifteen complete selected polynomial outputs: four joint-metric outputs,
  six wide actual-image outputs, three literal controls and two further
  binary-filtered image outputs. The joint records retain the raw basis
  coefficients, exact affine class, formal division and final coefficient row.
- Three image-ray records with their full defining origins, odd-scale
  outputs, exact Euclidean-minimum witnesses and declared norm thresholds.
- Two complete fixed-source border sequences, with the original primitive
  direction, ray indices, coefficient and image ranks, and nonzero-value tests.

Sources and full families are rebuilt from positive integer starts and the
existing selected_boundaries.json data. Every contact, image, value, content,
family membership and norm is checked exactly. Three selected affine classes
are also rebuilt directly to verify their simultaneous coefficient/image
rounding certificates. No discovery optimizer or stored success is a premise.

util/sphere.py performs complete rational sphere enumeration in ranks two
and three, with integer-square-root branch bounds. It independently recomputes
fixed-image, odd-coset and nonzero-ray Euclidean minima. Any branch limit aborts
with failure, never a partial certificate. Forty-eight exhaustive small-lattice
comparisons test the routine separately. These minima apply only to the three
declared rays and families; they are not global l1 optima. All obligations
remain active under python -O. No selected-geometry checker writes output.

The finite-realizer controls check the integer ceiling, the missing converse
at prescribed grade, the all-odd rational compatible limit, and the complete
primitive transport identity including odd image content. Their inputs are
explicit integer families or existing complete prefix fixtures.

This coverage supports [[theory/g1_tower/L12383_complete_cross_section/_index|L12383's
full integral section]], [[theory/g1_tower/L12384_selected_metric_rounding/_index|L12384's
selected rounding interface]], and [[theory/g1_tower/L12385_odd_image_ray_lifts/_index|L12385's
ray identities and finite exact obstructions]].
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/geometry|The research
account]] specifies their role and the remaining H1 gap. Neither finite
success nor these restricted minima supply a cofinal source estimate.

## Complete block phases and price controls

Both default and quick modes also run util/block_phases.py and
util/price_controls.py. Their additional accepted input is
assets/block_phases.json. It contains the complete raw and primitive
polynomial rows for twenty changing-direction selections, the two full
three-step block fixtures, all67 modular rejection certificates, eight
raw Euclidean affine-minimum witnesses, four whole-anchor selections and
four grade repairs on the same400-step positive realizer, and24 literal
old-head controls. The original and local integers, complete prefix
parameters and mixed classes are retained with each applicable witness.
The parity word itself fixes the finite realizer independently.

The checker rebuilds full integer contact kernels and original prefix
transport, all contact rows, exact value classes, formal coefficient gcds,
complete original-image contents and actual/common-floor margins. Wide
outputs are reconstructed in the complete cross section, including all
excess-degree cancellations. The wide family is the complete transport
of the declared local lattice, not the whole original lattice. The old
carry at grade74/order116 is specifically z^31 K(43,85).

All block kernels use the strengthened order N+r-s. The checker also
rebuilds the three zero old lattices, checks every smaller grade before
the first rank-two carry, strips inherited shifts and checks the entire
98-jet feasibility box at each of the two short fixtures. Each infeasibility
dual is integral on every column of the full equation matrix and nonintegral
on its prescribed target.

The eight raw Euclidean minima are recomputed by complete rational sphere
enumeration on the entire homogeneous mixed-class kernel. Integer-square-root
bounds include every candidate within the retained witness sphere. A
100000-branch cap is a refusal with failure, never a truncated certificate.
Eight sheared rectangular-lattice controls compare this routine against
independently known minima, including nonzero perpendicular components.
No primitive-price, coefficient l1 or all-class optimum is asserted.

The price controls reconstruct sharp unrestricted-margin witnesses,1600
complete truncations, the repeated-OE toll formula, arbitrary-gap toll
counts and finite formal H1 clearances. They also check unit leading
ideals, independent evaluated images and inflated-relation cancellation
on all24 signed and quinary old-head fixtures. General quantifiers belong
to the written proofs, not the finite calculations.

All obligations use Checker and remain active under python -O. This
additional coverage writes no output and normally takes seconds. It
supports [[theory/g1_tower/L12386_unrestricted_actual_price/_index|the exact
unrestricted price classification]],
[[theory/g1_tower/L12387_complete_block_phase/_index|the block-phase interface]],
[[theory/g1_tower/L12388_unit_jet_head_cost/_index|the old-head obstruction]],
[[theory/g1_tower/L12389_formal_h1_block_controls/_index|the formal H1 controls]],
and the finite comparisons in
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/block_phases|the block research argument]].
It supplies no infinite positive H1 source, source-conditioned phase bound
or proof of L527.

## Gap and complete-class coverage

The gap_classes helper replays the exact zero-interval, coupled-anchor and fixed-formal-source tests, full actual-value fibers and binary classes, four nested-grade primal/odd-dual minima, and forty saturated image indices. Inputs and full witnesses are retained in assets/anchor_windows.json, gap_selection.json, value_classes.json, grade_classes.json and saturated_images.json. The existing block_phases.json supplies the unchanged positive source. All paths resolve relative to the evidence files; nothing reads disposable working storage. Every claimed enumeration must finish, including under python -O. The quick option includes this entire added coverage and omits only the unchanged native-stage leg.
