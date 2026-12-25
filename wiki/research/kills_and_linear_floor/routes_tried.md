---
name: research/kills_and_linear_floor/routes_tried
title: Routes tried on the linear floor and on the three kills, and where each stopped
desc: |
  One paragraph per recorded route on the linear floor and L526-L529:
  idea, proved claims (multi-gap, cones, dual-spectral H1, plateaus,
  determinants, Hankel/Dubickas, Matveev/Pade headroom, 57/40 transport,
  universal circuit dominance, L8138, all-moduli UAC/LP/sinks/Dirichlet,
  and ceilings), dead-end kill-gates, and stopping points. Forty routes in
  five groups, with recurring failure modes. Reports and derives nothing.
tags: []
sources: []
created: 2026-12-04T03:05:49Z
updated: 2026-12-24T10:51:36Z
---

# Routes tried on the linear floor and on the three kills, and where each stopped

[[research/kills_and_linear_floor/_index|..]]

***

**This page lists the routes that the corpus records on the linear
floor and on the three kills, with the reason each stopped, so that
none is tried again in the same form. It derives nothing, and no
route below moved a target.** The targets and their notation are on
[[research/kills_and_linear_floor/targets|the page of targets]], and
the objects that close whole classes of arguments on
[[research/kills_and_linear_floor/barriers|the page of barriers]].

**Words.** A route is **closed** when a statement on file, proved or
reported, shows that every argument of a stated class fails; the
paragraph names the class. It is **stopped** when the attempts ended
at a missing estimate and nothing on file shows that the estimate is
false. A stopped route is a tentative judgment, not an obstruction.

**Standing.** A statement with a claim id is proved at the tier
named. Everything else is a report on the research page that the
paragraph links, which says what stands behind it: a second reader's
judgment, or nobody's. A standing given below is that page's own. A
second reader is a reader who did not write the text; no record of
those readings is filed, and none is a review. No report has a tier,
and a report must be derived or reviewed before it is used.

## The linear floor

### 1. Approximants at two orders on one grid

**Idea.** Put the positions of the even steps of a window on a grid
of stride d. The identity of the orbit then reads
`Z + S((2/3)^d) in 2^(dm) Z_(2)`, with Z a positive integer multiple
of `n + 1` and S a polynomial with small nonnegative integer
coefficients, and two approximants of complementary degrees exclude
it.
**On file.**
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534 (tier 0): more than `(log2 N)/100` even steps among the first N, when `N >= 2^1000` and `N >= 5 (1 + b(n))`, and the squared logarithm on every orbit]].
[[theory/g2_divergence/L13543_signed_two_order_walk_floor/_index|L13543 (tier 0)]]
and
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555 (tier 0) carry it to signed coefficients, to walks that may subtract one, to words that are products of powers of words, and to positive rationals by the size of numerator plus denominator]].
[[theory/g0_cycles/L13557_cycle_even_steps_outside_longest_gap/_index|Clause (a) of L13557 (tier 0) gives the grid one point for each gap: more than `(log2 N)/100` gaps, or more than `2.25 * 10^(-7) N 2^(-20 rho)` even steps, with rho the number of gaps]];
its clause (c) bounds from below the even elements of a cycle outside
its longest gap.
[[theory/g2_divergence/L13564_terminal_gap_even_step_floor/_index|L13564 (tier 0) leaves the last gap out of the count, and treats one long gap that ends at least a quarter of the way in]].
[[theory/g2_divergence/L13580_v2_subexponential_gap_floor/_index|L13580]],
[[theory/g2_divergence/L13581_v2_cycle_full_period_gap_floor/_index|L13581]],
and
[[theory/g2_divergence/L13582_rational_long_gap_floors_and_rf_c0_witness/_index|L13582 (tier 0)]]
extend `(GF+)` to subexponential real values and full-period `(V2)`
rational cycles and lift `L13557 (a)` and `L13564 (a)` to positive
rationals.
[[theory/g2_divergence/L13599_elementary_multi_gap_even_step_floor/_index|L13599]],
[[theory/g2_divergence/L13600_complete_bivariate_mg1_and_hybrid_bisection/_index|L13600]],
and
[[theory/g2_divergence/L13601_multi_gap_octave_cascade_and_trivariate_obstructions/_index|L13601 (tier 0)]]
prove elementary `k`-dependent `(MG_k(C_k))`, fixed-entrance-10
bivariate `(MG_1)` (`N >= 2^(2^80)`), hybrid bisection
(`C_2^hyb = 45`, `C_3^hyb = 79`), the multi-gap octave cascade, and
the exact trivariate `(MG_2)` double-resonance resultant criterion
and `15`-dimensional Kronecker-defect kernel.
**Closed for simultaneous grids, all-good-octaves counting, and
gridless degree-1 Padé; stopped beyond.**
[[theory/g2_divergence/L13616_squared_log_multioctave_grid_pade_obstructions/_index|L13616 (tier 0)]]
proves three sharp obstructions to passing `Theta((log_2 t)^2)` by
all-good-octaves counting, simultaneous Dirichlet grids, or gridless
`d = 1` Padé (`(3X - 2)` kernel flooding plus `q_0 = 2` double
resonance and local rational twins). By `L13555`, the one-grid floor
uses neither the sign of the correction nor that the start is an
integer, which the page of barriers shows a floor above `1/3` and
`c_0` must use.

### 2. A second grid for the even counts, and the cone clause

**Idea.** Group the even steps by gaps. A gap with j even steps
before it has a coefficient near `2^j`; a second grid, of stride
`d'`, writes it as a small multiple of a power of `2^(d')`. The
identity becomes a congruence for a polynomial in two variables whose
second exponents increase strictly.
**On file.**
[[research/g2_divergence/growth_ceiling_l984/cone_clause|The page on the cone clause states the exclusion that would be needed, with a height h for the size of the integer Z]].
Its reports:

- *the transfer:* the clause at a height h would give the gap floor
  at every entrance `C > 1/h`, so a height above `1/10` would give
  the entrance 10. A second reader of the write-up found that it
  stands;
- *without the order of the second exponents the clause is false at
  every height.* A second reader found that it stands and ran the
  construction with exact integers;
- *above the height `1/(1 + alpha) = 0.3868...` the clause is false,*
  by a family with one column. The family is from a second reader;
  it is filed there as a report and not as a claim;
- *a lemma on the columns of a candidate,* confirmed by a second
  reader's own proof, and three reports on ways of proving the clause
  that give nothing: integer pairs with a constant or bounded-degree
  determinant, fifteen lattice points against pairs of complementary
  degrees, and grouped ends of gaps in an inequality of Evertse for
  sums with no vanishing subsum.

[[research/g2_divergence/growth_ceiling_l984/cone_clause_repeated_columns|A page beside it reports the clause for one kind of candidate, at every height up to `1/8`]]:
for `w <= 1/10`, a candidate whose columns repeat one sum, moved by a
fixed step in both exponents, has `log2 Z > d M/8`. A positive
rational Z below 3 meets every condition but that Z is an integer. A
second reader judged that the statements stand after one repair.
[[research/g2_divergence/growth_ceiling_l984/reported_obstructions|The page of reported obstructions has four reports on a second grid, and states two exclusions of this kind; the second is the cone clause at a height just above `1/10`]].
[[research/g2_divergence/growth_ceiling_l984/cone_clause|The page on the clause reports that a statement on rows, posed as a step toward the clause at one pair `(w, h)`, is the clause in other words: every candidate has a row of every allowed order, so the statement is no step toward it; a second reader judged the equivalence and repaired two steps]].
Six proved tier-0 claims establish the cone clause across broad
structured and aperiodic families:
[[theory/g2_divergence/L13602_sharp_repeated_column_and_block_cone_clause/_index|L13602]],
[[theory/g2_divergence/L13603_local_carry_restart_piecewise_periodic_cone_clause/_index|L13603]],
[[theory/g2_divergence/L13604_carry_ratio_independence_and_telescoped_cone_identity/_index|L13604]],
[[theory/g2_divergence/L13606_aperiodic_automatic_two_block_cone_clause/_index|L13606]],
[[theory/g2_divergence/L13614_overlap_repeated_block_cone_clause/_index|L13614]],
and
[[theory/g2_divergence/L13615_sturmian_kbonacci_baum_sweet_cone_clause/_index|L13615]]
(slashing repeated blocks to `r >= 4` and overlap `r = 3` via
term-level local carry-restart, proving piecewise-periodic floors at
every density including `c_0`, proving carry-ratio independence and
that `Z in Z` integrality is mandatory, and establishing linear height
floors across rank-1 automatic, all characteristic and general
Sturmian, `k`-bonacci, and Baum–Sweet words).
**Stopped.** For unrestricted non-stammering candidates at heights up
to `1/(1 + alpha)` the corpus still has no proof and no refutation of
the clause. The page on the clause records a remark, from a reader's
summary that no second reader has read: the clause is sufficient for
the gap floor and is not known to be necessary. It also says that
solutions of the congruence at small sizes do not test the clause.
Fixed-entrance `(MG_2)` and windows with two or more long gaps remain
open.
[[research/g2_divergence/growth_ceiling_l984/junction_tests_and_meeting_histories|Two ways to it are reported closed, each on one family of words and in the form that a second reader judged: polynomial tests that are small on every start below the entrance that follows a prefix of the word; and, on words with k long gaps and many short ones, small rows at a cut inside a long gap, which are 0 at one integer below the entrance, for that family and those cuts only]];
entry 3 of the page of open statements has the rest.

### 3. Rows and certificates on one word at one cut

**Idea.** For a word with few even letters, build from the word alone
a short integer row, an affine form, a polynomial, a pair of
approximants or a determinant that is divisible by a high power of 2
on the class of the word and is not zero at any small follower.
**On file.**
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/certificate_barriers|The page of barriers for certificates records places where such certificates give nothing, in twelve numbered statements]]:
determinants on named grids whose margin is negative, words that a
rational of small height follows, polynomials of higher degree, which
gain at most two bits a degree over affine forms, and others. Four
pages beside it hold reports:
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/reported_grid_recodings|two on recodings of the even positions on a bounded number of grids, which a second reader judged]],
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/reported_row_limits|three on the rows of a word, one of them a lower bound for the coefficients of denominators chosen term by term with one common value, which a second reader judged to stand in its full form and whose short form is refuted there]],
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/reported_determinants_ramps_free_tapes|reports on determinants of windows whose hops increase, on least starts of ramps and on block words with two free tapes]],
and
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/one_sided_and_nonnegative_rows|two on rows with a one-sided ratio and on rows with nonnegative coefficients, which a second reader judged, the second after a repair]].
[[research/spine_potential/g1_tower_kill_l527/kernel_rows_concordance|A concordance indexes the three places where the frame of short kernel rows is on file, with the open statements those pages name]].
[[theory/g2_divergence/L13540_neighbouring_row_repair_criterion/_index|L13540 (tier 0) reduces the empty count (EC) to an open bound on the quotients of one root descent, on a pair of rows that it supplies from the word; by its clause (a), on a small follower n every row has `P(x) = -Z Q(x)` with one Z]].
[[theory/g1_tower/L13546_sparse_gap_plateau_floor/_index|L13546 (tier 0)]]
and
[[theory/g1_tower/L13551_two_band_plateau_floor/_index|L13551 (tier 0) bound from below, by `2^(dM/25)`, the integers that enter M blocks whose counts stay near a line]].
[[theory/g1_tower/L13560_word_follower_elementary_floors/_index|L13560 (tier 0) has the lattice of the pairs of a word and the elementary floors for rational followers]].
**Closed** as a class by the report "One window has one invariant",
which the page of barriers cites: a row that stays nonzero on a set
of consecutive small integers exists exactly when the set holds no
follower, so the existence of such a row is the floor, word by word.
A row with small coefficients is a stronger demand, which that report
leaves undecided.

### 4. Counting the starts

