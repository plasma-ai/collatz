---
name: theory/g2_divergence/div
desc: |
  The DIV-close lane: crash tables and basin absorption, the
  reciprocal-sum floor program, and the kernel run-count law -- the
  direct attack on emptying the divergent set.
tags: []
sources: []
created: 2026-07-23T22:20:00Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/div

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/div/L13872_threefold_residence/_index|L13872_threefold_residence/]]: In the closed interval from M to 3M the longest stay has
leading term log base two of M. The upper bound assumes
the finite-place Subspace Theorem and allows exit above 3M.

[[theory/g2_divergence/div/L13874_several_moving_intervals/_index|L13874_several_moving_intervals/]]: A fixed number of moving threefold intervals can cover at
most a fraction 1 - 1/log_2 3 of a fixed escape in the limit.
Each interval can have its own growth or decay rate. The proof
assumes the finite-place rational Subspace Theorem.

[[theory/g2_divergence/div/L13910_low_visits_and_short_rises/_index|L13910_low_visits_and_short_rises/]]: Many visits below a height require disjoint short rises
that more than triple the starting value. On an invariant
set with injective shortcut, bounded rise times recover
the full upper growth exponent.

[[theory/g2_divergence/div/L13911_short_falls_and_rises_in_translates/_index|L13911_short_falls_and_rises_in_translates/]]: In any interval of X consecutive integers, all but O(X^epsilon)
visits on a distinct segment have many short falls before the
visit and many short rises after it, within O(log X) steps.

[[theory/g2_divergence/div/L14032_confinement_and_short_swings/_index|L14032_confinement_and_short_swings/]]: Count positive starts confined over a fraction of their bit length.
The same rate bounds exceptional visits lacking many short rises
or falls by a prescribed factor in any translate.

[[theory/g2_divergence/div/L14033_odd_stays_below_2048_over_729/_index|L14033_odd_stays_below_2048_over_729/]]: For each fixed ratio above two and below 2048/729, a stay
of consecutive odd states has upper exponent below 1/11
in the floor, even allowing repetitions. This uses Wu and
Wang's linear form bound. The upper endpoint is excluded.

[[theory/g2_divergence/div/L14034_rational_heights_of_parity_prefixes/_index|L14034_rational_heights_of_parity_prefixes/]]: On a fixed escaping orbit with rare large gains, one estimate
gives the minimum rational height at every binary precision
throughout almost every neighborhood of logarithmic length.

[[theory/g2_divergence/div/L14070_affine_tests_of_nearby_states/_index|L14070_affine_tests_of_nearby_states/]]: Bound the part supported on fixed primes of nonzero affine
combinations of nearby states on finitely many escaping paths.

[[theory/g2_divergence/div/L14341_divisibility_on_short_incoming_paths/_index|L14341_divisibility_on_short_incoming_paths/]]: On a fixed escape with rare large gains, bound the part of
each nonzero source residual supported on fixed primes.
One exceptional set of centers suffices for all short
incoming paths. Arbitrarily long arrivals are outside the bound.

[[theory/g2_divergence/div/L14342_frequency_of_large_rational_heights/_index|L14342_frequency_of_large_rational_heights/]]: On every escape the dates requiring large rational height at
the local binary precision have lower density at least 3/8.
A finite estimate gives at least 1/3 of the dates on any cycle
staying at or above 2^71.

[[theory/g2_divergence/div/L14343_odd_pairs_with_large_rational_heights/_index|L14343_odd_pairs_with_large_rational_heights/]]: At a positive fraction of dates two successive odd steps occur
and every nearby state has large rational height at its own
binary precision. The starts may vary and the paths may repeat
states if visits to each bounded set are negligible.

[[theory/g2_divergence/div/L14346_binary_substrings_on_mean_drift_horizons/_index|L14346_binary_substrings_on_mean_drift_horizons/]]: Under a vanishing mean absolute drift condition on a fixed
escape, almost every neighborhood of logarithmic length
excludes long binary copies and complements inside any one
state. Shifts can vary and overlaps are allowed. The error
cap is fixed.

[[theory/g2_divergence/div/L14350_short_rises_and_falls_at_polynomial_heights/_index|L14350_short_rises_and_falls_at_polynomial_heights/]]: A positive fraction of sites below a quadratic or cubic bound
on a distinct segment forces linearly many short rises and falls
by factors above 8 or 24/5 respectively. Other heights are free.
The proof uses the finite-place rational Subspace Theorem.

