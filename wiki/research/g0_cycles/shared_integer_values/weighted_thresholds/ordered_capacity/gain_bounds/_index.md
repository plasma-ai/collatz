---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds
desc: Exact shifted gains, record dependence, and literal ordinary-source bounds isolate the remaining arithmetic cost of repeated ascents.
tags: []
sources: []
created: 2026-10-28T09:45:22Z
updated: 2026-10-29T22:37:41Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/evidence/_index|evidence/]]: Exact record and offset controls, ten complete ordinary trajectories, literal valuation-clock resets and the full finite three-ascent cylinder box.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/first_residue/_index|first_residue/]]: A nonlinear first-descent cost and exact least residues isolate the remaining variable-height valuation problem.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/_index|literal_windows/]]: A refuted rational supplier leaves the ordinary least-cycle problem; an anchored-block capacity cut gives a restricted exclusion.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/records|records]]: Record phases can change the zone; denominator clearing preserves literal offsets but does not eliminate unit-sensitive integer occupancy arguments.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/repeated_blocks/_index|repeated_blocks/]]: Repeated-block charges expose an endpoint lattice; a compressed rational witness separates all tested local size and energy bounds from shared integer occupancy.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/residue_energy/_index|residue_energy/]]: A nonlinear residue energy reduces three ascents to one exact tail valuation; ordinary least-cycle flatness and flat closure exclusion remain open.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/source_cost|source_cost]]: Three consecutive ascent runs have an exact least-source formula; a residue-energy reduction isolates the still-open terminal valuation bound.

***

The target is the absence of nontrivial positive integer unit cycles.
The source-conditioned cut construction retains one actual odd integer in
both incident equations, its outgoing and incoming residue classes, and its
rank. The following argument sharpens its open excursion input; it does
not prove the target. All closed results here are author-recorded, tier 0.

## The complete route and its open links

For a primitive positive exponent word put $K=|W|$, $E=\sum e_i$,
$\rho=3^K/2^E<1$, $u_j=3^j/2^{S_j}$, and
$H=K/[3(1-\rho)]$. A homogeneous record rotation has $u_j>\rho$
for every proper prefix and its rational fixed point satisfies $y_0<H$.
Records need not be unique. Set $t=\lceil\log_2H\rceil+1$.

1. [[theory/g0_cycles/L2623_ordered_transport_capacity/_index|L2623 supplies the exact transported intervals, joint cylinders and ordered occupancy test]].
   Every actual integer cycle supplies an assignment at every record.
2. [[theory/g0_cycles/L2626_exact_row_zones/_index|L2626 forces a row when its integer defect is smaller than its divisibility modulus]].
   At a specified record, call the word flat when all rows are forced,
   steep otherwise. The closing row is always forced.
3. [[theory/g0_cycles/L10315_shifted_gain_record_bounds/_index|L10315 rewrites that criterion using the gain at the end of the outgoing window]].
   A first unforced row yields one ordinary start $n<H$ and a literal
   prefix with gain greater than $6n^p$, where $p=2\log_2 3-1$.
4. **Open F:** exclude simultaneous integer occupancy of all cylinders
   at every eligible flat record. On a flat record, occupancy already
   forces literal closure, even without the rank condition. Its
   equivalence to integrality gives no integrality exclusion.
5. **Open ordinary supplier:** show that the
   [[theory/g0_cycles/L10326_least_cycle_flat_record/_index|least nontrivial ordinary cycle under $(K,E,\min y)$ has a flat record]].
   Together with F this excludes the cycle. The stronger S statement
   requires a flat record on every ordinary cycle. The all-time inequality
   (G) below is sufficient for S, but is not assumed or pursued as the
   required input. No converse or strictly weaker keystone status is asserted.
6. [[theory/g0_cycles/L10316_ordinary_ascent_envelope/_index|L10316 bounds every ordinary prefix with at most two ascent runs]].
   It excludes such prefixes from the first-unforced-row case. It also
   supplies a bound when total ascent length is at most three times the
   first run length. The general number of runs remains open.
7. [[theory/g0_cycles/L10317_single_orbit_clock_resets/_index|L10317 gives a repetition budget and literal expanding returns that reset its valuation clock arbitrarily high]].
   These refute monotone depletion of that clock, not the source-sensitive
   gain bound. The next missing input must charge resets against the
   original source and, for S alone, may also use cyclic closure.
8. [[theory/g0_cycles/L10318_three_ascent_residue_cost/_index|L10318 isolates a sufficient least-positive-residue estimate for three ascent runs]].
   It survives its finite first test but is open. Even proving it would
   leave arbitrary descent strings and unbounded numbers of ascent runs.

The sufficient global input is

$$
u_j(n)\le6n^{2\log_2 3-1}
\quad\text{for every positive odd ordinary }n\text{ and every }j\ge0.
\tag{G}
$$