**Idea.** Count the starts below `2^h` that have few even steps, or
many odd steps, among their first `D h`. A count that is zero at a
clock past the bit length is (EC); a count that tends to 0 gives more
by the criteria below.
**On file.**
[[theory/g2_divergence/L13536_few_even_steps_counts_and_fibers/_index|L13536 (tier 0) counts the starts with few even steps on any set of `2^h` consecutive integers, and the integers that reach one endpoint]].
[[theory/g2_divergence/L13538_odd_count_horizon_criterion/_index|L13538 (tier 0)]]
and
[[theory/g2_divergence/L13524_finite_horizon_criterion/_index|L13524 (tier 0) say what a count at a horizon would give: that every positive orbit reaches 1. Clauses (a) and (b) of L13524 are conditional on a preprint that its statement names]].
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523 (tier 0) reduces a slope between odd steps and runs, which gives L527, to a power saving for one count of starts]],
and
[[theory/spine_potential/L13529_core_above_floor_slope/_index|L13529 (tier 0) to an exponent below `21/64` for the starts of h bits with a long core above the half floor, on two claims that its statement names]];
[[theory/spine_potential/L15000_depth_count_threshold_one_half/_index|L15000 (tier 0) asks only for an exponent below `1/2` for the same starts, on the predecessor count of L13795 (tier 0)]].
[[theory/spine_potential/L13537_guarded_count_horizon_171/_index|L13537 (tier 0) has the exponent `48223/50000` for the count of the starts that stay above the half floor for `16 H` odd terms]].
[[research/g1_tower/power_saving_count_l13523/_index|The page on the power saving]],
[[research/g1_tower/starts_above_floor_l13528/_index|the page on the starts above a floor]]
and
[[research/g1_tower/mixed_mass_past_bit_length/_index|the page on the mixed mass]]
hold the route.
[[research/g2_divergence/growth_ceiling_l984/counting_methods|The page on counting methods reports a count at the clock `7h`: at most `(2^136 (s + 1)^2)^s` starts below `2^h` have s even steps among their first `7h`, whatever h is; a second reader judged that it stands, and it gives no bound `C^s` with a fixed base]].
[[research/g2_divergence/growth_ceiling_l984/sparse_tilt_cut_forms_and_smaller_starts|A page of three reports on tools has, in a statement that a second reader judged to stand, the law of the endpoint of a random word when even steps have the probability `1/64`: no residue modulo `3^n` has a large mass, and the law is far from uniform within the classes modulo `3^(n/2)`]].
No bound for an atom excludes a word.
**Closed** for bounds that treat every interval alike and for sharper
Terras typical-descent or predecessor-clock constants: by clause (c)
of L13538 no bound that holds on every set of `2^h` consecutive
positive integers has a loss as small as the criterion needs, the
page on the mixed mass has the two limits of such arguments from the
start `-1` and from starts that merge, and
[[research/g1_tower/power_saving_count_l13523/terras_horizon_phase_transition|the page on Terras-horizon phase transitions]]
diagnoses `d = 3/ln(4/3) = 10.428178...` in `L13524` (confirmed by
exact `3x - 1` cycle hitting above `67%`) and the pole
`L = kappa A / 2` and corner `(2, kappa)` in `L13523` as exact phase
transitions separating typical descent from full Collatz and `(LF)`.
**Stopped** for a bound that uses that the interval is the first one:
none is proved at the horizon 2 or beyond.

### 5. Counts with a geometric saving

**Idea.** Bound by `K^q lambda^t`, with `q = 1 + b(n) + E_t(n)`, a
count attached to the orbit of n.
**On file.**
[[theory/g2_divergence/L13565_subset_sum_multiplicity_form_of_linear_floor/_index|L13565 (tier 0): the multiplicity of the subset sums is at most `lambda^N C^(E_N(n))` with `lambda < 4/3` exactly when (LF) holds]].
**Closed** as a route:
[[research/g2_divergence/growth_ceiling_l984/equivalent_forms|the page of equivalent forms reports that every such bound with a factor `K^q` is equivalent to (LF), and that (LF) gives it for a reason that uses nothing about the count]].
No second reader has read that argument. Clause (c) of L13565 is not
of that kind.

### 6. A finite game, Fourier decay at the integers, one ratio

**Idea.** Replace the orbit by a game on the integers with free moves
`x -> 27x/8` and paid moves, and bound the largest state `M_k`
reached with k paid moves; or bound the transform of one self-similar
measure at the integers; or show that `m (2/3)^j` is far from the
integers for `c ln m` indices j.
**On file.**
[[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|L13506]],
[[theory/g2_divergence/L13515_game_bound_digit_forms/_index|L13515]],
[[theory/g2_divergence/L13516_one_ratio_digit_hypothesis/_index|L13516]]
and
[[theory/g2_divergence/L13545_path_cost_negative_base_weight/_index|L13545 (all tier 0) state the bound, the hypothesis on one ratio and their forms]].
[[theory/g2_divergence/L13512_uniform_seed_even_step_floor/_index|L13512 (tier 0) proves `ln(2 + M_k) <= B e^(a k)` for every `a > 0`, and the floor `A ln t` for every A, with constants that are not effective]].
[[research/g2_divergence/growth_ceiling_l984/finite_game_and_transform|The page on the game has what is proved toward the estimate and four limits of the route]].
[[research/g2_divergence/growth_ceiling_l984/reported_obstructions|The page of reported obstructions has three reports]]:
the growth between two congruent ends of an orbit cannot be charged
to the game; no estimate holds for the transform on a first stretch
of its phases; and four statements, which a second reader found to
stand, on phase scores invariant under the move from `2m` to `3m`.
The card of L13545 reports one more form of the hard step, an
inequality `p(4r) >= 2 p(r)` for the least cost of a path to a
multiple of `6^r`; a second reader judged that the implication from
it stands, and the inequality is not proved.
[[research/g2_divergence/growth_ceiling_l984/orbit_rank_readers_and_path_costs|A page reports that this cost is not superadditive, since `p(10) = 14 < 2 p(5)`, and that this leaves the inequality where it was; a second reader judged that the statement stands]].
[[research/g2_divergence/growth_ceiling_l984/one_ratio_numerals|A page has three reports on the numerals in base `-3/2` of L13545, each judged by a second reader: a multiple of `6^R` with a cofactor below about `2^(A R)`, `A = log 3/log(3/2)`, has no cut into two integer numerals, on the Subspace theorem; a residue of a root has at most one lift whose two or more consecutive squares share an empty interval, after a repair; and two such intervals can lie `O(log b)` occupied columns apart. None gives the hypothesis on one ratio]].
**Stopped.** The page on the game: the route replaces the hard step
and does not shorten it. The estimate bounds every walk of the game,
of which the orbits are a thin set, and what is proved is
`ln ln M_k = o(k)`.

### 7. Ranks and certificates read by a machine of fixed size

**Idea.** A function of `y = n + 1`, read from its binary digits by a
fixed automaton or a fixed pair of matrices, that falls by 1 at every
odd step and rises by a bounded amount at every even step; or a
termination certificate for the rewriting system of the map.
**On file.** The claims listed under "Readers of fixed size" on the
page of barriers, and four reports on ranks on
[[research/g2_divergence/growth_ceiling_l984/reported_obstructions|the page of reported obstructions]].
For its report on unitary products, that page gives the lemma behind
the third stage in a second reader's form, with the projection onto
the vectors that both matrices fix; the lemma as first stated is
false, and alone it gives neither statement of the report.
[[research/g2_divergence/growth_ceiling_l984/deletion_scores_and_digit_sums|A page has four reports on scores read from the digits with no machine of fixed size, by deleted digits and by binary digit sums]];
the page of barriers has them under the same heading.
[[research/g2_divergence/growth_ceiling_l984/orbit_rank_readers_and_path_costs|A page has two reports that a second reader judged to stand. A score read from the orbit itself, the largest `t - 49 E_t(n)` within `32 b(n)` steps, is not proved to be a rank, and a matrix reader of the digits that fits it needs a dimension of the order of `b(n)`. And no rank is a real matrix reader of the digits of `n + 1` whose least dimension is at most four; nothing is claimed in dimension five or more]].
[[theory/models_computation/guarded_mod8/L13508_two_block_first_stage_obstruction/_index|L13508 (tier 0) is a statement of the same kind for the two-block systems: no affine interpretation over the naturals or the arctic semiring that is weak on the rules is strict on a block rule]].
**Closed** class by class. The page of reported obstructions names
what stays outside: a rank that compares in another way, a reader
whose matrix products are unbounded on one side of its window, a
recoding whose memory grows, and others.

### 8. Weights on the starts

**Idea.** Weight every start by `4^(-E_j(n))/(n + 1)^2` and show that
the total mass decays exponentially, through the share of one residue
class modulo 3 or through a contracting certificate on cells.
**On file.**
[[research/g2_divergence/growth_ceiling_l984/class_proportion_criteria|The page on the class of `n + 1` modulo 3 proves that the decay is (LF), and that constraints on the masses of cells of shell and residue give no rate]].
[[research/g2_divergence/growth_ceiling_l984/reported_obstructions|The page of reported obstructions has five reports on weights]]:
cells with a counter, bounds by automaton weights, tests that carry
powers of `n + 1`, stationary laws of the limiting step at the share
`5/12`, two of them with a binary coordinate that is not a positive
integer, in three statements given as a second reader repaired them,
and a comparison of a start with the starts that reach its end point.
The last: every n with `E_t(n) <= t/100` outweighs, by a
factor `2^(t/50 - 1)`, all the starts that are at its end point after
at most `15t/16` steps. A second reader judged that it stands.
[[research/g2_divergence/growth_ceiling_l984/transfer_factor_and_merge_shares|A page has two reports beside the statement on cells: one weight read from cells has the transfer inequality of K steps only with a factor above `(3/2)^(K (beta - alpha))`, and the masses at the two parents of a merge differ by factors `2^(d/3)` either way at equal residues]];
[[research/g2_divergence/growth_ceiling_l984/cell_tests_free_walks_and_forced_orbit|a page has two on the tests that carry powers of `n + 1`: a partition into cells of four or five integers on which every walk of odd steps and of moves to a smaller member of a cell ends, and that a system of such tests forces one orbit that never reaches 1. A second reader judged that each of the four stands]].
**Closed** as a route: the page on the class calls the share of a
class the floor under another name, and a proof that compares a start
that has few even steps with the starts that reach its end point is
closed by the last report.

### 9. An assignment of marks to binary digits

[[research/g2_divergence/growth_ceiling_l984/mark_assignment|The page on marks records the route as closed]].
Each height of a band of even counts marks one binary prefix of n,
and an integer with few even steps would carry more marks than
digits. The assignment at a density is equivalent to the floor at
that density, and the one statement of the route that is not the
floor, on the marks below the top digit, is false: an integer of 60
bits has ten marks on nine digits.

### 10. A charge on the late binary digits

**Idea.** Sum, over the odd steps, the changes of each late binary
digit of `2^t (T^t(n) + 1)` under multiplication by 81, and bound the
sum from above.
**On file.**
[[research/g2_divergence/growth_ceiling_l984/reported_obstructions|A report on the page of reported obstructions]]:
a lower bound for the sum on every positive integer start, so that an
upper bound would give (LF); and on positive rationals with odd
denominator the quantity is unbounded, by a witness that changes with
the clock. The statement was read there in a second reader's wording.
**Stopped.** Nothing is shown for integers in either direction.

### 11. A least violation that is edited to a smaller one

**Idea.** Take the least pair `(n, t)` with
`t > K (1 + b(n) + E_t(n))` and edit its word to get a smaller one.
**On file.**
[[theory/g2_divergence/L13567_least_violation_suffix_and_matched_orbits/_index|Clauses (a) and (b) of L13567 (tier 0) describe the least violation, if there is one]].
[[research/g2_divergence/growth_ceiling_l984/gap_counts|The page on lower bounds for the number of gaps reports that the start n of a least violation, for every `K >= 1`, is odd with 3 not dividing `n + 1`, which a second reader judged to stand; a bound for that start is among its four statements without a proof file]].
**Closed** as a reduction:
[[research/g2_divergence/growth_ceiling_l984/equivalent_forms|the page of equivalent forms reports that a statement which gives every least violation a start that does at least as well holds exactly when no violation exists]].
What is proved about a least violation is about an object that exists
only if the floor fails at that rate. That page recomputed the least
violation for `K = 2`, which is `(n, t) = (27, 29)`, and no such start
exists there.

### 12. Two positive histories that meet