[[theory/g2_divergence/div/L14351_confinement_with_a_fitted_correction_law/_index|L14351_confinement_with_a_fitted_correction_law/]]: For fixed band ratios between three and four, the time
outside the band and the information in the corrections
bound the length of a list of distinct sites. One distribution
can be fitted to the whole list. A pointwise error of two
alone permits laps of length proportional to the band floor.

[[theory/g2_divergence/div/L14419_minimum_odd_starts_in_an_eight_thirds_band/_index|L14419_minimum_odd_starts_in_an_eight_thirds_band/]]: For an odd start x above one whose first n odd returns
stay in [x,8x/3), the square of x exceeds 3^n through
n=136. At any length a failure must still span more than
a factor of two after any five sites are trimmed from
the ends. This leaves the general square bound open.

[[theory/g2_divergence/div/L169_index_fixed_record_identity/_index|L169_index_fixed_record_identity/]]: L169 (index-fixed record identity): for the odd-step map with
q = p an odd prime (3x+1, 3n-1: p = 3; 5x+1: p = 5), the record
R_{k,j} = (q n_k + d) mod p^j is a function of ONLY the last j-1
letters before k, via an explicit window sum, and obeys the O(1)
cocycle recursion R_{k+1} = d + q 2^{-a_k} R_k mod p^j with seed
dependence dying after j steps. Ten-line modular induction;
proved; p-generic across all three drivers.

[[theory/g2_divergence/div/L170_size_forced_concentration/_index|L170_size_forced_concentration/]]: L170 (size-forced concentration): in the L169 record frame, if
0 < q n_k + d < p^j the depth-j record IS the integer q n_k + d;
on any window with values <= B and p^j > qB + d the empirical
record law sits on <= B+1 of the p^{j-1} accessible atoms,
forcing TV distance from Haar >= 1 - (B+1)/p^{j-1}; wedge
corollary with explicit constants for geometrically-bounded
windows. Proved; deliberately p-generic and sign-blind
(transports verbatim to 5x+1 / Z_5).

[[theory/g2_divergence/div/L271_taut_crash_absorption/_index|L271_taut_crash_absorption/]]: L271 (taut-crash absorption / depth-uniform slack floor): exact
crash tables -- odd n with v2(3n+c) = D form one class mod 2^{D+1},
crash images the AP kappa_D + 6Z with kappa_D literally in {1,5},
anti-aligned across signs; absorption at c = +1 under a certified
basin bound V (2^32 and 2^40 machine-certified); contrapositive
slack floor 3n+1 > V*2^D on basin-avoiding orbits; absorption FALSE
at c = -1 for every V >= 5 (witness 7 -> 5), V_- = 3 maximal
among odd bounds. Proved; map: T_c.

[[theory/g2_divergence/div/L278_welded_lp_feasibility_verdict/_index|L278_welded_lp_feasibility_verdict/]]: L278 (E5 verdict on the welded divergence LP family, terminal):
all 28 registered c=+1 occupation LPs over renewal blocks are
FEASIBLE with exact-rational ghost certificates; the surviving
ghost is the constant-itinerary (1,2,0) spiral, priced by nothing
beyond cell-existence floors and the elementary V-floor; the twin
(5,7) control passed row-by-row before any c=+1 read. Death of
the family, recorded plainly, with the successor doors named.
Proved (certificate-checked).

[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325_divclose_equivalence_package/]]: L325 (DIV-CLOSE setup and the equivalence package): divergence
basics (unbounded iff x_k -> inf; distinct values), the mod-3
lemma (at most one odd point of a positive orbit -- necessarily
the first -- divisible by 3), the five-way equivalence for the
reciprocal-sum floor with exact two-sided constants, and the
self-contained DIV-CLOSE form (floor => finitely many W-tame
times, every W). The setup claim of the reciprocal-sum floor
program. Proved; map: T / Syracuse odd points.