F plus (G) implies the open ordered-cylinder supplier L2625 and the cycle
target. The weaker S formulation concerns actual integer cycles; it need
not exclude every rational-domain assignment in L2625.

## Exact source exclusions and surviving constructions

The complete ordinary trajectories from
$3,7,27,31,97,703,9663,77671,837799,670617279$ reach one and have
$\max_j u_j\le6n^2$. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/evidence/_index|exact evidence reconstructs all ten trajectories]].
After reaching one the gain decreases by $3/4$ per step, so these are
all-time bounds for the ten named starts. Since $p>2$, none can anchor a
nonintegral full-depth ordered assignment at any word, height or seam:
a flat assignment is integral, while a steep one contradicts the bound.

Thus the multiplier-three version of
[[theory/g0_cycles/L2629_literal_path_gluing/_index|L2629's conditional gluing construction]]
needs a different actual source with the required gain, followed by its
independent height, collision and seam-capacity conditions. The two
multiplier-five constructions do not supply it. This is an exclusion of
specified anchors, not a refutation of the gluing mechanism.

The native graph certificate supplier L2621 remains equivalent to the
whole cycle target in its stated model. Neither record optimization nor
the restricted ascent bounds supplies its unrestricted certificate.

## Failures and the next arithmetic input

[[theory/g0_cycles/L10319_spacing_record_surrogate/_index|L10319 refutes replacing integer occupancy by spacing, rank minorants and the unit product bound]].
Its rational $1^{127}2^{179}$ cycle has minimum above 1956 and every
sorted gap above 213, yet its only record is steep. Record selection
can help within the precise factor in L10315, but cannot remove arbitrary
excursions. A literal-source replacement must also retain joint occupancy.

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/records|record and offset analysis]]
explains why denominator clearing does not classify all nonlinear
threshold arguments. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/source_cost|joint source-cost calculation]]
states the explicit residue estimate still missing after the clock repair.
The finite tests have not supplied any of F, S or (G). These are open
arithmetic inputs, not consequences of telescoping crossing counts.


## Literal-window continuation

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/_index|literal-window construction]] replaces
run-length size occupancy with the least ordinary source of each actual
outgoing word. [[theory/g0_cycles/L10322_run_occupancy_surrogate/_index|L10322 refutes the stronger run-occupancy surrogate]],
while [[theory/g0_cycles/L10323_literal_window_cost/_index|L10323 refutes the full simultaneous-window supplier]].
Signed carry equations retain the source, but neither their ranges nor
the repaired local product supplies the missing strictness. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/compatibility|many-dip counterexample passes every cost and fails injective source occupancy]].
The stronger rational ordered-occupancy supplier is an open diagnostic.
The [[theory/g0_cycles/L10327_anchored_block_source_capacity/_index|anchored-block capacity theorem]] supplies a restricted ordinary
exclusion for every block schedule in an explicit depth band; it leaves
the least ordinary cycle supplier open.

The elementary region [[theory/g0_cycles/L10320_three_ascent_occupancy_region/_index|L10320]] and conditional
cofinite bound [[theory/g0_cycles/L10321_abc_three_ascent_cost/_index|L10321]] sharpen the three-ascent
input without proving it. The abc implication gives no reverse reduction
or hardness classification. F remains a separate open target link;
the least ordinary cycle supplier, the stronger S and the full ordinary
gain input remain open.

## Nonlinear residue continuation

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/residue_energy/_index|residue-energy construction]]
proves a contraction in the final ascent length and a uniform safe
region for large least residues. It reduces the three-ascent estimate
exactly to a terminal valuation on one canonical ordinary source.
The [[theory/g0_cycles/L10342_first_descent_cost_slices/_index|first-descent reduction]]
proves the complete first-run slice through 256 and an all-length slice
for normalized cofactor at most 4095. Its
[[theory/g0_cycles/L10343_uniform_first_descent_cost/_index|nonlinear first cost]]
is a stronger sufficient input. The uniform valuation bound, arbitrary
descent strings and unbounded run counts remain open.

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/residue_energy/scope|scope analysis]]
keeps the cycle quantifier explicit. Bounds over every formal height
are equivalent to (G), and bounded homogeneous gain does not bound the
accumulated affine forcing by the affine identity alone. A singleton
record criterion blocks an automatic multiple-record repair. Actual
integer occupancy supplies an injection, but that fact is not a theorem
forbidding a new capacity deficit derived from additional cycle structure.

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/repeated_blocks/_index|repeated-block continuation]]
retains exact shared-endpoint charges and their missing congruences.
A primitive rational witness passes all prescribed windows, all
repeated-block size costs and all local three-ascent energies while
every record is steep. It fails shared integer occupancy. Thus these
real inequalities do not supply the ordinary propagation step by
themselves. The canonical valuation bound remains open, with an exact
run law and a positive two-descent estimate; neither establishes an
abc-hardness classification or closes F or S_min.