**Idea.** Compare an orbit with a second positive start that reaches
one of its terms, with fewer even steps or a larger multiplier.
Another form pairs the starts n and `n + d` and asks that almost all
pairs below `2^h` share a value within about `21 h` steps.
**On file.**
[[theory/g2_divergence/L13567_least_violation_suffix_and_matched_orbits/_index|Clauses (c) and (d) of L13567 (tier 0): two orbits that never meet at equal times and whose even counts stay within one are far apart, their weighted difference exceeding `2^(N/4)` when `N >= 1024 (1 + b(n) + E_N(n))`]].
[[theory/g2_divergence/L4858_original_coalescent_descent/_index|L4858 (tier 0): for an odd x whose word begins `1^r 0 0`, the integer `(x - 1)/2` joins the orbit of x one step earlier]].
[[theory/models_computation/sparse_transport/L5152_mixed_prime_merger_delay/_index|L5152 (tier 0): there is no universal radius within which an integer coalesces with a smaller one]].
[[research/g2_divergence/growth_ceiling_l984/gap_counts|The page on lower bounds for the number of gaps reports three forms of a rejoining inequality]]:
for a start m that reaches a term of the orbit of n with the same
number of odd steps and D fewer even steps,
`2^D (m + 1) <= n + 1` holds under a condition on a sum over the even
steps of n, `2^D (m + 1) <= 2^r (n + 1)` always, with r the number of
gaps, and the first form fails with no condition, at
`(n, m) = (5, 1)` among others. A second reader confirmed this by a
proof of its own.
[[research/g2_divergence/growth_ceiling_l984/gap_counts|The same page reports that the starts 1 and 2 meet the hypotheses of the first part of clause (d) at every N, with a weighted difference of `-1` or `-3`: its second part needs the hypothesis on N, and no constant below 2 serves in the place of 1024; a second reader judged that it stands]].
[[research/g2_divergence/growth_ceiling_l984/junction_tests_and_meeting_histories|A page has six more comparisons of two positive histories that reach one value, among them the exact difference of the two starts and what a history that saves two terms or more, if there is one, must lose in height; a second reader judged that they stand after a repair of two hypotheses]].
[[research/g2_divergence/growth_ceiling_l984/sparse_tilt_cut_forms_and_smaller_starts|A page reports, in a statement that a second reader judged to stand, that a descent with a fixed number of even steps is closed for values without a bound]]:
for every L and every positive multiple r of `2 * 3^(2L)`, no
positive integer below `2^r - 1` reaches a term of its first run of
odd steps with at most L even steps.
[[research/g1_tower/shifted_pairs_meeting/_index|The page on shifted pairs has the paired form]]:
its first step, tested on the map with `3x - 1`, is false there as far
as the sample goes, so a proof of it must use the sign; and for a
share of the pairs it is the statement that both starts reach 1.
**Stopped.** No step of the paired form is proved. The forms in
which a meeting is asked of every divergent orbit are L528 and L529
again; see "The kills in other words" on the page of targets.

### 13. The methods for multiplication by 3/2

**Idea.** Carry over the arguments on the fractional parts of
`xi (3/2)^n`.
**Stopped.**
[[research/g2_divergence/growth_ceiling_l984/approximation_methods|The page on approximation methods has the post-mortem: the real shadow of the 2-adic series has no confinement of fractional parts to import from Mahler's problem]].
In the other direction,
[[theory/g2_divergence/L10297_bounded_run_block_z_reductions/_index|L10297 (tier 0) records that L528 would exclude three block families, and with them Z-numbers at two bases; it proves no implication to the base `3/2`]].
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/z_number_bridge|A page reports one route from L528 to the base `3/2` and where it stops]]:
its first lemma, with a bounded wait, is equivalent to the
nonexistence of Z-numbers itself. No second reader has read those
arguments.
A scan of an outside Lean library, made on 2026-12-06, found nothing
there that answers the reason this route stopped: by one reading of its
files on numeration in base `3/2`, which was not checked against the
Lean text, the nearest statement is a recurrence for the digits with the
limit `3/2` of the ratio of consecutive values, which bounds no
fractional part of `xi (3/2)^n`
([[../library/paperlib_2026_formalized_papers_lean_library/_index|the library's card says what was read]]).

### 14. Words with arithmetic structure: ramps

**Idea.** For a word whose run lengths follow a rule, the 2-adic
start is a value of a q-series, and an approximant with precision
above `log2 3` times its height shows that it is irrational.
**On file.** Arithmetic ramps
([[theory/g1_tower/L3964_rectangular_single_component_certificates/_index|L3964]],
[[theory/g1_tower/L3432_affine_depth_bank_irrationality/_index|L3432]],
[[theory/g1_tower/L10444_arithmetic_ramp_source_height/_index|L10444]]),
alternating and periodic phases
([[theory/g1_tower/L13539_alternating_ramp_exclusion/_index|L13539]],
[[theory/g1_tower/L13541_periodic_phase_ramp_exclusion/_index|L13541]]),
and a floor `2^(s^(3/2)/40)` for the integers that follow a segment of
any ramp `4j + 5 + w_j`
([[theory/g1_tower/L13544_uniform_ramp_suffix_floor/_index|L13544]]),
all tier 0.
**Closed for finite-rank Mahler, linear `Q^2`-difference equations, and
unqualified fixed-degree 2-adic Padé; active for periodic and paired families.**
[[theory/g2_divergence/L13598_wtm_mahler_and_q2_difference_obstruction/_index|L13598 (tier 0)]]
proves that the Thue–Morse perturbed ramp auxiliary series `S` and
`F` obey `S = S o T_1 - Q z (S o T_2)`, generate an
infinite-dimensional `{T_1, T_2}`-orbit over `Q(Q, z)`, and satisfy
no nontrivial linear `Q^2`-difference equation. Four further tier-0 claims
sharpen both positive reach and exact obstructions on perturbed ramps and
paired banks:
[[theory/g1_tower/L13747_uniform_complementary_pair_height_floor_satz/_index|L13747 (tier 0)]]
proves a uniform complementary-pair height floor
`max(log_2 M, log_2 M_tilde) >= (3 n^2 + 61 n)/16 - C_*` for every binary
orientation `b in {0, 1}^N` via Väänänen–Wallisser Satz;
[[theory/g1_tower/L13748_symbolic_drift_cone_certificates_slow_escape_and_irregular_h1/_index|L13748 (b) (tier 0)]]
proves zero-import expanding positive-cone valuation certificates sharpened to
`1,880` bits (`m = 16`) and `5,522` bits (`m = 32`) on `(64, 24, 2, 1, 010)`
(showing a `1`-bit popcount depth perturbation breaks the unmodified filter);
[[theory/g1_tower/L13754_period_8_bank_irrationality_5k_flips_and_period_17_perturbed_ramp/_index|L13754 (tier 0)]]
establishes zero-import two-prime determinant irrationality for every pair
period `1..8` (`F_8(1/4) > 1/40`, cutoff `F_9 < 0`) and every periodic depth
perturbation of period `<= 17` on the expanding ramp (`M_17(1/2) > 1/20`,
cutoff `M_18 < 0`), plus `5^k`-flipped nonperiodic exclusions, affine-block
iff balance, `512`-word 9-pair gcd, uniform 4-hop `129`–`130` bit filter, and
nonexistence of scalar binary Mahler or linear `Q`-difference equations for
`G_Q`; and
[[theory/g1_tower/L13755_full_dim_three_fifths_exponential_h1_and_pade_v3_exclusions/_index|L13755 (b2)–(b4) (tier 0)]]
closes unqualified fixed-degree 2-adic Padé on Thue–Morse (forced
`v_3(X/G) = J`, negative primitive margin for every fixed `m` and
`m/R < 0.11737049...`, cubic real lower bound `(2/3) alpha m^3 - O(R^2)`
when `m > R/10` and `t_R = 1` or `t_(R+1) = 1`) and bounded-span multi-row
combinations (`K_l(w + 1) = o(i)`).
[[research/g2_divergence/growth_ceiling_l984/surviving_class|The page on the surviving class records that the individual Thue–Morse perturbed ramp remains open]].

### 15. Words with repetition: balanced tapes and few bends

**On file.**
[[theory/g2_divergence/z/L346_balanced_word_kill/_index|L346 (tier 0): no divergent orbit has a balanced parity word]].
[[theory/g1_tower/L13558_balanced_plateau_floor_every_length/_index|L13558 (tier 0): a linear floor, at every length, for the rationals that follow a plateau word with a balanced tape]].
[[theory/g1_tower/L13568_bounded_bend_block_tape_floor/_index|L13568 (tier 0): on a tape of blocks `1^(d+e) 0^(1+g)` with a bounded number of changes of block in every window `[s, 4s)`, a positive integer that follows N letters has at least `3N/5` bits, from a length that is not effective]].
Four proved tier-0 claims broaden two-block exclusions far beyond
balanced words and bounded bends:
[[theory/g2_divergence/L13605_rank1_mahler_two_block_exclusions_and_hankel_f2/_index|L13605]]
(zero-import rank-1 `b`-Mahler exclusions across all densities and
odd-denominator rationals, covering Thue–Morse, Period-Doubling, and
Regular Paperfolding),
[[theory/g2_divergence/L13623_stammering_and_linear_complexity_two_block/_index|L13623]]
(zero-import stammering and linear factor-complexity exclusions,
forcing `p_w(m)/m -> infinity` at critical density),
[[theory/g2_divergence/L13624_multigap_subspace_two_block_exclusions/_index|L13624]]
(multi-gap Subspace exclusions down to `liminf I_(k+1)/I_k > 1`), and
[[theory/g2_divergence/L13625_padic_order_one_mahler_two_block/_index|L13625]]
(zero-import order-1 `k`-Mahler exclusions covering missing-digit
Cantor fractals of Hausdorff dimension arbitrarily close to `1`).
**Stopped.** Arbitrary non-stammering, non-Mahler positive-entropy
two-block words remain open.

### 16. Conditional inputs: abc and conjectures on linear forms

[[research/g2_divergence/growth_ceiling_l984/approximation_methods|The page on approximation methods]]:
the abc-type conjectures, applied window by window, give at most the
laws for a fixed cluster of runs, and every word of the surviving
class satisfies those.
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/change_of_depth|The page on the change of depth has a report on the same conjectures at a change of depth of the log-depth family]]:
under abc, or under a conjecture of Lang and Waldschmidt, one
hypothesis on two rational approximations would exclude a positive
integer with the word, and the same conjecture shows that the
hypothesis fails for most words. No second reader has read that
argument. **Stopped.**

### 17. Tools from outside

[[research/g2_divergence/growth_ceiling_l984/equivalent_forms|The page of equivalent forms reports two theorems in print whose hypothesis can be counted, and each count comes out short]].
The larger sieve needs upper bounds for the number of residue classes
that the set of starts occupies, and the bounds at hand are short by
a factor of the order of the length of the window. A rationality
criterion of Borel and Dwork, applied to the series of the scaled
values `3^(E_i) (T^i(n) + 1)`, needs three radii with product above
1, and the three radii read from the parity word have product at most
1. A second reader confirmed both, the first by a program and the
second by a proof of its own. That page says that the two theorems
are quoted from memory and were not read in print, and that the
counts do not show that no sieve gives the floor.
[[theory/g2_divergence/gf/L172_rational_genfun_periodicity/_index|L172 (tier 0) has the series of the values themselves: it is rational exactly when the orbit is eventually periodic]].
[[research/g2_divergence/growth_ceiling_l984/outside_counts|A page reports two more: a count of the solutions of an equation in powers of 2 and 3, which bounds no length and excludes no window, and an inverse theorem for the concentration of signed sums, whose hypothesis holds on a window only if about `1/85` of its terms are even; a second reader judged and repaired each]].
**Closed** for these uses, by their counts.

## L527, the tower

[[research/spine_potential/g1_tower_kill_l527/_index|The research collection of L527]]
holds the routes of this group. Routes 18 to 20 are on
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|the pages of the log-depth family]],
a family of words with the depth d held for `M = 2^(d-6)` blocks and
one free bit in each gap. That no positive integer follows a word of
the family is called Theorem A there. It is open, it is a case of
L527, and no implication from it to L527 is known.

### 18. The log-depth family at a change of depth

**Idea.** At a change of depth the integer at the boundary is fixed
modulo a power of 3 by the last blocks before it and modulo a power
of 2 by the first blocks after it, and lies in a real interval. Show
that at infinitely many depths no such integer exists.
**On file.**
[[theory/g1_tower/L13502_depth_change_deviation_count/_index|L13502 (tier 0): for each k, at most `2^(160 (k + 2))` depths at which both windows are within k deviations of constant words]].
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/change_of_depth|The page on the change of depth has reports with their arguments]]:
a count of the pairs of windows that share an integer, exclusions for
classes of words from a depth that is not known, effective statements
at one depth, rows across the change with controls that pass every
local test, and closed routes. Of the five statements of its section
on exclusions for every word of a class, a second reader judged that
four stand and repaired one: on windows near periodic words the
exclusion holds for the integers Z of a stated interval only.
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/excluded_word_classes|A page of nine reports excludes classes of words]],
at a change of depth and on one plateau.
**Stopped.** In that page's words: every attempt ended at one
candidate integer that no count excludes and that no row is forced to
see. The step from the count of pairs to no pair needs cancellation
in one signed sum, for which no bound is known, and a bound by
absolute values is impossible there. Among its closed routes, which
no second reader has read: an auxiliary polynomial in the boundary
integer, and a residue test at the change.

### 19. The entry inequality of a whole plateau