[[theory/g2_divergence/div/L326_mod3_sieved_packing_cap/_index|L326_mod3_sieved_packing_cap/]]: L326 (the mod-3 sieved packing cap): on distinct-value positive
orbits ln P_k <= ln(10/9) + 1/3 + (1/9) ln(3k-2) -- the known
log growth rate cut by 1/3 via the mod-3 lemma. Corollaries:
y_p = O(p^{1/9}), banking rate <= (2/5) ln, corridor exponent
8/9, ninth-power peak law M >= 34.7 r^9 - 5 (window form),
doubling price O* >= 6247 on >= 41 windows (vs unsieved 1266),
and the separate cap: 1266 orbit-realizable values >= 41 reach
dividend at most 1.687 < 2. Proved; map: T / Syracuse odd points.

[[theory/g2_divergence/div/L327_occupancy_criterion_capacity/_index|L327_occupancy_criterion_capacity/]]: L327 (occupancy criterion + capacity + the exact residual): the
DIV floor IS the statement "no divergent orbit has non-summable
dyadic occupancy sum V_j/2^j = inf"; any summable-density
occupancy bound closes the floor on its orbit; capacity
V_j <= 2^j/3 + 3 always; and STRUCTURAL LOCALIZATION --
packing/sieve arguments of ANY modulus cap density at a constant
and can NEVER reach summability, so the closer must couple
occupancy across scales. Proved; map: T / Syracuse odd points.

[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index|L329_inblock_dwell_rigidity/]]: L329 (in-block dwell rigidity): inside a dyadic block the letter
of every internal odd step is forced by position (exact dichotomy
at b_j), internal words avoid 11 and 222, and the Terras bijection
pins same-word entries mod 2^{E_min(L)} -- yielding the run-count
law R_j(L) <= W(L-1) max(1, 2^{j+1-E_min(L)}), per-block long-dwell
suppression uniform in j, the hover count cap H_j < 6 2^{(7/25)(j+1)},
and the loud fence: no dwell cap exists at word level. Proved;
map: T / Syracuse odd points.

[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330_entry_crossing_run_ledger/]]: L330 (entry/crossing ledger + run reformulation): the run-mass
identity makes the DIV floor EQUIVALENT to run-mass convergence
sum_runs dwell 2^{-j}; up-entry lemma (entry from below forces
v = 1, bottom-band landing, supply half a block); crossing
calculus (ascents never skip); mod-3 landing parity (half of all
landing/drop pairs impossible); conditional hover kill (any dwell
cap 2^{beta j}, beta < 18/25, closes the hover channel). Proved;
map: T / Syracuse odd points.

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index|L335_circle_pinning_run_count_law/]]: L335 (circle pinning + the subadditive run-count law): the
region-forced continuation map on a dyadic block glues to an
injective orientation-preserving circle map with unique seam
preimage gamma_j, so itinerary complexity is Sturmian-linear
p_j(m) <= m + 1; hence the subadditive run-count law
2^{j-E_min(L)} + L (beats L329(c) for L >= 6), hover counts
linear in j, suppression sharpened to ~2^{-3L/2}, and the
hover-kill criterion widened to any beta < 1. Proved; map: T /
Syracuse odd points.

[[theory/g2_divergence/div/L338_two_sided_cylinder_calculus/_index|L338_two_sided_cylinder_calculus/]]: L338 (two-sided cylinder calculus at critical scale): Theorem F
least-realizer bound for the Terras map (2^{5^s oddCount} <=
(x+1)^{M s}, M s = (8^{s+1}-5^{s+1})/3); the corrected unique-rep
hover threshold L**(j) ~ log_3(2) j via the in-run return-gap pin
2^{E+1} > 3^{L-1}, sharpening L335's run-count law by E_dyn
substitution (strict at L in {8,10} and all L >= 12); Lemma R:
8(m+1)3^m <= 2^j forces dwell >= m+1 in B_j, so max dwell >=
~0.63 j. Proved; maps: Terras / Syracuse odd points.

[[theory/g2_divergence/div/L341_spray_window_census/_index|L341_spray_window_census/]]: L341 (the (S)-spray window-census theorems): first-return
excursion windows below B_j are pinned (2^{E+1} > 3^g), word-rigid
(same word => exits congruent mod 2^E, per-word count
<= 2^max(j-E,0) + 1), and censused (Theorem T3); cheap windows
have E confined to three values; the mid band closes at the
summable cap shape (T3a); dip dichotomy (Lemma F) and assembly
(R3, reading carried by the corset-pivot claims) complete the
census. Adopted row of record; census core re-verified in-tree.
Map: T.