**Idea.** Bound from below the first term of a positive integer that
enters a plateau, for every word, by a surplus over the plateau's own
multiplier.
[[research/kills_and_linear_floor/open_statements|The page of open statements has the statement]].
**On file.**
[[theory/g1_tower/L13514_finite_entry_price_and_box_capacity/_index|L13514 (tier 0), clause (a): a lower bound of about `a^2` bits for every word that is long enough]].
Three zero-import tier-0 claims break the `O(d^2)` barrier and extend
exclusion well past bounded spread:
[[theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine/_index|L13619]]
(Hoeffding-sharpened discrepancy-adaptive two-sided divisibility
extracting `3^(d r)` and `2^(a r + phi_r)`),
[[theory/g1_tower/L13620_cubic_plateau_entry_and_doubling/_index|L13620]]
(shattering `O(d^2)` to `Omega(d^3)` bits on all but `exp(-Omega(d))`
of plateau words and proving almost-sure cubic doubling-schedule
exclusion), and
[[theory/g1_tower/L13621_log_depth_partial_tube_exclusion/_index|L13621]]
(unconditional Theorem A exclusion via `C_chain = 2.507486...` for
linear spread `Delta/d <= 1016/10000`, partial tubes of share
`>= 7504/10000` tolerating `24.96%` wild corruption, and
balanced-density tubes down to `0.653722...`, tolerating `34.62%`
corruption).
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/entry_price|The page on the entry inequality has reports]]:
Theorem A from a surplus of order `M/d^2`; at most one cheap cut on a
circular word; where that cut sits; and data.
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/amplification_and_count|The page on amplification and a count has reports on which plateau words a count bounds]]:
words with a long factor made of few pieces, and all but
exponentially few words.
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/boundary_sequence_control|A page reports a control: a sequence of positive integers, one at each change of depth, that starts on a true orbit and has true blocks on both sides of every later change, while no plateau takes one integer to the next, with an entry height below `Lambda + 32 M/(d (d + 1))` at every large depth. It is not an orbit; a second reader judged that the statement stands]].
**Stopped.** Wildly oscillating non-tube plateau words (with more
than `24.96%`–`34.62%` corruption outside any linear tube) and binary
de Bruijn words remain open for deterministic entry-height exclusion
at length `M = 2^(d - 6)`.

### 20. Rows and the hop bound at a fixed depth

**Idea.** The hop bound `HB(d, N, beta)`: every positive integer that
follows N letters at depth d has more than `beta (N - d)` bits. The
family page shows that `HB(d, 2^(d-6), 3)` at infinitely many depths
gives Theorem A. Prove it by a row of the lattice of the word that
passes a real test.
**On file.**
[[theory/g1_tower/L13507_plateau_contact_row_lattice/_index|L13507 (tier 0)]],
[[theory/g1_tower/L13513_fixed_depth_hop_bounds/_index|L13513 (tier 0): the bound with 4 bits a letter for every word through `N <= a^2/8` letters, for words made of the pairs 01 and 10 through `2^(5d/3)` letters, and a bound above the plateau's multiplier for words of locally bounded spread]],
[[theory/g1_tower/L13486_consecutive_convergent_criterion/_index|L13486]]
and
[[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/_index|L13487 (tier 1)]].
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/rows_of_high_degree|The page on rows of high degree states the open statement of one cheap row]],
and
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/rational_followers|the page on rational followers has the proved obstruction that positive rational followers of small height exist]].
The first also reports a form of the open statement without the
depth, on dominant rows. A second reader judged that its height lemma
for words of two runs stands, and repaired the deduction of Theorem A
from a dominant row; the two exclusions of orbits that follow are
conditional on statements of that page that are not proved.
**Stopped.** The family page: every one of these bounds a word only
up to a length that is a power of d, or only when the word has a
regularity, and the plateau has `2^(d-6)` letters. Nothing shows that
a short row passes the test. Clause (f) of L13507 has a word on which
no window pays by either of its two clauses.

### 21. A clearance inequality on successive pd anchors

**Idea.** For a list of successive pd anchors of one orbit with least
clearance q, one constant C with
`k log2(1 + q) <= 1.01 h + C (k + 1)`, h the height at the first
anchor.
**On file.**
[[research/spine_potential/g1_tower_kill_l527/routes/clearance_inequality/_index|The page on the clearance inequality shows that it would give L527, and files two reports]]:
the inequality on plateaus of one depth up to about `(d/log2 d)^2`
hops, with a rational control, which a second reader judged correct
as written; and the inequality for all starts outside a set of
exponent `95/96`, with no second reader.
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577 (tier 0)]]
and
[[theory/g1_tower/L578_clearance_financing_cap/_index|L578 (tier 0) are the claims on the clearance]].
Zero-import tier-0 claims sharpen both branches:
[[theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine/_index|L13619]]
and
[[theory/g1_tower/L13620_cubic_plateau_entry_and_doubling/_index|L13620]]
extend the plateau clearance range from `(d/log_2 d)^2` to the cubic
range `A_3 (d/log_2 d)^3` (`A_3 < (1.01 alpha/2)^3`) on all but
`exp(-Omega(d))` words; and
[[theory/g1_tower/L13622_lyapunov_clearance_density_and_drift/_index|L13622]]
certifies an 81-entry integer Lyapunov vector (`eta_81 > 812/10000`)
slashing the thin-set exponent from `95/96` to `9764/10000 < 42/43`
and the uniform chain-density error from `96/97` to
`9769/10000 < 43/44` (`> 2.24x` power saving), alongside
`A(U) <= 12 U^(19/20)` and single-orbit drift bounds.
[[research/spine_potential/g1_tower_kill_l527/linear_loss_strength/_index|A page reports a form (CL) with one constant C on chains of successive pd anchors, with an argument that it would give L527, which its second reader read and did not review, and two things that it forces: `log2 M(k) >= c k^2 - (600 + C)(k + 1)/1.01`, with `c = 1.11443462...`, for the least integers `M(k)` of one ramp, and `C >= 1.93045655...`; a second reader judged that these two stand, and whether (CL) holds is open]].
**Stopped on unrestricted `H1`; closed for headroom-only `L13622`,
moving-source `gcd`, finite-prime CRT panels, and rank-only rates.**
Five additional tier-0 claims sharpen the anchor-stream and irregular `H1`
frontier:
[[theory/g1_tower/L13743_effective_linear_headroom_and_sharp_return_finiteness/_index|L13743 (tier 0)]]
proves effective weighted Matveev linear headroom
`max(1, H, H') >= L > 2^(-48) Z` on clearance stretches (`2 G <= 3 d'`) and
all ordinary hops (`L > 2^(-104) Z`), the Bugeaud–Laurent Theorem 3
source-only floor `ln max(2, m) > 2^(-48) d` on ordinary hops with
`d' >= d/2`, the sharp `c < log_2 3` fixed-`W` return finiteness threshold
upgrading `L13725(b)`, and `W1`–`W4` exclusions;
[[theory/g1_tower/L13748_symbolic_drift_cone_certificates_slow_escape_and_irregular_h1/_index|L13748 (a), (c), (d) (tier 0)]]
establishes fixed-denominator symbolic drift exclusion of a
dimension-`0.576850...` guarded `H1` family, conditional on Evertse's
Theorem 2, constructs adversarial plateaus with `S_N -> infinity`
yet `S_(e_k + 1) < f(k)` infinitely often in anchor rank `k`, and excludes
every signed rational entrance on a geometric irregular `H1` family;
[[theory/g1_tower/L13755_full_dim_three_fifths_exponential_h1_and_pade_v3_exclusions/_index|L13755 (a), (b1), (b5), (b6) (tier 0)]]
excludes every fixed odd-denominator rational entrance across all
exponential-growth irregular `H1` tapes (`d_(i+1)/d_i >= r > 1`, attaining
full Hausdorff dimension `3/5` with forced-`0` guards), conditional on the
Subspace theorem, proves the
zero-import raw-row threshold core, constructive Gauss 2-cut next-bit
witnesses, and slow-growth linear/polynomial long-gap `H1` exclusion
(`G_i = d_i, o_i <= d_i/4`);
[[theory/g0_cycles/L13750_two_circuit_crossing_threshold_23_and_valley_rigidity/_index|L13750 (c) (tier 0)]]
pins sharp double-spike valley rigidity (`alpha + beta > 1` for `2^b <= z^eta`,
critical line `alpha + beta = 1` populated, `alpha > 1` for unrestricted `b`);
and
[[theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/_index|L13753 (a4) (tier 0)]]
closes pure finite-prime CRT panels on bounded-bank clearance cycles
(arbitrarily long depth-`64` rational cycles avoid any prescribed finite prime
panel `m_*` in `q` while `q > 2^37(J_prim - 1)/246`, giving `q > 2^98` on
`L13737`). Meanwhile, a recorded moving-source `gcd` kill-gate shows that
arbitrarily long high-clearance integer windows can keep every pairwise bank
`gcd` equal to `1` or to `2^(d + 1) - 1` (and bank `1` realizes two
consecutive arbitrarily deep hops, e.g. `g_0 = d_1 = g_1 = d_2 = 8` at
`d_0 = 1,380,932,288`). Three further tier-0 claims sharpen arbitrary-orbit
headroom, small-cofactor exclusions, and the `[0.46, 0.60]` clearance bridge:
[[theory/g1_tower/L13766_zero_import_small_cofactor_divergence_kill_and_h1_bank_floors/_index|L13766 (tier 0)]]
proves zero-import, prime-free, Padé-free two-hop determinant bounds giving
`1.46` ordinary-clock transport, small-cofactor ceilings `1.18386` (`A = 1/4`),
`1.05247` (`A = 1/10`), and `1` (`A <= 1/50`) ruling out positive integer
divergence outright under eventual `alpha <= 1/50` or `alpha <= 1/4` with
nondecreasing depths, mixed `H1` clock-variation bands, a `> 23%` cofactor
floor on `L13755(a3)` followers, local linear bank floors on `W1`–`W4`/paired/jitter
tapes, and Evertse-free `L13748(a)` exclusion for `B < 1.6622868846...`;
[[theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom/_index|L13767 (tier 0)]]
develops effective hypergeometric Padé approximants at `z = -8, 9` with
defect-`2` Kummer divisor `D_N` at both `p` and `p + 1`, proving zero-import
prime-free `mu = 1.55478` growth, `0.23304 / 0.003136` single-hop floor, and
zero-height counterfamilies, Chebyshev Triple B 77-cell `sigma > 0.32866`,
one-sided headroom up to `0.22589 L` and `0.019208 L` / `0.03406 theta M`
(`> 10^12`–`10^13x` sharper than `L13743`), and `0.891 < 1` vanishing-cofactor
limit at `v_i = 1` (divergence there already excluded zero-import by
`L13766(b1)`), plus Chebyshev Triple A `mu = 1.4409` arbitrary-orbit growth,
restricted `1.372 / 1.385 / 1.43`, and simultaneous `W1`–`W4` source/target
floors `0.065 d`–`0.668 d` at `d >= 2 * 10^9`; and
[[theory/g1_tower/L13768_two_hop_differencing_wall_bridge_through_three_fifths/_index|L13768 (tier 0)]]
crosses the single-hop `[0.46, 0.60]` Padé wall through `L13743(a1)`'s
`2 g_i = 3 d_(i+1)` boundary on consecutive ordinary hops (`H_j <= 10^(-4) d_j`,
`d_0 >= 10^12`) up to `0.56` by divisibility alone, `0.58` by prime-free Padé,
and `0.60` via BKLNW Corollary 2.1 + Schoenfeld 1976 Theorem 6* alone. The
uniform single-orbit inequality `(CL)` and sub-exponential short-gap irregular
`H1` remain open.

### 22. A slope between odd steps and runs

**Idea.**
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523 (tier 0)]]:
if `O_t(n) <= a N_t(n) + Lambda log2(n + 1) + B_0` on every prefix
without repeat, `N_t` the number of runs, with `a <= 7/3`, then L527
holds; and such a slope follows from a power saving for one count of
exceptional starts.
**On file.** Route 4 for the counts.
[[theory/spine_potential/L13530_no_long_core_above_half_floor/_index|L13530 is the open statement that no start has a long core above a half floor]].
[[research/g1_tower/power_saving_count_l13523/_index|The page on the power saving files four reports on the slope bound]]:
why `7/3` is sharp; an open inequality on one prefix that would make
the slope `227/100` admissible, where a second reader judged that
the implication stands; statements on determinants of anchor rows;
and a barrier for proofs that read local records.
**Stopped.** At the counts of route 4, and at the inequality on one
prefix, which is open; the searches reported there found no start at
which it fails.

### 23. Residence below a level under the tower hypothesis

**Idea.** A divergent orbit with pd depths tending to infinity cannot
stay below X for about `sqrt(X)` consecutive steps.
**On file.**
[[theory/g1_tower/L13495_h1_residence_exponent/_index|L13495 (tier 0): at most `X^(s* + eps)` steps, with `s* = 0.5768...`]].
Nine proved tier-0 claims sharpen `H1` residence and map the exact
boundary of separated versus coupled architectures:
[[theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/_index|L13611]],
[[theory/g2_divergence/L13612_height_horizon_sublinear_h1_residence/_index|L13612]],
and
[[theory/g2_divergence/L13633_spectral_h1_band_residence/_index|L13633]]
(fed by
[[theory/spine_potential/L13630_base2_spectral_transfer_operator/_index|L13630]])
prove unconditional `H1` residence `<= 5711/10000` (raising the
window-maximum growth exponent above `7/4`), sublinear-run
height-conditioned residence `<= 557/1000` at `a_0 = 2/5`, and
`<= 4999/10000 < 1/2` at `a_0 = 541/1250 = 0.4328`;
[[theory/g2_divergence/L13587_multiblock_subspace_separation/_index|L13587]],
[[theory/g2_divergence/L13588_multiblock_l2_h1_start_count/_index|L13588]],
and
[[theory/g2_divergence/L13731_sublinear_sawtooth_fejer_band_residence_and_fixed_pattern_floor/_index|L13731]]
break `1/2` down to `(5/7) s* = 0.412036...` on genuinely sublinear
`K(B) -> infinity` sawtooth rows via coupled multi-block `L^2`
cancellation (removing the fixed-`K` height obstruction of
[[theory/g2_divergence/L13613_orbit_macroscopic_run_subhalf_residence/_index|L13613]]
for this structured start count — `L13613`'s fixed-`K` macroscopic-run
orbit hypothesis is vacuous under `L13612`'s `forall eps > 0`
height-flatness, while orbit-level residence requires a separate
positive-share theorem — and tightening the separated sub-`1/2` bracket
to `(0.432511..., 0.432713...)` alongside the exact-integer
fixed-pattern floor `0.555421...`);
[[theory/g1_tower/L13589_shallow_record_threshold_and_l13495_s8_bounds/_index|L13589]]
raises the shallow-record drop threshold by `20.8%` and proves
disjoint-CRT counterexamples forcing `B_0 > 1433` in `L13495`
section 8; and
[[theory/spine_potential/L13610_g_group_joint_projection_floor/_index|L13610]]
proves exact separated ceilings (`Floor_4(2/5) = 0.569134...`,
`Floor_2(2/5) = 0.555421...`), and
[[theory/spine_potential/L13634_base2_tilted_h1_floor/_index|L13634]]
proves the uniform finite-`b` Base-2 tilted lower bound
`Floor_2^(tilt)(2/5) = 0.556732...` (not claimed as an exact
infinite-`b` limit) with unique sub-`1/2` depth root
`a_tilt* = 0.432500...`.
[[theory/g1_tower/L15009_clearance_rate_quadratic_residence/_index|L15009 (tier 0)]]
proves an exponent below `1/2` for a divergent `H1` orbit with
`limsup G_r/b_(r+1) < 1.2141918...`, where `b_r` is the depth at the
r-th pd anchor and `G_r` the number of steps from the even exit of its
run to the next pd anchor; `H1` alone gives only the bound `3/2`.
[[research/g2_divergence/band_residence/_index|The folder on residence in bands holds the remaining reports]].
Route 25 has what is proved under the same hypothesis for bands of
width eight.
[[research/spine_potential/g1_tower_kill_l527/leads/rj_affine_rigidity_program/failed_edges_on_cyclic_lists|A page reports on controls: cyclic lists of N residues below `2^B`, with `log2 N/B` tending to `s*`, that pass every congruence test of a confined stretch and are not segments of an orbit. On them the number of edges at which the next term is not the image of the term before it exceeds every multiple of `N/B`; a second reader judged that the three statements stand]].
**Closed for separated single-group norms at `a_0 = 2/5` and for pure
1-window local `H1` entropy caps; stopped for coupled sublinear-run bounds.**
`L13610` and `L13634` close all separated single-group norms above
`0.555421...` at `a_0 = 2/5` and above `a_tilt* = 0.432500...`; a recorded
kill-gate further constructs positive, repeat-free, locally height-flat
integer trajectories where every prescribed past has
`2^((0.5768506779... + o(1)) m)` occupied first futures, refuting the
`0.4231493` local 1-window entropy cap; closing the last `0.0325` gap
requires coupled multi-window past–future or bilinear bounds on sublinear
runs (`l = o(B)`).

### 24. Windows of hops counted by a quantitative Subspace theorem

**On file.**
[[theory/g1_tower/L13493_increasing_hop_window_count/_index|L13493 (tier 1)]]
and
[[theory/g1_tower/L13494_pd_depth_lnln_rate/_index|L13494 (tier 1): a count of admissible windows with increasing hops, and `liminf a_t ln ln h_t/h_t <= 10^7` over pd times on a divergent orbit]].
**Stopped.** The family page of route 18: the constants depend on the
number of terms, and the count gives a statement in frequency. It
also has a report, which a second reader judged to stand: the window
vectors of all choices of k among M later cuts of one orbit, with one
first cut, are covered by `M - k + 1` proper subspaces and by no
fewer, so cutting one orbit in every way stays far inside what the
theorem allows. That reader notes that the count excludes no orbit.

## L528, bounded depth

[[research/spine_potential/g2_prime_top_density_kill_l528/_index|The research collection of L528]]
holds the routes of this group.

### 25. Residence in bands

**Idea.** A divergent orbit cannot keep almost all of about
`sqrt(X)` consecutive odd values in separated bands `[L, R L)` below
X.
**On file.**
[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index|L13503 (tier 1): width 4, at most `X^0.499` endpoints]];
[[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|L13504 (tier 1): width 5 at the square root, and width 8 only above the exponent `0.6204...`]].
The thresholds are not effective.
[[theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/_index|L13569 (tier 0) treats width 8: by clause (a), on an orbit whose pd depths tend to infinity a stretch of odd values almost wholly in the bands has length `O(log X)`; by clauses (b1) and (b2), on any orbit a stretch of about `sqrt(X)` distinct values almost wholly in the bands holds a fixed share of pd values of depth one]].
[[theory/g2_divergence/L13586_arbitrary_width_band_residence/_index|L13586 (tier 1)]]
generalizes `L13569 (a)` effectively to arbitrary fixed width `W > 1`
under `H1`.
[[theory/g2_divergence/L13590_width8_separate_moment_lp_wall/_index|L13590 (tier 0)]]
certifies all five finite width-8 computations and proves the
unconditional separate-moment `L^p` barrier `> 0.537610... > 1/2` for
all `m >= 2` and `p_j >= 2`;
[[theory/g2_divergence/L13591_width8_shifted_agreement_pass_count/_index|L13591 (tier 0)]]
proves a sub-`1/2` shifted-agreement pass count (`< 0.499445...`)
across all shifts `|t| <= floor(0.54 n)` simultaneously; and
[[theory/g2_divergence/L13617_parametric_fixed_lag_return/_index|L13617]],
[[theory/g2_divergence/L13618_sturmian_four_track_factorization_and_counts/_index|L13618]],
and
[[theory/g2_divergence/L13635_spectral_fixed_lag_return_9219/_index|L13635 (all tier 0)]]
upgrade fixed-lag returns via `L13632` (`beta = 9219/10000`) to
`omega = 10000/19219 > 13/25` and `tau = 14219/19219 < 37/50`
(with `L328` lag floor `50000/2556127`) and verify the unique
four-track `(B_12, B_17)` construction.
Part of `L13569` is conditional on a published bound, through L328
(tier 1); entry 6 of the page of open statements has the clauses.
[[research/g2_divergence/band_residence/_index|The folder on residence in bands keeps the rest as reports]]:
without the hypothesis on the depths, the four-piece estimate of
L13504 gives no exponent below `0.5990...`, which a second reader
judged correct as written.
**Closed for separated `L^p` moments (`L13590`) and separate dyadic/ternary
marginal variance bounds; stopped on coupled width-8 passes.** A recorded
kill-gate shows that separate dyadic/ternary marginal bounds permit variance
exponent `> 1.18` (and finite width-8 branching reaches `15` futures,
`0.5581` bits/label at `n = 14`); breaking `1/2` on `count_of_centers`
Statement 6 without `H1` requires genuinely coupled past–future cancellation
(such as centered fourth-moment subgroup bounds on `H = 3^(floor(n/5)) Z/P Z`),
and no reduction of L527 or L528 to residence in bands is on file.

### 26. Sharp returns with a free bit in each block

**Idea.** Words whose consecutive shallow pd times are as close as
the gap bound allows, with one free bit in each block; exclude every
positive integer by combinations of boundary values.
**On file.**
[[theory/g2_divergence/L1012_shallow_pd_gap_depth_equivalence/_index|L1012 (tier 0) has the gap bound between shallow pd times]].
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/switched_sharp_returns|The page on sharp returns has the reports]]:
any finite list of such returns occurs on integers that reach 1;
words with regular peaks are excluded for every positive integer; and
with one free bit in each block the exclusion is reduced to one
rational boundary value at each scale. The statements on certificates
and on templates are given there as a second reader repaired and
judged them; the reports of its first two sections have had no second
reader.
**Stopped.** That page: nothing shows that the boundary value is not
a small integer.

### 27. Bounded depth at the pole -5

**Idea.** Bound the number of steps of a positive integer that
follows m blocks `(110)^r 10`, `r >= 3`, in the coordinate
`u = x + 5`, by a polynomial in m times `log2 u`.
**On file.**
[[theory/models_computation/tao_power_rate/L13521_low_depth_stretch_defect_bound/_index|L13521 (tier 0): a stretch with at most k defects has at most `(1 + eta) log2(x_0 + 5) + C(k, eta)` steps, with a constant that is not effective]].
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pole_five_blocks/_index|The page on blocks at the pole has the reports]]:
two conditional routes to a polynomial bound, uniform forms that the
reports refute, three closed sub-routes, and the rational followers
that a floor for rationals must allow, on these blocks and on the
two-block classes of route 28. The followers on the two-block classes
are given there as a second reader repaired them: the scale of the
coordinate must be a fixed positive odd integer, and a rational has
at most one path forwards, while it can have two predecessors.
**Stopped.** That page: the corpus has no proof of the polynomial
bound for any degree.

### 28. The two-block classes