[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343_dwell_cap_theorem/]]: L343 (dwell-cap theorem + (H) closure): dwell_j(x) <= 2 L*(j) - 1
for every odd x in B_j, or the run is eventually periodic -- by
suffix composition against the run-count law. On distinct-values
orbits: per-run dwell O(j), hover ledger <= L*(j)^2, the
hover-kill criterion fires (K1 < 15, K2 < 9), the (H) residual of
the DIV face closes, spray (S) the sole remaining residual. Plus
the sign-blindness mechanism kill for spectral dwell certificates.
Proved; map: T / Syracuse odd points.

[[theory/g2_divergence/div/L348_run_count_law_kernel/_index|L348_run_count_law_kernel/]]: L348 (run-count law, kernel form): on every window [P, 2P) with
P >= 4, the dwell >= L stratum of odd Syracuse points is covered
by <= L(floor(2P/3^{L-1}) + 1) points, with exactly-linear cap
<= L once 3^{L-1} > 2P (dyadic threshold ~0.6309 j, suppression
ratio 3). The itinerary complexity bound p(m) <= m+1 is proved by
a discrete Sturmian argument in integers only -- eliminating the
circle-pinning machinery L335(b) from the law. Proved; map:
Syracuse odd points.

[[theory/g2_divergence/div/L413_twin_dwell_cap/_index|L413_twin_dwell_cap/]]: L413 (the twin dwell cap at full L343 strength): for the 3n-1
map, dwell-_j(x) <= 2 L*(j) - 1 for every odd x in B_j and every
j >= 2, or the run is eventually periodic (inhabited {5, 7} at
j = 2) -- the SAME constant as the plus map. The refuted
injectivity transposition is replaced by the chain-avoidance
lemma: the backward chain of the twin cut avoids the width-1/4
fold window through law depth (exact integers to j = 4499, all
j >= 95 via L328). Proved; map: 3n-1 twin of T.

[[theory/g2_divergence/div/L533_corset_pivot_partial_floor/_index|L533_corset_pivot_partial_floor/]]: L533 (corset-pivot partial floor): every fixed positive-slope
mid-dwell band has finite total run mass; the three-channel corset
pivot then recovers the in-tree entry-count floor criterion, its
hover leg discharged by the dwell cap. Map: T / Syracuse odd
points.

[[theory/g2_divergence/div/L534_corset_pivot_enemy_form/_index|L534_corset_pivot_enemy_form/]]: L534 (corset-pivot enemy form): on the DIV face -- infinite run
mass, the hover channel closed unconditionally by the dwell cap --
the actual short-channel mass diverges below every fixed positive
slope, hence log-weighted entry-count divergence; a
two-polynomial-factor entry cap closes the residue. Map: T /
Syracuse odd points.

[[theory/g2_divergence/div/L535_chain_pin_weld/_index|L535_chain_pin_weld/]]: L535 (the chain-pin weld): the D1--D5 package, return-gap pin,
and sharing constant assemble a channel-exhaustive accounting
reducing kill(S) to the corridor middle band and far band.
Author-recorded, quoted from its door page. Map: T / Syracuse odd
points.

[[theory/g2_divergence/div/L536_corridor_entrance_band_package/_index|L536_corridor_entrance_band_package/]]: L536 (the corridor entrance-band package): tilt survival, the
per-letter ceiling, n=1200 cocycle brackets, uniform confinement,
entrance-band closure, and Lemma ST's dwell charge.
Open; quoted from its door page (clause (vi) only names L565's
charge), with no proof in this tree. Map: T / Syracuse odd points.

[[theory/g2_divergence/div/L537_corridor_middle_band_wedge_kill/_index|L537_corridor_middle_band_wedge_kill/]]: L537 (the corridor middle-band wedge kill): lifetime corridor
down-window counts are at most 2^j/j^4 from j=2311 onward, with
analytic exponent 0.94996j+O(log j), leaving only the far band.
Open; quoted from its door page; L565 names it as a financing
leg. Map: T / Syracuse odd points.

[[theory/g2_divergence/div/L538_far_band_window_cap/_index|L538_far_band_window_cap/]]: L538 (the far-band window cap): exact finite-range and
corroborating j^4 caps beyond the recorded radius r(j)+1, with
analytic exponent about 0.9502j. Open; author-recorded, quoted
from its door page and L565's superseded statement. Map: T /
Syracuse odd points.