[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960 (open): no positive integer has its parity word in `{110, 101}^infinity`]];
[[theory/g2_divergence/L9400_binary_macro_ordinary_exclusion/_index|L9400 (open): none in `{1101110, 1110110}^infinity`]].
[[theory/g2_divergence/L10297_bounded_run_block_z_reductions/_index|By L10297 (tier 0) L528 would exclude both families]].
**On file.** L13508 of route 7,
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/ge_bin|the research page of the second class, with its reports]],
and the rational followers of both classes on the page of route 27.
Eleven proved tier-0 claims exclude every structured aperiodic two-block
subfamily and clarify the `L528` residual:
[[theory/g2_divergence/L13592_golden_ratio_rectangular_tschakaloff_pade/_index|L13592]],
[[theory/g2_divergence/L13593_unified_quadratic_two_block_exclusions/_index|L13593]],
[[theory/g2_divergence/L13594_two_block_single_run_and_double_run_exclusions/_index|L13594]],
[[theory/g2_divergence/L13605_rank1_mahler_two_block_exclusions_and_hankel_f2/_index|L13605]],
[[theory/g2_divergence/L13623_stammering_and_linear_complexity_two_block/_index|L13623]],
[[theory/g2_divergence/L13624_multigap_subspace_two_block_exclusions/_index|L13624]],
and
[[theory/g2_divergence/L13625_padic_order_one_mahler_two_block/_index|L13625]]
simultaneously exclude quadratic, single-run, double-run, rank-1
`b`-Mahler, stammering, linear-complexity, multi-gap
(`liminf I_(k+1)/I_k > 1`), and missing-digit Cantor-fractal words
across
[[theory/models_computation/guarded_mod8/L1206_two_block_positive_integrality/_index|L1206]],
`L9960`, and `L9400`. Beside them,
[[theory/spine_potential/L13595_face_freeze_collapse_and_l528_equivalences/_index|L13595]]
collapses `L528 <=> kill(FaceCARRY) <=> PF-H2-minus` under `L683`;
[[theory/g2_divergence/L13596_sharp_bounded_depth_wait_and_reciprocal_mass/_index|L13596]]
and
[[theory/g2_divergence/L13597_tame_depth_phase_transition/_index|L13597]]
prove the sharp bounded-depth wait `floor((3B - 1)/2)` and the
`B = 1` vs `B = 2` tame-depth phase transition; and
[[theory/spine_potential/L13626_quantitative_tame_count_and_adaptive_obstruction/_index|L13626]]
gives `#T_(r, W)(n) = O(2^(0.9273 W))` together with the adaptive
word `w^(beta)` showing occupation bounds alone do not close `L528`.
That research page poses an open statement for each pair: infinitely
many j are disjoint cuts, at which the end of no word of j blocks
meets the start of one modulo `Q^j`, so that no positive integer
below `Q^j` starts 2j blocks. It would exclude the infinite positive
paths of the pair, and it reports one count that is large at every
large cut that is not disjoint.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/ge_bin_cut_tests|A page beside it reports three more such counts, so that a small value of one of them at infinitely many cuts would give the open statement; a second reader judged that each of the four implications stands, and no upper bound for a count is known]].
**Stopped on arbitrary words; closed for `L568` Korobov,
period-`6` single-phase determinants, symbolic radius `89/1377`, and direct 6-place
`H^(-2)` Subspace bounds.**
Four further tier-0 claims expand structured `L528` / `PF-H2-minus` /
two-block exclusions sharply:
[[theory/g2_divergence/L13742_twosided_2adic_3adic_determinant_exclusions/_index|L13742 (tier 0)]]
excludes regular `T_*` (three-cut quadratic gain `3.809018...`), bounded
perturbations of periods `2, 3, 4` (`kappa_2 = 1.703883...`,
`kappa_3 = 1.175311...`, `kappa_4 = 0.395110...`) with full-support positive
linear forms, fast growth `2^j` and `2^(2^j)`, and a.e. plus one computable
golden-rotation Sturmian phase (with the exact closed-cone optimum and two-cut
converse);
[[theory/g2_divergence/L13752_period_5_determinant_arbitrary_jitter_and_positive_cone/_index|L13752 (tier 0)]]
breaks period `5` (`kappa_5 = (2599 - 3236 log_2(27/16))/594 > 1/5`) via the
coprime-to-6 cyclotomic divisor `C_(n, r)` and formal ternary history (while
pinning the period-`6` pricing wall `K_v(6, 1, 0) < 0`, a mod-`11` half-rung
counterexample, and shifted `6`-column Padé rank-`<= 5` collapse), and proves
arbitrary-jitter local bound `c_B d^(3/2)`, a global aperiodic depth-1 pd
exclusion, a general periodic affine theorem, and the exact HNF positive-cone
threshold;
[[theory/g2_divergence/L13746_finite_signed_recurrence_dubickas_and_two_word_exclusion/_index|L13746 (tier 0)]]
proves the Finite Signed Recurrence Lemma, an effective Dubickas gap above
`B_D = (9 - P(8/9))/144` on `[N, O(N (log N)^0.223)]`, maximal-complexity
`2^ell` two-word macro tiling exclusions evading `L9971`, and a centered `3/2`
radius-`1/5` bound; and
[[theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/_index|L13753 (tier 0)]]
proves the master finite Hankel certificate, `89.27%...`-free-digit
fixed-suffix `9/8` exclusions, the near-linear `[N, N exp(O(log* log N))]`
Dubickas window with improved margin, the global depth-2 periodic-stretch
ceiling `(2 - 3 log_3 2 + o(1)) N` (`10.72%...`) via Evertse Theorem 2, the
sharp `70.95%...` perfect-macro floor, Väänänen–Wallisser moving-window
quadratic defect exclusions, aligned `L10265` depth-2 exhaustion, and the
direct 6-place Subspace `H^(-2)` wall. Beside them, a recorded kill-gate
closes `L568` Korobov as a route to `L528`/`L529` (`36,788` ambiguous joint
fibers at `v_2(x + 1) >= 2` on rung `D = 13`, plus exact sign swap under
half-period anchor shift), and
[[theory/g2_divergence/L13771_bounded_depth_plateau_period_6_7_8_cone_and_farkas_obstructions/_index|L13771 (tier 0)]]
proves the zero-import width-dependent plateau theorem `log_2 H >> d^2/(w + 1)`
(beating `L13752(b1)`'s `d^(3/2)` for `w = o(sqrt(d))`), exhaustive `1,344`
period-6/7/8 positive-cone certificates forcing `max(u, q) >= 2^777`, an
explicit lifted degree-`1` Farkas negative certificate for
`K_v(r, s, x) <= -0.5559496957... < 0` on `r >= 6, s >= 1, x >= 0` together
with quadratic-vs-linear stage-intercept Padé and scalar growth-envelope
obstructions, and the sharp `[1/4, 1)` true-trough correction with exact global
depth-`7` separation floor `(3/2)^6 < 16` and three-carry zero-determinant
controls. Arbitrary unconstrained words in
`{110, 101}^infinity` and infinite period-`6` ramps remain open behind the
Mahler-`3/2`, Furstenberg, and lifted Farkas barriers.

### 29. A late meeting with a history of larger multiplier

The statement is L528 itself, by a report on the page of equivalent
forms; see "The kills in other words" on the page of targets.
**Closed** as a reduction. The bound on the depth is used there only
to keep the second start in the same set.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned_inverses/mixed_start_rays|A page reports, in two statements that a second reader judged to stand as written, two formal rays: sequences that apply the letters of a periodic word to a positive integer that does not follow it]].
On each the values tend to infinity, no history into a value has a
larger multiplier than the ray's own, and pd times of depth one
recur. Neither is an orbit of T: the binary coordinate starts at one
number and the real and ternary coordinates at another. So, as that
page says, a proof that uses the three properties has to use that
one integer is in all three places.

## L526, cycles

[[research/spine_potential/no_nontrivial_t_cycles_l526/_index|The research collection of L526]]
holds the routes of this group.

### 30. The estimates of Simons and de Weger and the number of circuits

**Idea.** Bound the number K of odd elements of a cycle with m
circuits.
**On file.**
[[theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|L116 (tier 0): the anatomy of the estimates, whose ceiling is exponential in m]].
[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499 (tier 1): `ln K/m` tends to 0 along every sequence of distinct cycles, not effectively]].
[[theory/g0_cycles/L13500_fast_height_crossing_count/_index|L13500]],
[[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|L13501]]
and
[[theory/g0_cycles/L13550_deepest_half_crossing_ceiling/_index|L13550 (tier 0): `ln K < 1070 m/ln(2 + m)`, and `m > (ln K)(ln ln K)/(C + delta)` with `C < 48.96`, for large K]].
[[theory/g0_cycles/L13627_two_profile_conservation_crossing_ceiling/_index|L13627 (tier 0)]]
slashes `L13550`'s constant by `9.06x` via two-profile `3`-adic
conservation to `C in (5.40322, 5.40323)`, dropping the threshold for
`ln K < m ln(log_2 3)` from `ln m >= 159` to `ln m >= 45` and proving
`liminf E_t/(ln t ln ln t) >= 1/C > 0.18507`.
[[theory/g0_cycles/L13629_circular_factor_complexity_cycle_ceilings/_index|L13629 (tier 0)]]
pairs circular factor-complexity ceilings with `L13628`'s
unconditional `K >= 12276` floor to exclude Sturmian/Christoffel
(`K <= 180`), `p_w^circ(m) <= (8/5) m + 1` (`K <= 2745`), and
bounded-discrepancy cycles without external verification.
[[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index|L13578]]
and
[[theory/g0_cycles/L13579_v2_rational_cycle_classification_m4/_index|L13579 (tier 0)]]
prove that `(V2)` positive rational cycles attain Simons–de Weger's
ceiling up to `1 - 100/m -> 1` (`m >= 650`) and complete the finite
classification for `m <= 4` under `L328` (`1, 5, 35, 1833` primitive
cycles).
[[theory/g0_cycles/L13557_cycle_even_steps_outside_longest_gap/_index|L13557 (c) (tier 0): the even elements outside the longest gap number at least `(log2 K)^2/402 - 2500`]].
[[theory/g0_cycles/L13509_no_cycle_with_92_circuits/_index|L13509]]
and
[[theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_index|L13510 (tier 0) treat 92 to 98 circuits, conditionally on two published statements]].
Two further tier-0 claims narrow the circuit-count gap dramatically:
[[theory/g0_cycles/L13749_effective_circuit_floor_21_10_den_850_and_nonbase_stratum/_index|L13749 (a), (b) (tier 0)]]
proves the effective circuit floor `m > (21/10) ln K` unconditionally for
`m >= 92` (and for all nontrivial positive cycles conditional on Hercher
Theorem 23, sieving `409,346,813` depth-gap pairs), sharp arbitrary-subset
concentration forcing `max_i a_i < 0.264 K` under bounded descents
`b_i in {1, 2}`, entropy/variance bounds, and `F_1 > (2n)^802`; and
[[theory/g0_cycles/L13750_two_circuit_crossing_threshold_23_and_valley_rigidity/_index|L13750 (a), (b) (tier 0)]]
collapses `L13627`'s one-circuit profiles via exact LTE, survives arbitrary
ternary carry cancellation to prove `F_(12/5)(2) <= 19,571,569,585,630`
(`< 1.96 * 10^13`) via Evertse–Ferretti Theorem 8.1, and slashes the
sub-exponential dominance threshold for `ln K < m ln(log_2 3)` from
`ln m >= 45` down to `ln m >= 23` (`m >= 9,547,073,247`). Five further tier-0
claims complete universal linear circuit dominance and push the `F_71` ladder
sharply higher while sealing pure upper-relaxation profiles:
[[theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/_index|L13760 (tier 0)]]
proves zero-import elementary four-trough `a_1`-canceling transport at rate
`57/40 = 1.425` (exact 8-state spectral rate `1.424623323407...` on
`1 -> 5 -> 6 -> 7 -> 1`, restart `< 20018.78`) on every arbitrary or
hypothetical divergent positive integer orbit down to `x_0 = 1`, plus the
scoped `62 -> 138 -> 62` alternating cut `H_2/H_0 < (1.39958)^2`;
[[theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/_index|L13761 (c), (d), (e) (tier 0)]]
certifies 40 natural rise rows across widths `2`–`5` through `37,351` bits and
proves unconditionally from `L3`, `L328`, and `L13760` alone (zero `F_71`,
Hercher, or Subspace) that `m >= 60`, `m > 2.77 ln K` universally (so
`ln K < m ln(log_2 3)` holds for **every** nontrivial positive integer cycle),
`m > 2.82 ln K - O(1)` asymptotically, and bounded-even-gap
`max_i d_i/K < 0.261395`;
[[theory/g0_cycles/L13762_certified_cycle_circuit_floor_138_under_barina_f71/_index|L13762 (tier 0)]]
combines `L13760` and `L13761(c)` with Barina `F_71` and Rhin `L328` alone to
certify `m >= 138` (excluding all 45 cell/pair combinations for `1 <= m <= 137`
and pinning the exact `m = 138` open relaxation at `(73, 74]` / `p41`);
[[theory/g0_cycles/L13763_arbitrary_cofactor_competition_density_one_and_e2_lossless/_index|L13763 (tier 0)]]
proves lossless `e = 2` reduction `M_2(N) <= M_1(N)`, primitive coprime
`e >= 3` obstructions up to gap `12` (`N = 5055, 7567`), natural density-1
excess `M_1(N) >= N + d`, fixed `t = 5` logarithmic i.o. competitors, and the
`t = 1, e >= 3` Hensel family with `e = 1` endpoint exclusion strip; and
[[theory/g0_cycles/L13764_upper_relaxation_barrier_and_c8_frozen_height_optimality/_index|L13764 (tier 0)]]
proves the upper-relaxation barrier (fixed-length tolerance impossibility,
sharp ramp thresholds `125/138` and `188/196`, flat height-`143/2` separation
from `L13578`'s lower product cut, and determinant-1 optimality of the
278-phase countermodel `Lambda < 2^(-100)` over the unrestricted frozen height
sum).
**Closed for `(V2)`-only tightenings of Simons–de Weger (`L13578`) and
upper-only profile relaxations (`L13764`); stopped on finite circuit rungs
`m >= 138` (under `F_71`) and `m >= 60` (unconditional).** No law excluding
all large `m` is proved, though universal `m > 2.77 ln K` now closes the
`ln K < m ln(log_2 3)` dominance gap unconditionally.

### 31. Confined cycles and spread

**On file.**
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505 (tier 0): every nontrivial cycle with least element z has an odd element above `5z/2`, and `n ln 2 - K ln 3 > 2^(-53) K^(-25/6)`]].
Clause (c) of L13503 and of L13504: a cycle with all its odd elements
in `[z, 4z)` or in `[z, 5z)` has `K <= (4z)^0.499` or
`K <= z^0.4998`, for large z, with thresholds that are not effective.
[[theory/g0_cycles/L2643_bounded_lift_rank_rotation/_index|L2643 (tier 0): a cycle whose largest odd element is below 8 times its smallest has `gcd(K, A) = 1`, with A the sum of its halving exponents]].
[[research/g0_cycles/trace_integrality/source_arithmetic/_index|A page reports the same conclusion up to the ratio 9, in a statement that a second reader judged to stand: a primitive positive integer cycle with `gcd(K, A) > 1` has its largest odd element above 9 times its least]].
It also reports, with the same standing, that for counts `K = 3w` and
`A = 3p` the differences of three aligned states test one factor of
`2^A - 3^K` only, and that rational cycles with K unbounded pass them.
**Stopped.** No cycle is excluded by these. The card of L13505 has a
control: a rational cycle of five odd points with spread below `5/2`,
which shows that clause (a) needs integers already between the
factors 2 and `5/2`. Its Roadmap says that a cycle with all its odd
elements in `[z, 4z)` is not excluded, and has reports on such cycles
and on clause (b); entry 4 of the page of open statements has them.

### 32. Margins of all cycles together

[[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496 (tier 1): the points of all nontrivial cycles below V number at most `10 V^(19/20)`, and under the verification below `2^68` the margins `n - K log2 3` of all nontrivial cycles sum to less than `1/4`]];
[[theory/g0_cycles/L13497_odd_step_count_sparsity/_index|L13497 (tier 0): under the same verification, the odd-step counts of nontrivial cycles are sparse in every interval]];
[[theory/g0_cycles/L13498_nonconvergent_rational_flat_cycles/_index|L13498 (tier 0): explicit flat rational cycles at counts that are not convergents]].
[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (tier 0)]]
removes the `2^68` verification hypothesis from `n = ceil(K log_2 3)`
via a self-contained mod-`2^16` descent sieve on `1 <= x < 2^24` and
an 8-multiplier absorbing-barrier certificate (`sum eta_C < 0.99254 < 1`,
`K >= 12276` unconditionally), sharpens collective margins under
`(H68)` to `< 4/25 < 1/6` and `(H71)` to `< 1/7`, and lifts `L13583`
(further upgraded by `L13632`) to the union of all nontrivial cycles
(flat-cycle exponent `> 1/176`, and `> 1/152` under `L13632`).
Three further tier-0 claims sharpen unconditional floors, phase coupling, and
unit-return (`L8138`) clearance:
[[theory/g0_cycles/L13745_nonlocal_phase_cycle_floor_14271_and_den_upgrade/_index|L13745 (tier 0)]]
couples uniform circle phase to rotated regular `k`-grids with exhaustive
`[1, 23 * 2^20]` descent (`3,145,728` odd seeds in `[17 * 2^20, 23 * 2^20]`),
proving every cycle state exceeds `24,117,248`, raising the unconditional
reduced-cell floor to `k >= 14,271` (`p >= 22,619`), and upgrading linear
`DEN` thresholds to `109.00` / `535.20`;
[[theory/g0_cycles/L13749_effective_circuit_floor_21_10_den_850_and_nonbase_stratum/_index|L13749 (b4), (d) (tier 0)]]
proves `F_1 > (2n)^802`, caps multiplicity at `g < 1250` on `(22619, 14271)`,
lifts unconditional linear `DEN` to `> 850` from `(d1)` and `L13628(1a)`,
with `L328 (tier 1)` on the tail, and
designs the cost-optimal two-band hole `H_* = [4Z/3, 53Z/36] U [3Z/2, 2Z]`;
and
[[theory/g0_cycles/L13751_l8138_noncircular_excess_clearance_and_twototal_violations/_index|L13751 (tier 0)]]
proves non-circular `J_y(D) <= y(3y + 1) 2^D` and `O_D(y^1.9273)` (`L13583`;
`1.949956` elementary), density-1 clearance through `c log_2 k` for
`c < 1.0784` (`1.0526...` elementary), restricted-head pair count
`O(M^0.081704...)` for `y <= M^(5/3)`, all-cycle pair count
`O(M^(25 nu / 6))` with a formal
multiplicity obstruction, unconditional two-total equivalence (`y >= 2^319`),
six `2^32` empty-strip horizons, the first ordinary floor violation
`(61, 34, 63)`, and the further violations `(23, 35, 31)` and
`(5, 582, 3743559068799)` (`14.1062...` bits). Two further tier-0 claims lift
these floors substantially:
[[theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/_index|L13761 (a), (b) (tier 0)]]
runs a self-contained mod-`2^15` affine descent through `W = 1,450,000,000`
(`1,296` surviving residues, `57,348,629` seeds) paired with distinct-odd
packing and `L328`, raising the unconditional floors to `x > 1,450,000,000`,
`k >= 79,335`, `p >= 125,743` (`g <= 120,686`), linear `DEN > 3,611` (tail
`> 9,408`), and base conductor `2^p - 3^k > (2N)^3610`; and
[[theory/g0_cycles/L13765_cycle_frontier_upgrades_l8138_2pow53_dual_vector_and_unit_den/_index|L13765 (a) (tier 0)]]
upgrades `L13751` elementarily to stopped-martingale ballot clearance
`E_y(D) <<_y 2^(h D)/sqrt(1 + D)` (density-1 clearance through
`h^(-1) log_2 k + c log_2 log_2 k` for `c < 1/(2 h)`) and drops the
unconditional two-total equivalence threshold sharply from `2^319` to
`y >= 2^53`. Meanwhile, a recorded kill-gate closes real-height crossing-dip
attacks via an explicit `(H68)` positive `(V2)` rational cycle at
`(114208327604, 72057431991)` dipping four digits and crossing strictly before
closure (`2 < H - x_(-j) < 3`).
**Stopped.** No general cycle is excluded by collective margins or
logarithmic-scale clearance alone.

### 33. Cycle words on two circuits, and the integer join

**Idea.** On the two circuits `110` and `10`, show that a word does
not close at a positive integer.
**On file.**
[[research/g0_cycles/binary_circuit_tower/_index|A folder of reports on the cycle words made of the two circuits]]:
what restricts an integer closure for every order of the letters, by
arguments on five pages, and the one case that all of them leave, one
irregular excursion. A second reader judged that the statement on the
valleys of a word stands, and the count of low cuts after one repair;
no second reader has read the other arguments, and no rerun of the
exact checks is on file.
[[research/g0_cycles/sdw_ceiling_anatomy_l116/doors/tower_kill/rational_towers_and_integer_join/_index|A page on rational towers and the integer join has four reports for general circuits, of which two are these]].
Rational cycles whose ratio R of the largest run start to the least
has `log2 R` of the order of `sqrt m` pass the divisibility tests at
any prescribed finite set of primes, at every rotation; a second
reader judged that this stands. For a tall word the outer part leaves
one candidate integer for the least element, which is excluded in
some classes of words only; the page lists the parts of that section
that no second reader has read.
[[research/g0_cycles/cycle_completion_separation/_index|A page has the statement that at most one integer can be the root when the outer part of a word is fixed, with an example in which that integer closes no cycle]];
no second reader has read the whole argument.
**Stopped.** No cycle is excluded outside the families those pages
name. The folder says that the corpus has no proof that the irregular
excursion does not occur.

### 34. A floor for the reduced denominator of words in the window

**Idea.** A word is in the window when `0 < n - K log2 3 < 1/4`, and
saturated when its longest repeat is at most `log2 x_max`. An integer
cycle has reduced denominator `q = 1`; bound q from below on a class
of words that holds the word of every nontrivial cycle.
**On file.**
[[theory/g0_cycles/L13519_cycle_repeat_separation/_index|L13519 (tier 0): `q (x_max - x_min) >= 2^(l_rep)`, so the word of an integer cycle has `2^(l_rep) < x_max`]].
[[theory/g0_cycles/L13520_saturated_words_below_linear_denominator_floor/_index|L13520 (tier 0): primitive saturated words in the window with `q > 1` and `log2 q` below every linear function of n]].
Its card: a bound `q >= 2` for every primitive saturated word in the
window would exclude the cycles whose words lie in the window, and
whether it holds is open.
[[research/g0_cycles/integer_root_arithmetic/denominator_floor|A page of reports on denominator floors for words in the window says what a floor of that kind would give]].
The floor DEN, `log2 q >= c n/gcd(n, K) - C log2(2n)` on every
primitive word in the window, would give L526 when `C/c <= 2500`,
under the verification below `2^68`. The form without the greatest
common divisor, on saturated words, is the one that L13520 refutes.
A second reader rebuilt its implications and marked them true after
one repair; no one has read that reconstruction.
[[research/g0_cycles/integer_root_arithmetic/run_boundary_test|A page reports a fifth test for a cycle word, on the two states at the ends of a run of ones, and arbitrarily long saturated primitive words in the window, with coprime counts and `q > 1`, that pass it; a second reader judged that the statement stands, and no cycle is excluded]].
Three proved tier-0 claims sharpen both positive reach and obstructions
on `DEN`:
[[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_index|L13575]]
proves the `g`-free master repeat-discrepancy floor
`q(w) > 2^(l_sep(w)) / H(w)` with linear denominator floors for
low-complexity and Hamming-`2r` balanced words;
[[theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure/_index|L13576]]
closes all-levels (`j >= 3`) letter-valid `r in {1, 2, 3}` signed
unit-seam perturbations of convergent Christoffel words under `L328`;
and
[[theory/g0_cycles/L13577_signed_dual_lattice_l1_barrier/_index|L13577]]
proves that plain signed dual-lattice `l_1 <= 1` relaxations fail at
`K = 10` (`Delta = 6487`) and generic `lambda_K(L_M)` bounds collapse
tautologically onto `H_X`. Further obstructions narrow the live `DEN` design
space tightly:
[[theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/_index|L13739 (tier 1)]]
refutes word-forced support-`<= 6` dual-vector suppliers at unbounded period
and rules out `h >= 2` positive-conductor splits on upper convergents and
semiconvergents;
[[theory/g0_cycles/L13740_kummer_ideal_collapse_primitive_parseval_and_den_spine/_index|L13740 (tier 0)]]
proves inhomogeneous Kummer ideal collapse `I = (d, beta)`, primitive
unsigned Parseval floors, and binomial germ rank-`1` collapse; and
[[theory/g0_cycles/L13749_effective_circuit_floor_21_10_den_850_and_nonbase_stratum/_index|L13749 (c) (tier 0)]]
derives the exact nonbase-cancellation stratum identity
`d = F_1 gcd(q, g)/q`, proves exact saturated-`(V2)` maxima up to
`d = 44,835,377,399` at `(260, 164)`, and certifies that every primitive
`q = 5` cycle with `x_min <= 2^24` has `g = 1`. Four recorded kill-gates
additionally close specific candidate `DEN` detectors: Inequality A
packing/multiplier, shifted-collision (`-3^21/29`), and all-anchor shell
gates (`q > 1` / seam rigidity); blind Kummer LLL (`q > 1` Bézout detector,
`23,601`-bit norm vs `19,445`-bit conductor on `(19457, 12276)`);
fixed-degree boundary products (`190,805,553,836` degree-5/6 pairs, none
`< 1`) and nonbase cyclotomic absorption (`739` saturated cycles in
`(108, 68)` absorbing `Phi_2 Phi_4`); and repeated `h = +-1` returns
(`415`-step `(V2)` cycle agreeing forever at every cut). In addition,
[[theory/g0_cycles/L13765_cycle_frontier_upgrades_l8138_2pow53_dual_vector_and_unit_den/_index|L13765 (b), (c) (tier 0)]]
upgrades `L13739 (tier 1)` from support `6` to growing support
`s = floor(sqrt(n / (256 ell)))` (`3,426` at `n = 114208327604`) with
zero-import `log_2 q = n - (7/6 + o(1)) n^(2/3)` under both the `1.46` and
`L13760` (`57/40`) envelopes, tightens `L13740`'s unit-valuation `DEN` spine to
`> 756.1656` at `(20511, 12941)` (dropping `L13505`), and exhibits matched-cell
`(27, 17)` Padé negative controls.
**Closed for nonnegative (`L13570`), homogeneous signed `l_1`/`lambda_K`
(`L13577`), growing-support `sqrt(n / (256 ell))` (`L13739`/`L13765`), generic
Kummer (`L13740`), cell-level Padé divisors (`L13765`), and the four recorded
`q > 1`/nonbase/`h = +-1` kill-gates; stopped on general coprime `DEN`.**
Coprime `DEN(c, C)` remains open (unconditionally sufficient at
`C/c <= 3,611` by `L13761(b)`).

### 35. Criteria in terms of densities

[[research/g0_cycles/second_cycle_density_criteria/_index|A page has three statements that are each equivalent to L526]].
In its words, none of the three excludes a cycle: each is a consumer
whose supplier is the target.
[[research/g0_cycles/second_cycle_density_criteria/cycle_word_reports|A page beside it has three more reports, on the exponent words of cycles]]:
a barrier for certificates with bounded laps and labels, a bound
`H_C(Y)^3 <= 16 q n^2` for a count of low odd elements, and a count
of digit vectors that restates L526. Second readers judged the first
two, the second after a repair; no one has judged the third.
[[theory/g0_cycles/L13552_low_head_return_count/_index|L13552 (tier 0, conditional on a published theorem): in a nontrivial cycle with `K >= 2^4400` odd elements, fewer than `K^(24/25)` of them are followed, one run later, by a run whose first element is at most K]].
**Stopped.** Neither excludes a cycle.

### 36. A path from a set that reaches 1

The statement is L526 itself, by a report on the page of equivalent
forms; see "The kills in other words" on the page of targets. A
second reader confirmed that argument by a proof of its own.
[[research/g2_divergence/growth_ceiling_l984/equivalent_forms|The same page reports two relaxed kinds of path beside it, with a step `x -> 3x` added or with steps rounded upward: both exist where the conclusion is false, for the maps with `3x - 1` and `5x + 1`, so neither is a step toward L526; a second reader judged that both statements stand, and an inference to every map with `3x + q` is recorded there as refuted]].
**Closed** as a reduction.

### 37. A bound for the signed phase of the closing words