[[theory/g2_divergence/div/L546_gap_forced_cheapness_floor/_index|L546_gap_forced_cheapness_floor/]]: L546 (gap-forced cheapness floor): the excess of a returned
Syracuse down-window is exactly the endpoint ratio times the
accumulated +1-tax, so an expensive window has gap beyond an
exact carry-capacity threshold and run mass above 3 ln 2; all
gaps below the certified four-decimal floor are cheap. Map: T /
odd-point Syracuse convention.

[[theory/g2_divergence/div/L547_logarithmic_corset/_index|L547_logarithmic_corset/]]: L547 (the logarithmic corset): the mid-dwell band survives a cutoff
as low as c log2 j for every c > 2/3, so the reciprocal-sum floor
needs only LOG-weighted entry counts -- a factor j/log2 j sharper
than the linear-weighted criterion. Map: T / Syracuse odd points.

[[theory/g2_divergence/div/L581_supercritical_count_escape/_index|L581_supercritical_count_escape/]]: L581 (supercritical count escape): on every divergent positive
T-orbit whose tail is cofinally W-tame, the supercritical count
nu -- and with it the strict supercritical mass S -- escapes to
infinity along the (W+1)-tame times. Clause (ii) of the
windowed_minimum_bound door bar, carried by proof; divergence
consumed exactly once, through L326(iii). The DIV-face kill
reduces to the H2 cap (clause iii) alone. Map: T, tail-window
coordinates.

[[theory/g2_divergence/div/L582_finite_word_convergent_completion/_index|L582_finite_word_convergent_completion/]]: L582 (finite-word convergent completion): every finite nonzero
parity word has an honest positive-integer completion to a power
of two -- the realizer is exact, (2^E - c_u)/3^O with E solving a
primitive-root congruence -- so every finite pd/reset/tame
transcript occurs on convergent orbits. Upgrades the
forced_window_reduction route's 19/19 realizability probe to an
all-words theorem; the brick under the transport-depletion
verdict. Map: T, shortcut clock.

[[theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/_index|L647_anchor_coordinate_boundedness_equivalence/]]: L647 (anchor-coordinate boundedness equivalence): the moved-corner kill
{Div and NT and H2 and convergent ledger} = empty is EQUIVALENT to the
computable word law "no corner word keeps the anchor coordinate Phi_j
bounded along a subsequence": Phi_j <= B infinitely often stabilizes the
cylinder-minimum ladder to one positive realizer, which NT drives
divergent; conversely B1 pins Phi_j on every realized divergent orbit.
Proved; tier 0: graded acceptance out of force while L683 and L115
read 0.

[[theory/g2_divergence/div/L651_ks_ledger_power_saving/_index|L651_ks_ledger_power_saving/]]: L651 (KS-ledger power saving): on every divergent positive
T-orbit the level-resolved run ledger is absolutely bounded --
sum_{j>=2} j R_j 2^{-j} < 343000000 -- with every fixed
polynomial moment finite. Run injection by maximality (L329),
distinct values (L325(a)), and the per-window census over L683's
dossier at the conservative source-scope exponent. Only the
ledger: no L528 consequence, no divergent orbit asserted. Fresh
whole-row verification owed before any promotion. Map: T.

***

The div family carries the direct DIV-close program: exact crash tables with
certified basin absorption (and its falsified negative mirror), the
reciprocal-sum floor ladder, and the run-count laws that constrain a divergent
orbit. In the run-count approach, the hover residual is closed on
distinct-values orbits by the dwell-cap theorem
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]] (per-run dwell <= 2
L*(j) - 1, firing
[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index|L335]]'s hover-kill
criterion). The spray count -- log-weighted entry-count convergence -- is
studied at the
[[research/g2_divergence/div/divclose_equivalence_package_l325/doors/spray_chain_pinning/_index|spray_chain_pinning]]
door. It is no longer an obstruction to obtaining the reciprocal-sum floor:
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683]] supplies that floor
at tier 0, kernel-checked and author-recorded, and
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]](e),
at tier 1 on its filed record, gives the finite-tame-set consequence NT. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/_index|post-floor residual]]
records their composition: PF-H2-minus remains open and is equivalent to
L528. The floor and NT alone do not exclude every divergent orbit.