**Idea.** Count the words of length A with K odd steps whose carry
is divisible by `Delta = 2^A - 3^K`. The count is
`H = N (1 + R)/Delta`, with `N = binom(A, K)` and R a signed sum of
Fourier coefficients, and a bound `1 + R <= C (A + K)^d 2^(eta A)`
on the cells that can hold a nontrivial cycle would leave no such
word, by repeating the word of a cycle.
**On file.**
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/_index|The route by the balanced phase holds the reduction and the attempts at the bound]].
[[theory/g0_cycles/L13571_phase_bound_equivalences/_index|L13571 (tier 0): the phase bound, the estimate (8) that the repetition argument asks for and the slice form are each equivalent to L526, for every `C >= 0` and every exponent `eta` from 0 to `1 - h(4/7)`]].
So the route by the phase bound has no slack: each of the three is
L526 itself.
[[theory/g0_cycles/L13572_cofactor_fence/_index|L13572 (tier 0), the cofactor fence: an estimate of that size, asked for every divisor of at least a fifth of the conductor, is false, by the two cycles of the map with `3y + 5` through 19 and 23]];
so an argument must use the cofactor 1.
[[theory/g0_cycles/L13574_negative_conductor_bulk_mirror/_index|L13574 (tier 0), the sign fence: the estimate of the route's coarse form, mirrored to cells of negative conductor, is false, by the cycles of the map with `3y - 1` through 1, 5 and 17]];
so an argument must use the sign.
**Closed** as a reduction: the three estimates are the target in
other words. The two fences close two classes of arguments for
them, those that hold as well at a divisor of at least a fifth of
the conductor and those that hold as well on cells of negative
conductor. The estimate on cells of positive conductor that L13574
mirrors is open.

## L529, global convergence, and Syracuse phase transport

### 38. One-edge run-graph components, sink-pair moments, and Cheeger conductance

**Idea.** Truncate the positive odd run graph on `[1, X)` to `B(k) >= 1`
edges per source (or strict in-box edges `F(z) < X`) and exclude a second
component or divergent sink via component mass, sink-pair second moments
`P_sink = sum J_X(e)^2`, or graph conductance inside `C_1(X)`.
**On file.**
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744 (a) (tier 0)]]
proves that every fertile odd root already captures linear source mass
`>= a_y 2^k` at budget `B(k) = 1`, so cofinal `s_2(2^k, B(k)) = o(2^k)`
implies full Collatz (`L315`, tier 2).
[[theory/models_computation/tao_power_rate/L13758_sink_pair_exponent_168_small_boundary_and_cheeger_wall/_index|L13758 (tier 0)]]
establishes floor-tiered no-divergence gates (`P_sink = o(X^1.68)` or
`max W = o(X^0.84)` via KL or exact-rational `L13757(b2)` without Lau;
deep arrival threshold `c < 2.979492...`; `21/32` via `L5432`; linear via
`L13709(c1)`) and the two-way fixed-anchor equivalence `(5)`, proves
zero-import power-saving small-boundary localization `O_eta(X^(1 - d_eta))`
and shallow-load clearing through `5.897423... k` shortcuts, separates clocked
`0.087 k` and strict `0.14 k` `o(X^1.04)` square-sum bounds, and proves the
internal Cheeger kill-gate: arithmetic progressions yield `(11/2592) X`
isolated vertices and `(11/7776) X` zero-conductance sink components, and
deleting the fixed bridge `13 -> 5` inside `C_1(X)` forces
`h(C_1(X)) = Theta(1/X)` relative to the `entropy_route` sections on which
`L13709(c1)` rests (`O(X^(-21/32))` zero-import, `O(X^(-0.84))` on
KL/`L13757`). Consuming
[[theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport/_index|L13769 (tier 0)]]'s
elementary full-horizon ballot counting (`W_m asymp 2^(alpha m) m^(-3/2)`) and
quantitative all-moduli physical transport (`T_*, log_2 D = O_(a,b)(ord_m(2) log(2 m))`),
[[theory/models_computation/tao_power_rate/L13770_all_moduli_l529_synthesis_uac_sinks_and_dirichlet_transfer/_index|L13770 (c) (tier 0)]]
upgrades `L13758` to arbitrary eligible odd APs: `P_A >> X^1.726` on a divergent
orbit directly from `L13757(b1)`–`(b2)` without `log X` loss, deep-arrival cutoff
`c < 3.0315417658...` (AL Table 2.2), same-box linear equivalences
`P_A = o(X^2) <=> P_sink = o(X^2)`, clocked `(log X)^(-3/2)` ballot endpoint
closure (`0.08731...` depth-14, `0.10188...` AL depth-30), and persistent AP
Cheeger bridges across all three carries.
**Closed for global and internal AP Cheeger expansion (`L13758(c2)`,
`L13770(c4)`); stopped on late-arrival common-suffix loads `A_X(v)` past `c k`
and runner-up mass `s_2`.**

### 39. Physical entrance laws, pair fusion, single-class reductions, and operator spectrum

**Idea.** Show that physical first-entrance laws into polynomial pools `I_M`
cannot concentrate on slow/divergent seeds, fuse nearby orbits simultaneously,
or prove full Collatz from upper relative density `1` in one odd residue
class or a spectral gap of the coupled integer transfer operator.
**On file.**
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744 (b) (tier 0)]]
proves simultaneous-time pair fusion `O(sqrt((1 + ln(1 + h))/k))` on `c = +-1`,
full-family equivalence of block-coverage, `6 k`-hit, and pool-entrance gates,
and the `s14` omitted-branch-`13` obstruction (all selected `s14` words omit
`A(13)` and fail cofinal `d_k -> 0`).
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (tier 0)]]
proves zero-import Uniform Absolute Continuity of untimed physical
first-entrance laws on `3x + 1`, `3x - 1`, `3x + 5` (all `D > 0`) and timed
`5x + 1`, pointwise ceilings `k^2/M` and `k^2/[M(log k)^B]`, ternary
`O_A(k^(-A))` descent, quinary `e^(-c_0 k)` nonentry, a 96-row four-map
census, and cofinal half-annulus band equivalence via `L13709(c1)`.
[[theory/models_computation/tao_power_rate/L13757_universal_odd_class_collatz_reduction_and_exact_ternary_lp/_index|L13757 (tier 0)]]
proves the corpus-only universal odd-residue-class full-Collatz reduction
(untimed and clocked `c > (2 - log_2 3)^(-1)`), exact-rational finite-level
KL LP brackets (`X^0.863` at 1-step `3^13` for all three ternary carries,
`X^0.845` at 2-step `3^11`, `5^9` in `(0.464, 0.465)`), ternary limit `1`
via `(83)`, the quinary Haar ceiling `beta = 0.650918...`, retarded
`< 3/4, < 1/2` walls, and anchored `O_k((1 + log X)^k)` barrier. Beside them,
a recorded kill-gate closes coupled TV and Mellin mean-square spectral-gap
arguments: disjoint integer predecessor paths force the TV Fredholm essential
spectrum to equal the entire closed unit disk, and Mellin essential norms
coincide across `3x + 1, 3x - 1, 3x + 5`. Through
[[theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport/_index|L13769 (tier 0)]]
(including proportional-band padding, `3x - 1`/`3x + 5` mirrors, and
all-moduli `5x + 1` transport),
[[theory/models_computation/tao_power_rate/L13770_all_moduli_l529_synthesis_uac_sinks_and_dirichlet_transfer/_index|L13770 (a), (b), (e) (tier 0)]]
removes the `2^a 3^b` restriction across `L13707` and `L13757` (zero Mazur
imports), proves quantitative ballot-saved bidirectional single-AP `L13756`
entrance UAC at identical `(R, M, H, S)` (`0.08846478...` depth-14;
`0.10172927...` / `1.34740608...` AL depth-30), and transfers `L13741`'s uncut
physical moments and unconditional CRT own-length escaping singletons into
every AP.
**Closed for coupled TV/Mellin spectral gaps, `s14` cofinal block coverage,
retarded trees, and quinary LP `> 0.650918...`; stopped on unweighted density
`1` in `I_M` or any single eligible AP `A mod B`.**

### 40. Curved Syracuse phases, positive block kernels, and residue Dirichlet balance

**Idea.** Establish exponential decay of Syracuse characteristic functions on
`Z / p^m Z` (`L1150`, `L1166`) or exclude a `1`-free invariant odd set `M`
via finite-level residue Dirichlet transfer `v_N(s) = P_N(s) v_(p N)(s) + e_N(s)`.
**On file.**
[[theory/models_computation/tao_power_rate/L13759_quadratic_multiplicative_syracuse_decay_and_dirichlet_balance/_index|L13759 (tier 0)]]
proves zero-import elementary exponential decay `<< (1 + m)^2 (2/3)^(r/2)`
(`p = 3`) and `(8/9)^(r/2)` (`p = 5`) for primitive quadratic and
multiplicative Syracuse phases closing `L1166`, together with the sharp
single-row deficit `(4)`–`(5)` and pathwise obstruction, exact-integer
positive ternary kernel ceilings `kappa_2 < 0.046522`, `kappa_3 < 0.051016`,
`kappa_4 < 0.054488`, quinary `m^(-1/2)` obstruction, occupation equivalence
`(6)`, the `3x - 1` `17`-cycle `p = 139` full-group counterexample
(`ord_139(2) = ord_139(3) = 138`), the unit-supported Gauss counterexample
separating curved decay from linear Fourier decay, the exact Dirichlet
transfer with finite positive-dual and full-row-rank `Q - P_N(s)` barriers,
and the unconditional zero-import Component Balance Theorem `(9)`–`(11)`.
[[theory/models_computation/tao_power_rate/L13770_all_moduli_l529_synthesis_uac_sinks_and_dirichlet_transfer/_index|L13770 (d) (tier 0)]]
generalizes these results to arbitrary odd moduli `N` (`3 nmid N` included) and
mixed conductors `3^n m`: exact Dirichlet transfer, full row rank, coherent
lifting `P_N(ker Q_N) = ker Q_(N/3)` / `R^N`, all-AP component balance with
share `2/lcm(2, B)` via `L13756(E3)`, uniform `3^n`-conductor phase decay
`<< (1 + n)^2 (2/3)^(r/2)` independent of `m`, and auxiliary obstructions
(mod-`5` `3x + 5` invariant, trace `13/15`, Gauss floor `1/sqrt(5)`).
**Closed for deducing linear `L1150` from curved decay alone, for quinary
positive kernels, for finite-level Dirichlet positive duals at all odd `N`, and
for auxiliary moduli without a growing `3^n` conductor; stopped on weighted
ternary positive-kernel decay below `kappa_2..4` and harmonic divergence
`D_M(1) = infinity`.**

## Reasons that recur

Each of these stopped several routes. The pages cited above state
them; the barriers of the page of barriers recur in the same way.

- **One integer that a count leaves.** Routes 4, 18, 19. A count
  bounds how many words or starts pass a test, and it does not
  exclude the one start that a positive integer with the word would
  be.
- **The statement is the target.** Routes 3, 5, 11, 29, 36, 37, and
  the reported forms on the page of targets.
- **Bounds stop at a power of the depth.** Routes 19, 20, 21: `L13620`
  shatters `O(d^2)` to `Omega(d^3)` bits on all but `exp(-Omega(d))`
  of plateau words, yet polynomial bounds in `d` still sit far below
  a plateau of `2^(d-6)` blocks.
- **Separate moments stop above one half (and below `1/10` on occupation).**
  Routes 23, 25 (and occupation bounds): `L13590`, `L13607`, `L13608`,
  and `L13610` prove exact universal ceilings, and `L13634` proves a
  uniform finite-`b` Base-2 tilted lower bound, for separated
  single-group moment or Fourier–Hölder architectures.
- **Simultaneous grids and degree-1 Padé stall at `Theta((log_2 t)^2)`.**
  Route 1: `L13616` proves that all-good-octaves counting,
  simultaneous Dirichlet grids, and gridless `d = 1` Padé all break
  down at the squared logarithm.
- **A number of terms that grows.** Routes 2, 24, 27, 30: the tools
  on file have constants that depend on the number of terms, or that
  are not effective.
- **`q > 1` / sign-twin detectors and operator degeneracy.** Routes 28, 32,
  34, 38, 39, 40: detectors that fail to break on `3x - 1`, `3x + 5`,
  `(V2)` rational cycles, or `Z[1/p]` (`p >= 5`) — including `L568` Korobov,
  Inequality A packing/shifted-collision/shell-gate, blind Kummer LLL,
  fixed-degree boundary products, repeated `h = +-1` returns, real-height
  crossing dips, and finite-prime CRT panels — collapse alongside linear
  spectral/conductance degeneracy (TV essential spectrum = closed unit disk,
  internal Cheeger `h(C_1(X)) = Theta(1/X)` relative to `L13709(c1)`'s
  `entropy_route` sections, and full-row-rank `Q - P_N(s)`).
