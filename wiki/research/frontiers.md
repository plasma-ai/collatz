---
name: research/frontiers
desc: |
  A mathematical map of the three open Collatz kills, their held
  reductions, approaches, obstructions, and kernel interfaces.
tags: []
sources: []
created: 2026-09-05T00:40:29Z
updated: 2026-12-24T10:51:36Z
---

# research/frontiers

***

The Collatz conjecture remains open. This page connects precise claims to
research approaches and records the gaps that prevent their composition into a
proof. It is a navigation aid: the owning claim or research page carries the
statement, evidence, qualifications, and verification standing. Read
[[lemmas|the generated claim ledger]] before relying on a tier quoted here.
One claim's row is `grep '^| L527 |' wiki/lemmas.md`; pinned to a revision,
`git show REV:wiki/lemmas.md | grep '^| L527 |'`.
[[research/verification_obligations|Verification obligations]] separates
unverified mathematics and incomplete statement audits from established results.
[[research/leads|The leads index]] lists every leads shelf of the research
collections, grouped by area, by collection, and by the shell or door folder
that holds it.

## Where the problem stands and where to start

The corpus reduces the conjecture to three open claims.
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]
excludes a second cycle. At present-dominated checkpoints,
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]] excludes divergence
with depths tending to infinity and
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]]
excludes divergence with a bounded subsequence of depths.

Two other reductions use tier-0 results. A set is invariant if membership
is the same for $x$ and its shortcut iterate $T(x)$. By
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]], every invariant set has a natural density.
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]] makes this density positive for any nonempty
invariant set, by counting visits to an odd iterate prime to three.
Thus density one for the basin of one would suffice. Also
[[theory/models_computation/tao_power_rate/L13827_product_of_meeting_ratios/_index|L13827]] gives an equivalent product test.
Its limit must equal $4/3$ when the meeting cutoff tends to infinity
first and the cutoff on starts second. Both tests remain open.

The [[research/kills_and_linear_floor/common_wall|common wall comparison]]
asks how fast the least positive start grows for the parity words a
counterexample would need on the routes examined there.
Three forms are the two-block problem at 9/8 (L9960), no pure tower, and
no second cycle. On the first two, counts of sums of orbit states land exactly
on the rate their integer range allows; on cycles the count of near-critical
words falls short of the determinant by a fixed rate, and neither count decides
whether a cycle exists.
[[research/kills_and_linear_floor/critical_rate_tie|The critical-rate page says what is proved at 9/8 and where each route stops]].
[[research/kills_and_linear_floor/tower_and_cycle_ties|The page on towers and cycles says the same for towers and cycles]].
[[research/kills_and_linear_floor/open_leads|The page of open leads gives each lead's statement, standing, first step and stop test, ranked by what is known about each]]:

1. Small sections on the variety of binary orbits (three tests).
2. A power series over F_2 and a six-column amplification.
3. The reference-sum Fourier calculation with a square-root tolerance.
4. Thinning of ties by a two-generator test.
5. Cycles on a single ray: a simultaneous count at one exit.
6. Cycles: a diagonal family of rows with a prescribed label.
7. Towers: the staircase determinant with interior rows.
8. The positivity test on faces.
9. No divergent orbit: a density test over all components.
10. A base-9 phase estimate at the small integers.

Leads 9 and 10 are not ranked against leads 1 to 8.

The rest of this page is the older, longer map; where it ranks routes
differently, the page of open leads governs.

## Six-weight phases and original-source matching

The [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/_index|six-weight endpoint-window sketch]]
retains every original integer source and its ordered phase. Its
[[theory/models_computation/pair_trace/L7787_six_weight_source_tail/_index|uniform source-tail bound]]
proves the first-bit windows and leaves a finite head of sources at every
larger window. The [[theory/models_computation/pair_trace/L7788_height_compatible_matching/_index|exact matching payment]]
keeps preceding source height and positive carry together. The
[[theory/models_computation/pair_trace/L7794_six_weight_bounded_scale/_index|certified sector theorem]]
pays every actual window through scale 64 at every horizon; the uniform
head estimate at growing scale remains open. The
[[theory/models_computation/pair_trace/L7791_six_weight_rate_equivalence/_index|rate theorem]]
identifies the weaker little-o supplier with no divergence at L6000,
without excluding a signed arithmetic proof of that supplier.
The [[theory/models_computation/pair_trace/L7790_six_weight_summary_propagation/_index|formal summary-cone counterexample]]
preserves all parent windows, scalar source cuts and six-step suffix
multiplicities, so those summaries alone cannot supply the induction.
These are author-recorded results. The open
[[theory/models_computation/pair_trace/L7789_six_weight_window/_index|full window bound]]
would exclude divergence at L6000's recorded standing; it is not a proved
pillar or an independently confirmed weaker keystone.

The [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/_index|fixed finite-cut formulation]]
removes the moving-cut obligation at bounded anchors. At L6000's recorded
standing, bounded mass at every fixed cut is equivalent to no divergence.
[[theory/models_computation/pair_trace/L10707_mandatory_even_window_bank/_index|Explicit bounded endpoint shifts give nonnegative banks on arithmetic window regions]],
but their activation is equivalent to exit from that cut. At a hypothetical
divergent source their shifts approach its finite residual center and leave
the critical mass unpaid. The missing link is signed time control of that
mass, not another finite window census. Zero-exit pointwise contraction fails
at cut 44 and time 6; flat singleton Fourier magnitudes do not refute every ordered
corrector. The statements are author-recorded, and the all-depth supplier
remains open.

## Original-source logarithmic mass

The
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/construction|mixed-correlation construction for L528]]
retains one integer source, both endpoints and the separate parity joining.
Its reset identities do not yet pay the whole logarithmic scale bank with
one source allowance. At author tier0,
[[theory/g2_divergence/L4845_original_joining_and_window_controls/_index|complete original sources refute a local joining sign and specified sigma and geometric window charges]].
The geometric witness has no accumulated pair collisions through the tested
cut, so a potential solely of that count cannot repair it.

[[theory/g2_divergence/L4844_ternary_full_pd_completions/_index|Ternary finite-word completions give only a seed-uniform limitation]],
not a restriction on an arbitrary fixed-source allowance.
[[theory/g2_divergence/L4846_coherent_lift_relation_counts/_index|A coherent lift coordinate isolates source-specific relation counts]],
but [[theory/g2_divergence/L4847_signed_coherent_lift_comparison/_index|their resolvent correction can have the wrong sign even at a useful scale]].
[[theory/g2_divergence/L4848_endpoint_phase_curvature_corrector/_index|A bounded potential corrector removes the endpoint harmonic tail exactly]],
leaving the terminal gradient minus the full new-density curvature.
[[theory/g2_divergence/L4849_original_endpoint_curvature_controls/_index|Source9 has a certified positive first harmonic, while an allowed fixed cycle requires persistent curvature cancellation]].
The
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/construction|surviving construction seeks a permanent bound on the complete signed curvature sum]],
coupled to the original odd-terminal equations and separate joining.
Its rational old-density gradient can be approximated with summable
error; the arithmetic payment remains open. Neither a permanent bound
nor exhaustion of this analytic construction is established.

## Complete original-source quotient prices

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/quotient_prices|complete quotient construction]]
retains every nonzero source- and real-image multiple. At author tier 0,
[[theory/g2_divergence/L11090_trace_price_minima/_index|L11090 proves exact distinct real-zero and real-nonzero minima on one trace source]]:
the smallest source-image value need not minimize its full price.
[[theory/g2_divergence/L11091_real_image_generator_obstruction/_index|L11091 also defeats the smallest-real-image restriction]],
with a primitive price below 2 where every unit real image costs at least 13.
[[theory/g2_divergence/L11092_complete_residue_lift_price/_index|L11092 constructs complete residue lifts and retains their source-index cost]].
Neither an index nor a favorable congruence phase pays the actual lift.
The missing input is a cumulative source-conditioned upper bound at
selected growing windows, with the same integer source throughout.
The three literal exclusions and unrestricted-H2 coverage remain open.

The [endpoint account](spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/endpoint_limits.md)
separates the two-adic ordinary-source condition from formal real-tail freedom.
Its exact annihilator and absolute Fourier bounds defeat specified estimates,
while repetition gives a complexity floor without a ceiling for the unknown
ordinary word. These are scoped limits, not an exhaustion theorem for
real, nonlinear, Fourier or certificate methods.

## Record depth, anchored cuts and coherent spatial paths

The [[research/record_depth_duality/_index|record-depth sketch]] splits
boundedness into a logarithmic literal depth estimate at divergent
endpoints and a matching coefficient-three record-rate exclusion.
Both are open; the restricted mechanical family has no proved
coverage theorem for arbitrary wide paths. The native annular route
keeps the original minimum, moving cut and full residues.
[[theory/models_computation/L7968_anchored_cut_windows/_index|Exact exceptional cut windows]]
reduce a coding error to a polynomially bounded original source,
with all-parameter agreement certified only through a finite length.
[[theory/models_computation/L7969_common_cut_pair_survival/_index|Coherent bounded pairs survive arbitrary finite lengths]],
even with a common original cut, so pair size alone cannot supply descent.
The [[research/record_depth_duality/annular_cycles/relative_paths|three-point repair]]
also permits individual critical-square relative cycles. Its tested
continuation composes the actual characteristic block stack.
[[theory/models_computation/L7971_characteristic_relative_return_exclusion/_index|Complete carry kernels]]
exclude relative returns for four fixed blocks at every diameter,
including all powers for three blocks. The
[[research/record_depth_duality/annular_cycles/carry_kernels|open-endpoint interface]]
is exact, but the all-scale compatibility estimate for the mixed stack
remains open. Separately,
[[theory/models_computation/L7970_finite_shadow_good_times/_index|finite shadow selection]]
repairs an analytic step in FAST but leaves the original-integer
arithmetic exclusion unresolved. These results are author-recorded;
no boundedness proof or strict-weakness warrant follows.

## Positive occupation on exact burst states

The
[[research/models_computation/exact_invariants_and_burst_ranks/sourced_occupation/_index|sourced burst-occupation sketch]]
keeps a positive atom at every exact integer fiber. Uniform square
summability of cumulative occupation for its fixed source would give a
strict finite rank, but that bound remains open. The
[[theory/models_computation/L5131_low_layer_transport_resolvent/_index|lowest-layer resolvent]]
is bounded through exact inverse progressions. Nevertheless,
[[theory/models_computation/L5130_no_finite_power_transport_cone/_index|finite power cones fail]]
even after eliminating that layer and assigning different profiles to
the five unit residues. These results are author-recorded, tier 0.
The obstruction concerns bounded transport of the whole cone, not the
fixed source. The proposed repair retains joint sparse support through
high returns and unequal-time mergers of original atoms; its cumulative
bound is open.

[[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|An exact positive-core reduction]]
writes the full source as b_D+(I-L)H with a_D<=b_D<=27a_D and
H in ell1, giving a bounded occupation error independent of time.
The remaining sublinear core energy estimate is still equivalent to
convergence. The auxiliary source reassignment contracts, but
[[theory/models_computation/sparse_transport/L5151_core_return_clock/_index|the actual induced forcing has no fixed smooth envelope]]:
an explicit sparse progression has unbounded incoming ratio. Its
exponent labels and unequal-time mergers cannot be discarded.

## Canonical-rank source elimination and packet exits

The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/_index|positive source-elimination sketch]]
keeps every original atom while ordering merger destinations by their least
integer representative. This admits inverse folds that the reciprocal-source
rank rejects.
[[theory/models_computation/source_elimination/L5250_finite_source_stages/_index|Finite-stage corrections are summable]],
and their residual sources converge in ell1; the limiting mass is exactly
the original mass on nonterminating orbits. Its extinction remains equivalent
to Collatz. The separate
[[theory/models_computation/sparse_transport/L5157_record_charged_transport/_index|record-charged construction bounds all-time correction error]]
without bounding its surviving positive occupation. Neither analytic result
supplies global arithmetic coverage.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_return_payment|The paired-return source sketch]]
retains the original rank while extending the meeting word.
[[theory/models_computation/source_elimination/L5295_guarded_paired_return_payments/_index|Explicit earlier and later incoming sources pay guarded expanding returns]],
and a variable even tail supplies nonempty ordinary-integer families at every
binary reserve. Their occurrence for an arbitrary original unit is open.
A complete three-even-run exclusion through one original's clock 28 is compatible
with its payment at clock 36. Freely combining rank and endpoint induction
orders is circular, and the actual parent edges exclude weights of the form
w*H(i); neither result excludes all guarded longer segments.
[[theory/models_computation/source_elimination/L5296_paired_return_finite_height_bound/_index|A binary short-form argument bounds the specified two-block language through a finite height ceiling]],
but leaves all-height nonvanishing and global assembly open.
[[theory/models_computation/source_elimination/L8722_guarded_quarter_return_absorption/_index|A guarded quarter source survives any finite actual code of the two returns and pays at a specified absorbing exit]].
One cylinder pays R/4 at clock 39 while elementary forward and odd-only
sources do not pay through that clock for any initial reserve i>=14.
Occurrence of the absorbing exit and coverage of its complement remain open.
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/word_surgery|Native word surgery]]
also records the single-edit redundancy theorems and a decisive failure of
universal first-return contraction: both specified expanding blocks are
genuine first returns. The complete local grammar has a natural 3x-1
mirror, so local identities alone cannot supply global sign separation.
The complete original-source supplier remains equivalent to convergence.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_mergers/_index|Guarded later mergers retain the unchanged original price]]:
[[theory/models_computation/source_elimination/L13047_guarded_original_merger/_index|one exact certificate pays the original with parameter 7429+2^2048 and its full binary cylinder]],
despite the earlier clock-zero and two-block exclusions. The universal
guard selector remains open. The
[[theory/models_computation/source_elimination/L13049_native_adjacent_return/_index|unbounded adjacent-return clause]]
has an infinite family on which maximal immediate contraction still
expands, and
[[theory/models_computation/source_elimination/L13050_affine_return_incompleteness/_index|ordinary numerical mergers refute affine-only adjacent-return completeness]].
The complete virtual pure-power bank separation concerns words that stay
native at a negative rational shadow, not positive nonpayment at all
future clocks. These author-recorded results leave numerical cancellation,
guard exits and other originally affordable donors available.


[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/ordinary_bank_reductions/_index|Complete original-bank reductions distinguish short tails, long nonpower payers and later cuts]].
L13052 forces every sufficiently short affordable post-burst merger into
an effective pure power. L13053 supplies a native nonpower payer on an
entire ternary parameter class, with members at every finite binary-shadow
delay. L13055 factors the full later-cut bank through its complete
constant fiber under an explicit even-budget scale condition, permitting
arbitrary odd work. For one fixed positive original, complete banks and
fibers exclude every cheaper meeting through a specified long prefix
with at most 26 extra even steps. Greater even excess and later cuts
remain available; universal pointwise original-price selection and the
arbitrary-source bridge are open.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/power_reference_banks/_index|Complete power-reference banks retain every even allowance and donor clock at the power exits]].
L13112 forces every originally cheaper donor to have odd excess greater
than the source's ternary reference precision; this precision is unbounded
over ordinary members of the family. A finite bounded-excess codebook
therefore cannot supply universal acquisition. For the prescribed remaining
source, L13113 forces the first ordinary reference integer to be at least
10834 and a negative reference denominator to be at least 3^23. Complete
one-even-block repairs and four fixed periodic motifs fail on the stated
small-entry panel. A changing two-wait guard retains a completed finite
first test, but its ordinary-height bound, later-cut acquisition and the
arbitrary-original bridge remain open. These results are author-recorded.

[[theory/models_computation/source_elimination/L13122_nonminimal_joint_lift_bound/_index|Nonminimal joint lifts retain every first wait and force the first odd block of a two-wait payer to be at most 4702]].
Their exact ternary permutation gives no ordinary-height bound across changing
second waits. The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_frontiers/later_fibers|complete later-fiber calculation]]
extends the 26-extra-even exclusion through full source clock N+131081,
without excluding larger allowances or all future cuts.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/terminal_arithmetic|native terminal arithmetic construction]]
pays the entire negative-offset pure-even terminal class and classifies
odd power heads terminating within three odd letters, at author scope
using published Diophantine bounds. Its exact R=1820 witness refutes
a universal second-Pillai-pair repair: the original is unpaid at its
companion deadline while that equation has a unique positive pair.
Effective finiteness at each fixed odd count also prevents a bounded
terminal census from covering all odd power heads under convergence.
The remaining step is original-priced incoming-word coverage at
unbounded changing carries, with the same original's forced bits retained.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_exit_transport|native exit construction]]
retains a complete inverse grammar and an unbounded guarded waiting family
whose unchanged base original literally meets a cheaper power donor.
On a different prescribed positive original, the full2687-clock square
excludes every power endpoint, and an explicit original-dependent inverse-even
budget excludes every incoming word at those cuts. A reflected rational
shadow also rules out every fixed positive constant shift with fixed words.
These author-level obstructions leave later cuts, growing words and changed
leading coefficients open. The remaining supplier must preserve the original
price across actual exits. It also owes the explicit additional target
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/binary_block_survivors|GE_bin's
ordinary positive integer exclusion]]; a complete finite native-lift tree
does not exclude an aperiodic survivor.

[[theory/models_computation/source_elimination/L5252_expanding_packet_families/_index|Literal ternary-power packets defeat every fixed return depth]]
and can exit a complete packet with larger original rank.
[[theory/models_computation/source_elimination/L5251_ternary_power_incoming_barriers/_index|All smaller direct incoming parents are excluded at their starts]].
At the guarded exit,
[[theory/models_computation/source_elimination/L5253_packet_exit_inverse_reserve/_index|a control-cycle potential excludes every smaller-than-original ancestor through the ternary odd reserve]],
with no inverse-clock bound. The theorem leaves later forward meeting words
and the first fractional inverse step open. Retained finite guard trees test
the later-meeting repair but leave unresolved branches; their binary cylinder
weights do not estimate original source mass. These are author-recorded tier-0
results, not a whole-target proof or a weaker keystone.

The first fractional boundary has explicit escapes:
[[theory/models_computation/source_elimination/L5255_two_fractional_head_families/_index|L5255 constructs two contracting incoming families]], but
[[theory/models_computation/source_elimination/L5256_fractional_head_complement/_index|L5256 preserves finite-window complements]].
[[theory/models_computation/source_elimination/L5254_bounded_fractional_excess/_index|L5254 rules out a bounded extra odd budget]] on large original
valuations. At the first unforced meeting,
[[theory/models_computation/source_elimination/L5258_shifted_exit_inverse_reserve/_index|L5258 an affine reserve survives despite v3 of the actual endpoint being zero]].
[[theory/models_computation/source_elimination/L5259_packet_recursion_no_scalar_descent/_index|L5259 refutes a decrease of packet length/free unit and its dyadic-fuel repair]],
while [[theory/models_computation/source_elimination/L5260_shifted_reserve_crossing_heads/_index|L5260 crosses the renewed reserve on another guarded progression]].
The missing step is a selector for the unchanged original unit and its rank
debt; [[theory/models_computation/source_elimination/L5257_fixed_source_incoming_exclusions/_index|L5257 complete incoming-depth-two failures]] locate specific
uncovered meetings.
[[theory/models_computation/source_elimination/L5261_clock_charge_cut_obstructions/_index|L5261 excludes specified odd minus-one and exact negative fractional cut classes at every clock]]
on 75 and 1203195; even cuts and longer fractional heads remain separate.
[[theory/models_computation/source_elimination/L5262_paired_packet_reset/_index|L5262 pays a long unchanged complement at a later packet reset]], and
[[theory/models_computation/source_elimination/L5263_primitive_fractional_packet_head/_index|L5263 pays 1203195 at original clock4 with a primitive fractional head of quotient cost13]].
Their guarded infinite families do not select a guard on every preassigned
source. The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/primitive_selection|primitive selector analysis]]
keeps that complement gap, the general-source bridge, and the exact scope
of its complete finite census. All results remain author-recorded;
original-source extinction is open.

[[theory/models_computation/source_elimination/L5264_rank_aware_inverse_normalization/_index|Rank-aware run normalization]]
is finite at fixed odd depth, but its growing periods are inactive in the
deep regime. Safe bounded-block replacement also has the exact necessary
condition 3^(remaining odds+terminal valuation)<2^(block even count).
[[theory/models_computation/source_elimination/L5267_fixed_precision_pruning_failure/_index|Fixed-precision numerical dominance fails even inside one positive inverse tree]];
this does not compare minima over all alternative continuations.
[[theory/models_computation/source_elimination/L13123_all_continuation_pruning_failure/_index|A complete15-state frontier supplies an all-alternative counterexample to retaining three minima per residue modulo3]]:
its discarded branch pays the original, while every smaller ordinary integer
avoids all nine retained states for all future clocks. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_frontiers/frontier_cover|bounded-odd-depth repair]]
is valid at precision3^D for at most D remaining odd letters, but a useful
all-depth source-dependent bound remains open. Other adaptive selectors are
not excluded.
[[theory/models_computation/source_elimination/L5265_valuation_layered_carry_envelope/_index|Valuation-layered carry maxima give an exact fixed-clock decision]],
and [[theory/models_computation/source_elimination/L5266_two_primitive_rank_paying_families/_index|two uniform primitive families]]
pay 1317690363 at clock 34 and a nonpacket progression through 48127.
The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/inverse_word_selection|remaining successful-row selector]]
must retain ordinary forward payment: 123 has no lower-rank incoming
merger before its first forward payment. Equal-clock/equal-odd smaller
odd values alone fail at 27 at every clock. Variable lengths, unequal
charges and larger values with smaller canonical rank are not excluded.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/even_budget_grammar|complete even-budget minimum]]
retains arbitrary odd work. Greedy saturation fails at every budget on
the progression through 111, and a fixed last-two-position rule fails at
59273317. [[theory/models_computation/source_elimination/L5270_adaptive_shadow_pruning/_index|Adaptive shadow pruning safely compares complete branches]],
with unbounded required shadow width. Restricting siblings to canonical
heads also loses entire incoming classes; using every fiber head gives
[[theory/models_computation/source_elimination/L5274_complete_rank_minimum_grammar/_index|an exact finite weighted grammar at complete return meetings]].
Its unique parent is conjugate to an actual Collatz return map, so
universal strict improvement remains equivalent to C. Fixed parent
horizons and proper monomial valuation/unit heights fail by the actual
integer families in [[theory/models_computation/source_elimination/L5275_parent_descent_barriers/_index|L5275]].
The surviving comparison must retain compatible descendant paths, both
even budgets and the unchanged original rank; persistence alone does
not make its minimum strictly decrease.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_source_words|guarded source-word construction]]
excludes whole-subtree domination by the smaller twin: rank 304 has no
smaller inverse descendant at any budget, whereas its larger twin 608
supplies rank 160 at their common parent. Noncanonical fiber siblings
are essential at rank 11548. Complete inverse-only coverage also fails
on unbounded attained minima in the terminating component; later actual
ancestors remain available. Positive-reference congruences give whole-branch
lower bounds but no supplier. Equal affine constants yield a literal
source-quarter family above twelve larger actual ancestors, with a
legal-suffix repair when the ternary reserve is exhausted. Its odd-count
supports have holes, and fixed-clock endpoint coverage fails for every
uniform horizon. The remaining variable-length transition must keep
the unchanged original rank, all exact supports and changed-unit candidates;
its universal coverage remains equivalent to Collatz.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/arithmetic_repairs|composable arithmetic repairs]]
can turn two nonintegral provisional edits into a native smaller source,
but the displayed all-reserve family already pays by ordinary forward
descent. A single complete run-gadget paying before such descent needs
more than 2^i/37 preceding even steps for initial reserve i>=6.
Freezing the first whole positive gadget blocks the specified half and
quarter equal-constant repairs; overlapping edits remain outside that
obstruction. Rational denominator descent loses the required merger clock.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/interacting_words|overlap and paired-return repair]]
has an exact fixed-fiber decoder, but a native seven-letter seed at rank
32896 never meets its fixed quarter source at equal clocks. Unequal
clocks repair that example and lead to the relation that m and 3m-1
co-orbit, whose universal form is equivalent to Collatz. Exact paired
returns can expand even while the displayed original-rank comparisons
remain unpaid. A fixed block has a finite binary-displacement budget,
yet switching to another actual block recharges that budget arbitrarily.
This excludes the active block's valuation as a global decreasing measure,
not every measure retaining the full original and carry history. The open
construction must control the complete native residual language across
changes of block and preserve the original rank comparison.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_templates|native-template source-selection account]]
adds two exact four-even paying guards, but their complement remains open.
Nine single-center templates, specified two-center words with inner E runs
of length zero, one or two, and the first-cut positive-center language are
excluded at all their exponent parameters on two retained originals.
Two further languages fail at every OOE-block cut of the known excursion.
These conclusions use positive admission-height bounds and exact monotone
least-root certificates, not an all-word search. Larger inner retuning
needs a joint priced selector: its least root is not monotone across total
E work. A relational alternative fails because its donor needs binary
reserve3 whereas the actual companion has reserve1 modulo3. The remaining
supplier must preserve native guards, the unchanged original price and
both clocks; none of these language exclusions is a divergent orbit.
[[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_index|L12433 pays the fixed hard original itself]]
with the cheaper power head 2^(A+63), at post-exit cut 1165. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/exit_coalescence|two-track exit-coalescence account]]
decides such short-clock homogeneous meetings exactly. A complete finite
power-suffix decoder retains literal words and the original price, but
nonnegative carry does not ensure a representation. Positive canonical
pairs with arbitrarily long OOE runs refute a monotone size-plus-defect
potential, and compatible prescribed prefixes delay power-suffix payment.
The unrestricted supplier stays equivalent to Collatz; restricting every
witness to this donor family or to coefficient-zero cancellation would
require an additional theorem.
[[theory/models_computation/source_elimination/L12434_positive_affine_power_obstruction/_index|The positive source 719 refutes a universal affine-zero power-suffix hitting theorem]]:
it reaches 1 but has no such merger at any positive donor exponent or
clock. This does not refute the special packet progression or ordinary
mergers. [[theory/models_computation/source_elimination/L12435_negative_exponent_ordinary_extraction/_index|Negative-exponent suffixes admit an ordinary donor extraction with exact price and clocks]],
but supplying those suffixes remains open, and on the packet family they
require exit clocks greater than A.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/priced_word_selection|counted native word-selection argument]]
extends the short-tail reduction to every canonical donor while retaining
the full original price. Its exact sparse grammar keeps odd counts and
identifies a native positive offset that is not admitted. Retiming produces
another paying progression, but asks for a larger prefix offset at a
shorter deadline and gives no induction. At the ordinary original 27,
[[theory/models_computation/source_elimination/L12714_balanced_word_edit_obstruction/_index|terminal charge excludes every smaller positive balanced-word donor at every clock]];
an affine slope at most one forces deletion of at least 29 odd steps.
[[theory/models_computation/source_elimination/L12716_unbalanced_native_merger_cylinder/_index|A literal 59-to-1 unbalanced merger repairs this instance on a binary cylinder]],
whose guard misses the large-exponent source at both stated entrances.
The known native half-price identity can instead fail the unchanged
original price after an expanding incoming history. The remaining tool
must acquire a native, originally affordable unbalanced edit or numerical
defect cancellation on one fixed ordinary source. Neither bounded tail
catalogues nor the proved pre-reserve shadow minimum supply that tool.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/_index|paired-carry and full-original-bank construction]]
keeps actual integer source decrease while allowing both native clocks.
Strict one-sided residual descent fails at every length on an ordinary
progression; every finite concrete centered pair bank misses other ordinary
inputs; unrestricted rational recentering fails on a terminating-head
5x+1 control. These failures do not exclude other paid originals. A
smaller native OOE predecessor pays the specified t=7429 source, while
the distinct t*=7429+2^2048 preserves its tested binary history and has
no smaller predecessor at clock zero. Its complete inverse trees through
depth 16 at source cuts 0..16 also miss, only within that finite range.
Universal variable-length original-price acquisition remains open.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/source_conditioned_completion|source-conditioned numerical completion account]]
retains further native power and nonpower payers at the unchanged originals.
[[theory/models_computation/source_elimination/L12442_almost_sure_affine_coalescence/_index|Almost-sure affine coalescence]]
gives density-one packet payment, with no assertion for each ordinary
parameter. [[theory/models_computation/source_elimination/L12443_negative_carry_completion/_index|Finite negative-carry confinement]]
instead gives a deterministic ordinary completion at independent clocks,
including a positive calibration that never merges at a common exit clock.
The tested finite region fails at the large source fixtures; restoring a
positive exponent by a new ordinary carry fails the original price.
Selecting a native priced word for each fixed source, through coupled waits,
a certified carry path or another escape, remains open. A packet theorem
would still need a separate bridge from arbitrary canonical originals.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/coupled_suffix_selection|joint suffix and actual half-rank argument]]
retains a positive two-wait guard envelope of measure below 10^-1208;
that measure does not refute coverage of all ordinary parameters. Native
prefix transport consumes the fixed ternary trits, and a Cantor family
refutes a finite-power-limit account of all affine exceptions. Actual
half-rank companions have complete original-price exits and guarded
mergers. A height reduction bounds the entire early negative-cycle donor
family, and positive ordinary packet instances rule out every uniform
numerical exit-tail cap for that family. Pointwise source-dependent
completion and the arbitrary-original bridge remain open.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/carry_and_clock_selection|carry and clock selection account]]
retains an exact carry-aware crossing test and a global comparison at
exponent returns. The latter removes a finite carry bound, but still needs
actual returns or a source-dependent escape argument. An originally priced
ordinary family has bounded carries and arbitrarily large exponent excursions
before its donor reaches 1, excluding a uniform premature completion clock.
A further positive ordinary guard pays after the canonical cycle return;
complete fixed-source lift cutoffs distinguish that inhabited guard from
pointwise selection. Independent cycle laps preserve two nonordinary rational
merger roots. None of these scoped failures excludes changing both native
guards or other actual source prefixes, and the full ordinary supplier remains
open.

[[theory/models_computation/source_elimination/L12457_ordinary_odd_excess/_index|Ordinary odd-count excess characterizes convergence]]:
a bounded lower subsequence of o(t)-t/2 suffices and is necessary.
Relative to a convergent donor, nonconvergence forces a positive linear
lower rate. The required source-specific upper rate remains open.
Convergence does not require returns to the initial relative level:
R328/Q86 converges at full clocks 91/8 while its eventual levels are
10 and 11 rather than 2. A finite bank at the first 34 packet clocks
transports to the low cut and is excluded by L12438; this does not
exclude unbounded parameter-dependent words or later actual mergers.
The formal squared-weight identity supplies a stopped cylinder-measure
bound, not a pointwise donor count or a bounded sum over all forward clocks.

The [[research/models_computation/relational_induction/_index|guarded relational induction]]
uses ordinary-size induction on co-orbiting m and 3m-1, with unequal
clocks and positive smaller calls. Fixed bounded-word catalogues miss an
infinite CRT progression, while unbounded guarded run clauses and mixed
donor substitutions close additional classes. A signed-cycle phase potential
excludes every smaller incoming head within a specified odd-count budget
and reduces bounded extra-odd work to finitely many integer anchors.
Fixed-exit payment fails at an exact all-clock minimum; later meetings
remain possible, and two further physical steps can refill the same run
arbitrarily above the unchanged original source. The open link is a complete
guard argument or decreasing trace condition coupling ternary crossings to
later physical refills. This separate size comparison does not replace a
fixed canonical source rank.

The [[research/models_computation/relational_induction/top_bit_trace/_index|original top-bit trace]]
retains n and h=n-2^floor(log2 n). Its shared-prefix reduction and
head-descent transfer are proved. Complete native source runs and a
budget of two runs per original head-certificate letter give a terminating
checker; the open B2 boundary must still exclude unpaid terminal states.
One run per letter fails at (27,11), while two runs with an arbitrary
smaller head fail at (27,5). A certified recharge after the true split
refutes both the sum and the maximum of two fixed-center valuations.
The remaining opportunity is a global relation on the complete original
carries; the finite passing B2 domains supply no universal bound.

The [[research/models_computation/relational_induction/refill_calculus/_index|refill-and-crossing repair]]
has three uniform smaller-head clauses and exact residue/carry decoders.
Five refills force a negative auxiliary anchor, but actual integer examples
refute sign-only singular closure. At one expanding compound residual,
every nonpositive head anchor is excluded at all incoming clocks and ternary
depths for r>=76. Complete two-odd-run tests also leave actual sources
uncovered. The positive-anchor and more interleaved-word sectors remain
open; the declared bounded crossing screen returns only inherited clauses.
A sufficient anchor bound or recursive trace, rather than a larger table,
is the missing input.

## Primitive shadows and literal packet costs

The
[[research/models_computation/exact_invariants_and_burst_ranks/rational_shadows/_index|rational-shadow sketch]]
has exact positive odd-step credit, but its full switching budget at
each fixed integer remains convergence-equivalent and open.
[[theory/models_computation/L5116_primitive_shadow_accounting/_index|Primitive anchoring gives no cancellation]]
for a nonintegral local shadow; its evaluated odd cofactor is unchanged.
Real return centers fill an interval, and a fixed-source compactness
relaxation fails when it drops literal word membership.

Keeping the word does not yield uniform waiting periods:
[[theory/models_computation/L5117_literal_unpaid_packets/_index|any finite return tail can be unpaid below any fixed prefix]]
after one adjustable long return. Each finite packet belongs to one
positive integer, but that integer varies between packets.
[[theory/models_computation/L5118_subunit_logarithmic_rebate_failure/_index|Every subunit logarithmic height correction fails]],
and [[theory/models_computation/L5119_unit_logarithmic_rebate_counterexample/_index|a compressed integer witness defeats the normalized coefficient-one bound]].
These author-recorded results leave arbitrary fixed-source budgets and
coefficient-one corrections with an arbitrary constant undecided.

The finite-horizon alternative has a separate exact obstruction:
[[theory/models_computation/L5142_finite_core_window_counterexample/_index|complete integer windows refute the rate-three supplier G3]],
with gain 526>516 at 16408062403. The distinct endpoint rank drop
survives at these witnesses, so neither that open assertion nor the
whole conjecture is refuted by the rate failure.

## One proportional-gap tape: index versus ordinary escape

The [[research/spine_potential/g1_tower_kill_l527/proportional_gap/_index|proportional-gap calibration]]
asks whether one positive integer can realize the entire word with
$d_i=10+i$ and $g_i=\lceil3(11+i)/10\rceil$. Its source-ideal and
local multiplicity argument gives a useful complete image-index
upper bound at author standing. Its odd-saturated image has exact
integral lifts and bounded excess dyadic index. These conclusions
leave ordinary escape open: an independent pair's cofinal margin is
equivalent to irrationality of the compatible bank, and bounded
dyadic excess alone has an integer-root countermodel.
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/failures|The precise failure log]]
also distinguishes the lost ternary guard, the failed direct dyadic
transfer of the local norm proof, and the restricted field-syzygy
product-formula bound. The source-dependent shape and real-slab
criteria remain live sufficient routes; no exclusion of this tape,
all $X_{1/10}$ words or L527 follows yet.

The [[research/spine_potential/g1_tower_kill_l527/proportional_gap/fixed_window|fixed-depth boundary construction]] gives
short null directions and fully paid integral lifts. Its cofinal second
minimum remains open. [[theory/g1_tower/L3686_proportional_gap_fixed_rational_barrier/_index|A fixed rational-function recipe cannot supply positive cofinal margin]],
under its explicit Subspace Theorem premise; growing degrees and arbitrary
integral reduction are outside that obstruction. The
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/reverse_pade|growing-degree contact repair]] is tested through
its exact remaining full primitive-height gap. None of these finite
negative tests is a cofinal impossibility theorem.


The [[theory/g1_tower/L10546_proportional_gap_quotient_layers/_index|L10546 exact source quotient layers]] and
[[theory/g1_tower/L10547_proportional_gap_source_divisors/_index|L10547 two A-null field bands]] narrow the shape question but leave
integral A-lift gluing open. [[theory/g1_tower/L10548_proportional_gap_scalar_exponent_barriers/_index|L10548 bounds two failed scalar-exponent reductions cofinally]].
The [[theory/g1_tower/L10549_proportional_gap_mixed_source_interpolation/_index|L10549 actual mixed-source product congruences]] retain the A
correction and all collision multiplicities. A field interpolation basis is
not automatically an integral source basis: [[theory/g1_tower/L10550_proportional_gap_integral_interpolation_price/_index|L10550 prices its complete index and original A-image loss]].
The [[research/spine_potential/g1_tower_kill_l527/proportional_gap/integral_interpolation|tested integral-interpolation repair]]
still needs a source-specific Bezout coefficient, degree and matrix-completion
bound. Finite line costs, Taylor shears and pivot tests do not refute all
such constructions. The same original integer bank remains essential to
the conditional final contradiction.

The [[research/spine_potential/g1_tower_kill_l527/proportional_gap/scalar_output|complete scalar output quotient]]
removes irrelevant field characters while retaining the original norm.
[[theory/g1_tower/L10558_proportional_gap_scalar_vertical_content/_index|Paid cyclic jets and scalar determinant content]]
give an all-prime vertical interval and a useful ordinary volume bound.
Pure dyadic saturation is false at order 18. Volume and the two-sided real
metric still admit an integer-root model; the actual HNF phase is essential.
[[theory/g1_tower/L10560_proportional_gap_scalar_shape_supplier/_index|The cofinal scalar shape supplier remains open]],
and [[theory/g1_tower/L10559_proportional_gap_projected_polynomial_lift/_index|the projected polynomial lift is finite]].


For the same tape, [[theory/g1_tower/L10572_proportional_gap_paid_taylor_deflation/_index|a dyadic coefficient staircase pays the first Taylor order and height]]
of a cheap nonzero formal scalar output. Two independent first pairs,
or one separately certified nonzero bank value, are still needed.
[[theory/g1_tower/L10573_proportional_gap_formal_null_family/_index|Cheap nonzero formal-null inputs]]
defeat homogeneous-counting escape, and an actual second-jet example
loses the original-bank precision. The
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/taylor_quotient|value-selection sketch]] keeps both failures
and its tested two-input repair. Separately,
[[theory/g1_tower/L10571_proportional_gap_endpoint_null_block/_index|endpoint source relations refute the rank-95 minimum bound]];
the complete rank-55 quotient's value bound remains open in its original
metric. These are auxiliary author results, not a fixed-tape exclusion.

[[theory/g1_tower/L10574_proportional_gap_real_first_pair/_index|An explicit real first-pair bound]]
now pays the real remainder for this same direct source deformation, while
a bounded-digit counterfamily blocks a generic radial value inference.
[[theory/g1_tower/L10575_proportional_gap_two_theta_constraints/_index|Separate theta conditions]]
exclude low scalar degree at five specified orders, without a cofinal
normality conclusion.
[[theory/g1_tower/L10576_proportional_gap_flat_output_consumer/_index|A flat initial scalar block with a nonzero integer constant]]
would supply the required nonzero bank value if its full integral input
price were subquadratic. Its actual finite witnesses and rational affine
feasibility tests leave that uniform price open in
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/real_selection|the source-specific selection sketch]].
[[theory/g1_tower/L10577_proportional_gap_flat_denominator/_index|An actual-source denominator rules out a globally constant cheap output]],
while the finite-gap supplier survives.
[[theory/g1_tower/L10578_proportional_gap_coordinate_flatness/_index|A fixed-cost coordinate chart]]
preserves that supplier and removes the tested large-prime shift torsion.
[[theory/g1_tower/L10579_proportional_gap_integral_flat_kernel/_index|The full finite integer kernel and its constant images]]
do not yet bound a cofinal nonzero-constant representative; the remaining
joint height estimate is stated in
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/integral_selection|the integral-selection sketch]].

[[theory/g1_tower/L10580_proportional_gap_flat_lattice_scale/_index|Uniform coefficient scaling]] gives many short homogeneous flat vectors,
while [[theory/g1_tower/L10584_directional_constant_price/_index|the constant-relevant dual span]] retains the missing nonzero-class price.
[[theory/g1_tower/L10581_proportional_gap_sparse_flat_tail/_index|Sparse-tail cancellation]] cannot pay a subquadratic constant;
[[theory/g1_tower/L10582_proportional_gap_terminal_flat_tail/_index|a terminal block of linear width]] forces zero output instead.
[[theory/g1_tower/L10583_proportional_gap_full_flat_price/_index|The complete finite flat-lattice bounds]] leave the cofinal full-tail
supplier open. The repair must preserve the complete scalar image and
its coefficient contact rather than interpolate an arbitrary small output space.

[[theory/g1_tower/L10585_proportional_gap_homogeneous_covering/_index|Full homogeneous spanning]]
gives a covering upper bound without a small saturation-index hypothesis,
while retaining the entire constant-layer cost. Its two exact rational
source profiles supply no uniform integer height theorem.
[[theory/g1_tower/L10586_proportional_gap_minimum_class_lift/_index|A finite minimum-constant lift]]
has negative original-bank margin, and
[[theory/g1_tower/L10587_proportional_gap_low_block_derivative/_index|an actual low-block derivative counterexample]]
loses the original-bank precision. The joint cofinal nonzero-class price
remains open.


## Fixed original annuli and full-unit corrections

The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/_index|least-bad
adjacent-pair argument]] keeps one original finite annulus. Its missing
cumulative signed payment is convergence-equivalent; first-descent
censorship preserves the least bad edge but does not bound the surviving
energy. The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/full_unit_transport|full-unit
transport analysis]] distinguishes the finite landing payment from its
unproved prefix bound and derives a finite polynomial horizon estimate
with the original weights. It does not extend that estimate to every
horizon of one fixed annulus.

[[theory/models_computation/pair_trace/L1410_near_return_chains/_index|Near-return
chains]] exclude locally controlled subcubic-log landing corrections even
with arbitrary valuation and fixed-modulus dependence. Uncontrolled
oscillation and growing-depth arithmetic data are outside that theorem.
The same research analysis shows that an error proportional to the square
root of the predicted survivor count could force integer extinction;
no such arithmetic estimate is proved. The larger and surviving windows,
the initial-to-time stopped bound, and the quantitative surplus bound
remain open at their stated scopes.

[[theory/models_computation/pair_trace/L1411_cubic_landing_counterexample/_index|A
certified very close near-return]] refutes the concrete landing correction
8(log x)^3. An
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/arithmetic_profile|explicit
multiplier-gap profile]] pays the canonical chains, with a conditional
general payment retaining the actual additive carry. It does not bound
every prefix. The full-unit analysis also tests the tail route against
sign reflection: Fourier magnitudes are identical for the sign control,
and finitely many low frequencies lose its persistent one-integer
oriented difference. An estimate keeping the full modulus, sign and
original small positive interval remains open.

The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/conditioned_tail_transport|growing-depth
transport]] retains those phases but has increments of both signs.
Its exact affine height cutoff removes starts that the multiplier-word
majorant still counts after descent. The remaining input is an
arithmetic estimate for the joint residue and cutoff on one original
interval, not a claim that the exact counting identity proves decay.

The direct odd-orbit
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/_index|annular finite-window construction]]
also retains one original integer and complete exit addresses. Its
positive-defect summability criterion is convergence-equivalent.
The rate-three supplier L5009 is refuted by actual integer windows;
the rank suppliers at coefficients 8 and 16 remain open. L5012 proves
a uniform necessary word-information bound using the absolute unit
carry, but that bound does not count low positive integer residues.
L5013 gives a compact coherent rational failing word defeating every
primitive local-period height certificate, even after real horizon and
rank localization. Exact modular inversion excludes that particular
cylinder. A uniform estimate linking the literal carry polynomial to
its least positive representative remains missing; the scoped failure
does not exclude all unbounded arithmetic corrections.


Within the exact original-source construction,
[[theory/models_computation/annular_gluing/L5726_exit_height_descent/_index|a larger first exit refutes ordinary-height descent]]
even after the first rank comparison fails.
[[theory/models_computation/annular_gluing/L5725_affine_profile_closure/_index|Long literal runs and delayed runs defeat the stated affine local profile majorants]].
These do not rule out every arithmetic source-height induction:
[[theory/models_computation/annular_gluing/L5724_critical_support_bounds/_index|critical-support inequalities bound the incoming source and depth for each fixed integer support]].
[[theory/models_computation/annular_gluing/L5730_signed_shell_envelope/_index|Signed reverse-shell envelopes]]
combine the actual endpoint profile with the original binary source cell;
[[theory/models_computation/annular_gluing/L5731_two_anchor_exclusions/_index|two fixed critical anchors are completely excluded]].
The [[theory/models_computation/annular_gluing/L5732_rational_integer_anchor_failures/_index|same-anchor rational failures]]
and [[theory/models_computation/annular_gluing/L5735_greedy_reverse_dominance/_index|greedy reverse-tree counterexample]]
require retaining both arithmetic ends.
The remaining
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/critical|uniform critical-cell cover]]
must control the unbounded family of actual profiles and original horizons.
The [[theory/models_computation/annular_gluing/L5737_first_crossing_anchor/_index|first-crossing normal form]]
reduces its common gain to 4 through 12 and shares one actual profile across
all pre-anchor failed comparisons. A
[[theory/models_computation/annular_gluing/L5736_finite_anchor_profile/_index|finite valuation budget]]
constructs every envelope without assuming convergence. The
[[theory/models_computation/annular_gluing/L5740_carried_horizon_transport/_index|failed native-horizon reset]]
leaves an unbounded overhang in the attempted decreasing-height induction;
the [[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/closure|closure analysis]]
records the precise joint-residue and carried-horizon gap. Finite anchor
exclusions do not supply the uniform conclusion.

## Positive-source inverse height and conductor precision

The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/_index|inverse-height attempt]]
retains both the full endpoint conductor and a bounded ordinary positive
source. At author standing,
[[theory/spine_potential/L1542_positive_source_height_envelope/_index|L1542 identifies the Bellman envelope with the minimum over actual sources]];
its escape remains equivalent to no divergence, and its universal positive
increments are only summable. The tested harmonic and doubling-horizon
unit-payment repairs fail on source 27.

[[theory/spine_potential/L1543_finite_positive_inverse_spectrum/_index|L1543 proves fixed-endpoint bounded-cost inverse spectra are finite]],
so increasing the odd count at that fixed endpoint does not supply a
bounded-cost gain. Meanwhile,
[[theory/spine_potential/L1544_inverse_conductor_obstructions/_index|L1544 preserves optimality through arbitrarily large capped conductors at prescribed lifted prefixes]]
and gives positive ternary approximations with small coefficients but
unbounded displayed source costs. The global coefficient minimum is not
lower semicontinuous at endpoint 2. These obstructions leave open a gain
at a later actual endpoint with bounded physical source and unrestricted
odd count; they do not exclude every inverse-word construction. Cycle
exclusion remains a separate obligation.

## Positive-density convergence and the remaining starts

[[../library/mazur_2026_positive_density_log_time/theorem_1_1|Mazur's Theorem 1.1]]
provides an explicit positive lower natural-density set of positive integers
reaching 1 within (523/50) log n ordinary Collatz steps, with natural logarithm.
The corpus statement is
[[theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715]]
(tier 2): it carries a Lean kernel proof of its declared statement on the
standard axioms and an independently graded whole-statement fidelity audit,
whose constant correspondence rests on independent symbolic comparison rather
than a kernel certificate. The
[[../library/mazur_2026_positive_density_log_time/_index|source card]] separates
the paper statement from the formalization's retained warrant; no corpus claim
acquires a stronger tier from this import.

Write R for the set of positive integers reaching 1 under the ordinary map C,
and c > 0 for L715's density constant. A corpus consequence is
[[theory/g2_divergence/kl/L716_sw_positive_density_second_basin/_index|L716]]
(tier 0, conditional on L715): in the two-track witness S_W of L49 and L99, the
basin B2 of the planted cycle {5, 10} equals 5R and has lower natural density
at least c/5, and the first basin's condition is L99's root-4 floor, so S_W
meets both literal Q(KL) basin conditions of
[[theory/g2_divergence/kl/L101_kl_question_routing/_index|L101]] at every K >= 2
and at K = infinity. L716 transports only the reaching-1 set and forgets the
clock; it is not a logarithmic-time statement about S_W. The KL-grade
backward-counting axioms therefore admit a second attractor with a
positive-density basin in a relabeled model, not a second attractor of the
genuine map.

Mazur's construction is a useful input for studying inverse histories with a
time bound. One possible research direction asks whether its favorable histories
admit an arithmetic transport or covering argument reaching prescribed starts;
the [[../library/reading_routes|reading routes]] place that question alongside the
earlier density and inverse-tree literature. Such a bridge remains to be proved.
The same author's
[[../library/mazur_2026_positive_lower_density_predecessors/_index|predecessor-density note]]
(claims checked; unrefereed; its Lean development not built here; recorded on
[[problems/collatz/collatz_conjecture/claims/2026_09_06_mazur|its claim page]])
reruns the construction from a seed reaching any target not divisible by 3,
without the clock or effective constants. Its corollary makes the starts that
never reach 1 either none or of positive lower natural density: a nontrivial
cycle or a divergent orbit would be met by a positive density of starts, and
convergence to 1 on a set of upper density one would prove the conjecture. That
is a criterion, not progress on either horn: the density-one premise is open,
and a zero-density statement about the starts that never reach 1 would be as
strong as the conjecture if the corollary holds.
Positive density alone closes neither the cycle target nor either divergence
horn below. A second Mazur paper,
[[../library/mazur_2026_natural_density_log_time/theorem_1_1|natural-density almost-bounded orbits in logarithmic time]]
(claims checked; proof not verified; no corpus claim), gives natural density
one for descent below any f(N) -> infinity within C_Coll log N raw steps,
C_Coll < 436; it does not reach the fixed target 1, and neither bridge above
follows from it.

For odd starts whose Syracuse minimum exceeds $K$, the upper logarithmic
density is $O(K^{-781/10000})$ by
[[theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/_index|L13708(a)(iii)]] at tier 0.
See the [[research/models_computation/tao_power_rate/_index|partial summation argument and the separate joint mixing question]].
[[theory/models_computation/tao_power_rate/L1150_twisted_mixing_power_density/_index|L1150's conditional argument]]
gives a power bound with an unspecified positive exponent from exponential
joint offset-size mixing through finite CRT coarsening and supported
Gaussian renewal. The uniform phase estimate
remains open; no predecessor-density premise is imported into that argument.
The retained results are author-recorded, tier 0.

Two possible shortcuts have exact limits:
[[theory/models_computation/tao_power_rate/L1164_height_transfer_countermodel/_index|height transport with linear Fourier energy]]
permits nonexponential peaks, while
[[theory/models_computation/tao_power_rate/L1165_passage_operator_obstruction/_index|growing first-passage tests]]
retain polynomial primitive responses and almost disjoint fine-input rows.
Neither is a counterexample to the actual mixing or density target.
The remaining estimate must retain actual common-frequency phase
compatibility, jointly charge prefix marks and late traps, or use new
structure of the particular bad basin.

The [[theory/models_computation/tao_power_rate/L1167_joint_fourier_rate_ceiling/_index|conditioned-height ceiling]]
limits a joint exponential rate to I(log_2 3), approximately 0.05497947.
The [[theory/models_computation/tao_power_rate/L1168_reached_energy_observation/_index|reached-energy identity]]
reduces a possible proof to an open late-phase observation and gives a
necessary actual-state profile if mixing fails. The
[[theory/models_computation/tao_power_rate/L1169_coherent_early_heads/_index|early-head family]]
prevents demanding that energy decay too soon. These are author-recorded
results. This approach still lacks a positive uniform mixing exponent.

The [[research/models_computation/tao_power_rate/conditional_entropy|exact-size entropy formulation]]
keeps a positive quantity equivalent to joint exponential mixing.
Its possible entropy exponent is at most about 0.03939.
Positive packets preserve the actual size and lower-residue marginals
while defeating generic fixed-block contraction, so the remaining
estimate must use the actual fine field. A uniform composition-window
bound above the entropy threshold is a sufficient open supplier.

The [[research/models_computation/tao_power_rate/quotient_core_bounds|actual quotient-core continuation]]
keeps one inherited frequency after two long entries. An
[[theory/models_computation/tao_power_rate/L1181_fixed_height_core_restart/_index|exact endpoint restart]]
reduces its conditional complex estimate to a single remaining-height
band; finite certificates give no uniform rate. The
[[theory/models_computation/tao_power_rate/L1180_shadow_return_counterexample/_index|deep shadow-return family]]
refutes a local positive white-fraction estimate. Whole-chain mixing
remains open. These results remain author-recorded.

The constant for positive-density convergence to one is a separate question.
[[research/g2_divergence/positive_density_constant/_index|The explicit-constant attack traces each exponential level of the known constants]].
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]] gives at least
$\lfloor N/2^{2^{32}}\rfloor$ odd starts $x$ in $(N/4,N)$ reaching
one within $3\ln x/\ln(4/3)$ ordinary steps for every positive integer
$N$ (tier 0). At the slightly longer deadlines of
$10.42818\ln x$ ordinary steps and $3.47606\ln x$ odd returns,
[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|L14009]] (tier 0) gives at least
$\lfloor N/2^{26102}\rfloor$ odd starts in $(N/3,N)$ for every
positive integer $N$ under the starting deficits, adaptive transfer,
binary likelihood and visit pack hypotheses. With the central mass and prefix shape in place of
the pack, the limiting argument gives density above $2^{-25908}$ for
visits to one. The two-test version gives exponents 42802 and 42608,
respectively, under its own hypotheses.

A separate route via Lau's bound remains of interest.
Lau's D_A = 2^(2^(2^163)) (claims checked; proof not verified) spends
two of its three levels on a full residue period of seeds, a cost that Shaik's
root pool also pays. The attack reduces the seed for the target 1 to an
averaged coverage bound for the backward tree with letters at most 6. That
bound is weaker than full coverage, which is checked for residues mod 3^K with
K <= 4; with it, a double tower would remain.

## Sharp prefix survival and arithmetic descent

The
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/_index|sharp-survival argument]]
gives author-recorded proofs of
$N_3(k)=\Theta(k^{-3/2}r^k)$, $r=2^{H(\log_3 2)}$, and the
corresponding independently defined fixed-weight order. Its exact
positive-word generating identity preserves the strict boundary and the
length/weight distinction. The
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/fluctuations|phase profiles]]
show why neither normalization has a single constant prefactor; the
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/renewal_profiles|renewal endpoint law]]
gives a weighted total-variation error, the optimal $e q^e$ limiting tail
with $q=(1-\log_3 2)/\log_3 2$,
and an exact interpretation of both phase profiles through strict and
non-strict height potentials. Its
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/positive_walk_toolkit|direct positive-walk proof]]
retains the translated lattice, specified starting height, and a uniform
endpoint remainder. The critical exponential moment has order $k$.
The
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/phase_transfer|first-crossing transform]]
also connects the phase profiles directly, retaining left limits under
reversed phase orientation and the empty-seed correction. Its
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/residual_life|conditional failure law]]
has an exact residue-extension interpretation, but high-excess cylinders
refute a decaying continuation bound uniform over individual prefixes.
The two-height local estimate restores the sharp order on each bounded
height range, with its height dependence explicit.
The
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/effective_bounds|effective refinement]]
supplies explicit constants and the all-length floor
$N_3(k)\ge(193/100)^{k-23}$, with exact finite certificates for its
upper bounds and a proved recurrence bootstrap.
These conclusions retain author standing; the inherited L47/L492/L497
certificates confer no independent verification on them. L47 and L497 read
tier 1 by the acceptance records under their cards'
`evidence/verify/refutation_review/`; L492 is author-recorded at tier 0.

The
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/arithmetic|affine interface]]
uses L328's effective irrationality bound to control the additive carry
at a first coefficient failure. It also identifies the unique extremal
word, giving an exact finite threshold calculation without L328.
It bounds starts up to $X$ which never
descend below themselves by
$O(X^{H(\log_3 2)}/(\log X)^{3/2})$. The counted set is defined by
comparison with each start's own value. Residue positions and compatibility
with a fixed positive integer remain necessary for an all-orbits argument;
positive $3n-1$ cycles exhibit the information absent from the counts.

The source account's exact v2.1 page reconciliation and the research
argument's independent scrutiny remain separate obligations. Optimizing
the effective constants and constructing finite-ladder comparison bridges
remain possible refinements. An unrestricted excess-ladder norm is $2^k$ at horizon $k$,
so it cannot be identified with the boundary-seeded rate $r<2$.

## Nonlinear reserves on literal mixed-radix profiles

The [[research/models_computation/nonlinear_divisibility_reserves/_index|joint reserve sketch]]
seeks a natural rank using actual source/quotient divisibility and growing
height profiles. [[theory/models_computation/L9890_bounded_degree_count_obstruction/_index|L9890]]
author-excludes uniformly bounded-degree recovery of fixed synchronizing-DFA
counts, including arbitrary local coefficients and finite tuples. Its analytic
proof requires asymptotic cross-covariance decay, not independence at one
halving. [[theory/models_computation/L9891_finite_lattice_obstructions/_index|L9891]]
separately excludes a specified nonlinear 256-coordinate lattice repair by a
literal return. [[theory/models_computation/L9892_profile_gram_obstruction/_index|L9892]]
gives a positive definite native Gram increase through width twelve, ruling out
the stated local/unsigned-profile dependent PSD kernels.

[[theory/models_computation/L9893_complete_window_odd_lift/_index|L9893]]
proves exact complete-window transport and an actual odd-run lift that pays
every odd edge. [[theory/models_computation/L9894_window_moment_balance/_index|L9894]]
and [[theory/models_computation/L9895_finite_peak_cone_obstruction/_index|L9895]]
exclude the additive width-one/two moment family and the explicit 65-filter
peak cone by 21 and 53 native paths. The wider natural peak filter (0,3,1,0)
at q=33,p=0 defeats both certificates, but
[[theory/models_computation/L9897_composite_profile_dominance/_index|L9897's different literal paths]]
obstruct the stated monotone profile and signed-peak classes, with an
explicit qualification for finite height exceptions.
[[theory/models_computation/L9898_separable_energy_hinge_obstruction/_index|L9898 excludes all separable energy thresholds]],
while mixed pieces [v0 HQ0+v1 Q1+v2 H^3]_+ escape both exact balances.
[[theory/models_computation/L9901_mixed_piece_finite_construction/_index|L9901 gives a natural 384-term finite fit and its native counterexamples]].
The live [[research/models_computation/nonlinear_divisibility_reserves/joint_energies/_index|joint-energy construction]]
requires a sign-sensitive bound on the actual common-trunk cross term
identified in [[theory/models_computation/L9899_common_trunk_energy_transport/_index|L9899]].
[[theory/models_computation/L9900_paired_terminal_state_domain/_index|The complete terminal-state relation]]
does not supply independent energy or valuation realizers. These are
author-recorded results, not a Collatz proof or a claim that the
construction gap is strictly weaker than the target.

The [literal switching tests](models_computation/nonlinear_divisibility_reserves/joint_energies/switch_reserves.md)
exclude specified natural gradient and contrast cones, while general
adjacent readouts remain open. For the separate native two-block language,
[[theory/models_computation/L9906_bounded_switch_source_height/_index|L9906 gives an ineffective source-height law at each fixed switch bound]]
and [[theory/models_computation/L9907_integer_switch_clock/_index|L9907 gives all-edge signed integer clock payment]].
The [remaining arithmetic input](models_computation/nonlinear_divisibility_reserves/joint_energies/switch_arithmetic.md)
is a lower bound uniform as the number of switches grows. Neither result
excludes the aperiodic language or constructs a full unit rank.

[[theory/models_computation/L9916_odd_core_rank_normalization/_index|Lossless odd-core normalization]]
pays all halving by identity. The
[[theory/models_computation/L9924_paired_reserve_counterexample/_index|149-term signed paired list fails at 541->203]],
without negating its stated finite test. The
[[research/models_computation/nonlinear_divisibility_reserves/finite_windows/_index|finite orbit-window construction]]
has a proved natural lower bound and quartic upper bound, pays all
shorter-image cores, and retains exact quotient-tail domination as its
unproved all-input step. Global payment is exactly global score-peak
capture, not stopping inside each source window. The
[[theory/models_computation/L9926_finite_successor_local_obstruction/_index|joint fixed-successor obstruction]]
excludes arbitrary functions of finitely many actual q/H/valuation
records, including finite natural lex tuples. It does not preserve full
Q2 or growing-depth orbit readouts. All three native block exclusions
and their separate signed/Newton floors remain open; the window's
explicit block-prefix bounds are only conditional consequences.

## The reduction and its kernel interfaces

[[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315]] is tier 2:
`CollatzConjectureC` is equivalent to the conjunction of
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]] (no nontrivial
shortcut-map cycles) and the complementary divergence horns
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]] and
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]]. The
no-divergence shell
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]] is the face the
two horn kills conjoin to in the kernel assembly. These four
kill claims are open and have no tier. Their Lean statement declarations
provide exact interfaces; they are not proofs of the kills.
[[research/kills_and_linear_floor/_index|The kills-and-linear-floor synthesis folder]]
tracks the three kills alongside the linear floor for even steps,
covering
[[research/kills_and_linear_floor/barriers|barriers and structural ceilings]],
[[research/kills_and_linear_floor/routes_tried|the routes tried]],
[[research/kills_and_linear_floor/open_statements|open statements]],
and [[research/kills_and_linear_floor/next_steps|ranked post-barrier next steps]].

The kernel-declared structural results provide the following entry points.
Each carries a `Collatz.L<n>.claim` declaration that passes the axiom audit;
the ledger links each to its card and records its tier.

| Claims | Role |
| --- | --- |
| L1, L2 | C/T cycle bijection and exact shortcut-cycle equation |
| L24, L25 | Windowed-descent schema and reaching-one map bridges |
| L142, L153 | Syracuse wedge price; offset-sum telescope and lattice dichotomy |
| L175 | Windowed-format infeasibility ceiling |
| L212, L213 | Chain structure, realization tower, and last-letter shift |
| L244 | First-letter valuation dichotomy |
| L260, L261 | Periodic-schedule rigidity and continued-fraction ladder separators |
| L315, L375 | Three-kill reduction and C1 kernel package |
| L582 | Every finite nonzero word has a convergent completion |
| L683 | Reciprocal sums converge on divergent orbits (FLOOR) |

[[research/spine_potential/reaching_one_iff_kills_l315/outside_surveys_given_start_counts|Two surveys of outside mathematics found nothing that helps finish the conjecture or one of the three kills when a count of exceptional starts is granted, and nothing that helps prove a count; the page lists the nearest misses by claim]].

## G0: no nontrivial cycles

The [[research/g0_cycles/source_context_carries/profile_selection/_index|normalized
profile and repeated-return sketch]] has a complete fixed-count decision
tool, but still lacks an ordinary existence theorem. Author-tier-0
L13140 tests two all-shift triple constructors on seven native sources.
L13141 covers every smaller same-count native target by bounded normalized
heights and exact min-plus transfer. L13142 repairs a binary obstruction
with height two and a peaked obstruction with a nonpeaked profile.
L13143 excludes arbitrary all-two padding on two specified native sources.
L13144 gives exact native one-lap minima and thirty-nine smaller returns
at two through four laps, with every new determinant paid in full.
The ordinary supplier must jointly pay the sum and difference congruences,
including the new plus modulus, and leave the stable height range if it
needs a new carry period. This supplier remains L526-equivalent, with no
independently confirmed weaker keystone.

The [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_separation|integral Pell-junction approach]]
separates classification from actual cyclic extraction. L10642's matched
separation and L10643's finite parameter bound are provisional author results
without independent examination; L10644 classifies two numerical pairs.
The [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/return_arithmetic|source repairs]]
have exact limits: L10646 permits all-fundamental ordinary representatives
of every finite repeated itinerary, L10647 makes reduced return norm ideals
automatic even for nonordinary rational cycles, and L10648 rules out mixing
distinct fundamental row units by monomials. These results do not forbid a
nonlinear consequence of exact ordinary return. L10650's uniform conductor
gap closes single adjacent swaps as a descent operation. Longer block
commutators escape that obstruction but still need an ordinary source
selector, complete conductor payment and strict minimum decrease.

The [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/integral_lattice|integral-module repair]]
passes saturation and independence through degree eight at the matched and
unequal fixtures. Weighted bases certify only finite height intervals.
L10649's signed approximation tube is equivalent to the integer conic
equations with the divisibility guards; a coarse unsigned tube contains
arbitrarily large false candidates as parameters vary. The remaining
consumer needs a uniform arithmetic exclusion of admissible signed dual
vectors. Actual extraction must still use the return of one ordinary
integer. Conditional on L10642, the sharpened matched exponent-one supplier
is equivalent to cycle exclusion, not a confirmed weaker keystone.

The [[research/g0_cycles/ordinary_cycle_surgery/_index|ordinary-cycle
surgery sketch]] separates exact construction from source-conditioned
selection. Author-recorded L2938 removes the auxiliary endpoint from
the dual-return closure condition; open integer paths with the necessary
count and minimum guards still fail to close. L2939, using L2921's held
author logarithm bounds, excludes distinct ordinary cycles differing
at at most two exponent positions, even with changed division totals.
L2940 gives the full-divisor signed-height consumer. Mixed distributed
profiles and a variable tail repair the stated rational guards, including
the fourteen-position S2 target, but no ordinary source is shown to force
the required negative charge modulo its whole Delta. The unrestricted
supplier is equivalent to L526, not a confirmed weaker keystone. A
maximum-at-minimum profile cannot provide a smaller seed at a Mersenne
minimum; the mixed signed charge permits the needed first gain.

The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/_index|whole-source
profile construction]] makes block saving automatic on a positive-composition
face by L2941. Its full original donor join supplies 765 strict S2 targets
at rational scope, while L2944 refutes the guarded arbitrary-forcing donor
supplier. The larger face repairs that guard and the complete K17,A27 binary
source cell; ordinary full-Delta nonidentity selection remains open.
L2942 uses actual integer shared-arc spacing to force increasing support,
and its qualified binary corollary excludes six changed rows. L2943 rules
out the exact full-binary-language finite-window affine implementation
preserving source-one rows at every width. Source-specific congruences,
unbounded carries and changes to source-one rows remain outside that barrier.
These are author results, with no ordinary cycle exclusion or K warrant.

The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/_index|integer-return
construction]] separates complete representation from strict recurrence.
L10817 represents all same-count integer targets, while L10818 shows
that its normalized first trace is precisely the full admission count.
A native multi-lap return lowers the minimum while raising primitive
rank, so these two consumers remain distinct. L10819 refutes the guarded
native fixed-density minimum supplier even with arbitrary target period.
L10820 repairs that language restriction with unit dyadic resets and
an exact circulation/escape-potential dual. The ordinary source must
still force strict flow while paying the base and upper exits and the
reset term. That supplier is equivalent to L526, not a weaker keystone;
all four results are author-recorded and give no new ordinary exclusion.

[[theory/g0_cycles/L10821_asynchronous_integer_cycle_mixing/_index|Asynchronous
integer-return mixing]] gives strict primitive-rank descent for primitive
ordinary sources in four specified parameterized languages, one in each
count-parity class. Admission
uses the complete determinant and actual connecting-path contents, including
nonunit mixing denominators. Native examples have unbounded normalized
minima, but these languages do not cover arbitrary ordinary sources.
The complete two-path-law failure on a retained seventeen-letter native
source is repaired by a closed moving scalar carry; uniform selection of
such a carry remains open. Separately,
[[theory/g0_cycles/L10822_bounded_cycle_escape_potential/_index|bounded
escape potentials]] prove eventual pointwise stabilization as graph scale
grows under the no-smaller-cycle premise. Scale growth alone therefore
does not supply strict minimum circulation. Both results are author-recorded;
primitive rank, least minimum and least maximum remain distinct consumers.

The [[research/g0_cycles/higher_support_literal_descent/source_completion/_index|higher-support literal completion]] separates source-only seed selection from actual return and original-rank acceptance. A three-phase harmonic seed cancels 186793 and closes a changed full-count rational return. The [[theory/g0_cycles/L2562_aligned_center_incidence_obstruction/_index|aligned-center obstruction]] and [[theory/g0_cycles/L2563_positive_endpoint_completion/_index|bounded-anchor limitation]] rule out two particular local repairs; the [[theory/g0_cycles/L2564_original_rank_envelope/_index|rank envelope]] covers all lower-rank cycles but supplies no useful seed basin. Exact conductor 31 and offset 59 terminals refute rational/native extensions, and [[theory/g0_cycles/L2567_correlated_positive_window_certificates/_index|correlated positive windows]] escape the excluded independent rounding box. The ordinary unit-source useful-component supplier remains open; none of these results is a proof of L526 or a method-wide stopping barrier. The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/compensation/half_folds/_index|guarded half-fold and actual-factor continuation]] proves integer descent for constant absolute half-window discrepancy with a coprime normalizer. Full repetition-factor cancellation alone does not force a proportional fold, even above the forcing. An actual source factor repairs the native125 failure; the ordinary reflected-return or factor supplier and the coprime-total branch remain open.

[[research/g0_cycles/cyclic_lag_minors/sparse_green_minors/_index|Sparse actual-label minors and coupled context quotients]]
give author-recorded cofactor identities, a uniformly nonzero cubic and
three finite certificates with charged height thresholds. A paid
polynomial-column repair attains the least-residue ceiling in its
positive-affine class. The missing implication is still a uniform
closed-source selection and height theorem. Both cyclic seams enter
the exact all-phase quotient recurrence, but a literal offset clearing
has a positive quotient excursion with the same carry bounds as the
unit case. The remaining exclusion must use the actual ordered unit
constraints; neither this offset control nor one-variable substitution
refutes a source-conditioned or guarded-root repair.

The [[research/g0_cycles/cyclic_lag_minors/height_rotation/_index|closed-product and parity-rotation construction]]
gives a minimum bound from complete positive closure and an arbitrary-depth
paid repetition criterion. L2978 and L2979 exclude two declared classes
conditional on an explicit global minimum bound; L2979 includes its complete
finite remainder. Full-norm strictness already fails for three components
(L2981). A complete rational source also defeats every unit-rotation test
and the specified short minimum-residue window (L2980), while a shifted
phase gives a strict paid certificate on that same source. The live gap is
uniform phasewise selection when every precise local ordinary lift remains
compatible; compatibility alone reconstructs the closed source to be excluded.

The [[research/models_computation/non_well_founded_loop_exclusion/_index|non-well-founded rewrite-loop sketch]]
meets two finite numeral-embedding obstructions. Author-recorded L5358
uses T^22(27)=890 and binary prefix inclusion to exclude every nonnegative
accumulator, including singular and coupled transient blocks. Author-recorded
L5359 uses 6->1 and 27->107 to exclude monotone interpretations on any
total order even when only one dynamic rule is strict. The remaining
construction needs a partial order and output that can decrease on binary
extension; a nonnegative matrix system with a general output row gives a
concrete unbounded polynomial feasibility problem. Author-recorded L5360
excludes its positive-initial-state class in dimensions one and two,
including singular matrices and weak carries. The next unrestricted
dimension is three; 1584 specified coupled completions are exact UNSAT
but leave the general parameters and supports open. No certificate or
cycle-exclusion conclusion is supplied. L5361 also excludes exact carries
with both binary ranks one in every finite dimension; higher binary ranks
and genuine carry slack remain outside that result.

The [[research/models_computation/integer_geometry_transfers/_index|parity-fold and local-polynomial sketches]]
retain two exact arithmetic transfer failures. L5120 classifies
positive-integer-preserving parity blocks through width four as ordinary
iterates; L5121 defeats every nonidentity contiguous XOR window. Rational
fibers above {1,2} keep the original-label transfer separate from quotient
successor consistency. L5122 shows that full-cycle polynomial interpolation
over the 3-adic integers already characterizes the trivial positive integer
cycle. Odd-only interpolation has a complete conditional finite consumer,
but no cycle-specific supplier. These author-recorded obstructions leave
wider nonlinear or cycle-restricted operations open only with explicit
integer and original-cycle transfers.

For the universal wider-block option,
[[theory/g2_divergence/L4280_finite_block_positive_integer_rigidity/_index|L4280 supplies the arbitrary-width rigidity statement]]:
a finite Boolean parity block preserving positive integers on the whole
known basin of 1 is a projection, hence a forward iterate. Its author-recorded
proof assumes no convergence of every positive integer.
[[theory/g2_divergence/L4281_continuous_positive_integer_commutant/_index|L4281 gives the continuous commuting-map version]].
Preservation required only on one unknown orbit or countercycle remains
outside these hypotheses and still needs the integer and original-cycle
transfers.

The
[[research/models_computation/integer_geometry_transfers/cycle_compression/_index|cycle-specific arithmetic compression sketch]]
solves the complete boundary equations and retains restricted terminal
decoders, but leaves simultaneous integer selection open. Author-recorded
[[theory/models_computation/L5872_balanced_deletion_prime_obstruction/_index|L5872 supplies a period-1819 rational obstruction]]
with minimum between 18 and 19: every balanced odd-deletion output fails
denominator transfer, as does every nonempty batch of a successful
seven-deletion gadget. This does not refute an integer-only selector.
[[theory/models_computation/L5871_cyclic_boundary_terminal_decoder/_index|L5871 supplies a modulo-21 boundary decoder]]
and
[[theory/models_computation/L5870_negative_fixed_block_deletion/_index|L5870 supplies negative-fixed-block deletion criteria]],
but their exact lattice cosets have no general phase selector.
[[theory/models_computation/L5873_integral_local_swap_rigidity/_index|Small integral swaps are ineffective above conductor 171]].
The whole two-template gadget language is excluded by contraction intervals
and parity cylinders; covering general cycles by proper contracting blocks
fails in counts (27,17). The remaining first-coefficient-dip repair needs
an existing open first-passage inequality. No universal impossibility
theorem for source-dependent compression is asserted.

The [[research/g0_cycles/integral_return_folding/finite_memory_folds|complete
literal-fold account]] separates restricted ordinary descents from a
universal formal-language supplier.
[[theory/g0_cycles/L2458_finite_binary_fold_obstruction/_index|L2458]]
forces identity in every finite full-binary affine dictionary in the
positive rational unit-slope class. It imposes no bound on memory,
state count or odd denominator, but says nothing about the integrality
of the missing formal words.
[[theory/g0_cycles/L2460_presented_rank_target_obstructions/_index|L2460]]
also refutes a universal same-total low-exit/minimum selector based only
on the full source gcd. Primitive-root repairs escape some presented
rank obstructions; coprime-total examples rule out the two-exit selector
even without that option. These are formal-word obstructions.
The [[theory/g0_cycles/L2459_nonbinary_landing_exclusion/_index|closed
ordinary landing argument]] instead excludes two complete nonbinary
languages, including an unbounded repeated interior with one closing
run. [[theory/g0_cycles/L2461_two_interior_cycle_exclusion/_index|Two
differing repeated interiors]] are excluded as well, at unbounded
parameters. Its exact next gap is the common cyclic comparison for
unbounded different interiors or internally oscillating base blocks. A retained increasing
ordinary open family refutes treating a local return as a reset at
the global minimum. The
[[research/g0_cycles/integral_return_folding/source_conditioned_targets|source-conditioned
account]] retains the full-gcd witnesses, residue guards and the repair.

The [closed-source repair account](g0_cycles/integral_return_folding/closure_and_landing.md)
separates three additional failures: finite marker anchors still miss
formal words even with unbounded intermediate states; the proposed
contracting-block height estimate fails at U184 to U175; and appending
divisions at a cycle minimum produces a nonintegral target. Balanced
rational profiles defeat the listed size-only inputs but are themselves
excluded by an exact cyclic swap, so they do not rule out all integer
repairs. [[theory/g0_cycles/L2465_coordinated_exponent_surgery/_index|Coordinated
exponent transfers]] repair the two tested coprime single-transfer
failures. Their remaining link is ordinary-source forcing of a saving
correction modulo the whole conductor; universal formal descent is
blocked by exact rank traps.

The [[research/g0_cycles/small_seed_return_composition/_index|small-seed composition test]]
separates local integer excursion descent from global source closure.
[[theory/g0_cycles/L2903_expanding_small_seed_returns/_index|L2903]] constructs
arbitrarily long finite ordinary expanding returns with no intermediate
minimum drop, and a literal return that resets their valuation clock
arbitrarily high. These starts depend on the requested finite length.
[[theory/g0_cycles/L2904_bounded_height_rational_cycles/_index|L2904]] gives
primitive nonintegral rational cycles with nonconstant half height at most
three, integral oriented differences and unbounded minimum. Full conductor
divisibility is the missing property; neither a local lift nor a real size
guard supplies it. Both claims are author-recorded, tier 0.

The [[research/g0_cycles/small_seed_return_composition/unequal_regrouping|two-centering continuation]]
retains the lengths of both complete seed blocks.
[[theory/g0_cycles/L2906_unequal_seed_regrouping_nonintegrality/_index|L2906]]
excludes all recursive pairs seeded by AB^r and AB^s with r<s, with no
depth or final-power bound, under the qualified L328 measure. Two explicit
nonmechanical words fail that grammar but admit new seed pairs satisfying a
proved arithmetic certificate.
[[theory/g0_cycles/L2270_no_uniform_split_core_certificate/_index|L2270 refutes uniform selection for that certificate]],
using complete near and far words whose every split fails. Both admit an
[[research/g0_cycles/small_seed_return_composition/split_certificate_failure|exact initial-cell check and a tail starting at the next attainable count]].
Both also have a split passing the sharper certificate that retains 3^(2v).
[[theory/g0_cycles/L2908_exact_three_split_barrier/_index|A different complete far word fails that sharper certificate at every split]],
but its entire contracting-token family is excluded by an elementary interval
argument. Near-cell exact-three selection, an ordinary-source reduction to
shorter certified seeds, and the passage from arbitrary original intervals
to this return alphabet remain open. A delayed-tail certificate still owes
its initial word's nonintegrality; it cannot assume that input.

The [[theory/g0_cycles/L2907_dyadic_hole_residue_barrier/_index|dyadic-hole construction]]
keeps all ordinary integer states in an exact partial map on a finite dyadic
interval. Its uniform acyclicity is equivalent to L526. Increasing first
returns with identical fixed residue and prime-valuation data defeat a strict
ranking using only those features. One fixed continuous function of normalized
hole height also fails, by two return branches inducing an irrational
rotation. The possible repair is a nonlocal argument
for the complete cross-level boundary graph, with new odd-only cycles retained.

The [[research/g0_cycles/dyadic_hole_lifting/complete_returns|complete-return
argument]] has an author-recorded exclusion of the entire common-height
literal P/R/V class, P=(1,2), R=(1,3,1), V=(1,3,1,1), in
[[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/_index|L2920]].
An integral fold gives rank rotation while retaining every carry decoration;
the full-language spacing bound is opposed by
[[theory/g0_cycles/L2919_explicit_one_sided_log_bound/_index|an explicit
one-sided logarithm estimate]] and a complete finite continued-fraction
certificate. It assumes no external period floor or unprinted threshold.
Other return words are outside this exclusion. The
[[theory/g0_cycles/L2917_local_maximum_carry_graph/_index|clocked
descent-state graph]] covers all positive cycles, but its full-context and
height bound remains open. Arbitrarily long disjoint ordinary post-cut
paths in [[theory/g0_cycles/L2918_unbounded_post_cut_paths/_index|L2918]]
force any coupling repair to use more than a height-independent bounded
continuation. None of these author-tier-zero results proves L526.

The [[theory/g0_cycles/L2430_complete_short_return_fold/_index|full
short-alphabet fold]] extends integer rank rotation to Q=(1,1,3)
and physical D=(1,2,2), with residue-dependent replacements and
both incident equations preserved. Its complete decorated count has
three down choices. The current spacing consumer leaves 90 finite
numerical candidates and an infinite tail. Dropping the extra labels
or assuming that the induced gap permutation is another rotation
does not repair this link; a stronger ordinary-source carry restriction
is missing.

[[theory/g0_cycles/L2431_large_exit_w_cycle_exclusion/_index|L2431]]
excludes the common-height W(k,r) class with every r>=24, in particular
every k>=17, and unbounded varying k and r. Each following run length
allows at most two exit labels;
counting the complete physical language, including the unmatched final
label, gives a sparse-word bound. Ordinary landing integrality bounds the
maximum by a power of the minimum, and complete finite remainders close
the exclusion using L2921 and the retained continued-fraction certificate.
The result is author-recorded. Its
[[theory/g0_cycles/L2432_short_w_return_frequency/_index|weighted extension]]
forces 2048S>K, where S counts returns with r<=23 and K is the physical
odd period. It retains every boundary label and uses global averaging
to select windows before applying ordinary spacing. Frequent short returns,
their placement among long returns, and arbitrary old suffixes remain open.

For unrestricted descent words with defect below log2,
[[theory/g0_cycles/L2433_reset_avoiding_cut/_index|a cut outside every
reset arc]] eliminates all reset wraps and keeps every row integral.
The full clocks satisfy q=D+Delta a, with at most two D choices
for each run length. The resulting height comparison still contains
2^(max a-min a). Rational controls and ordinary aliases survive;
small reset measure supplies neither a clock-language bound nor a
polynomial maximum bound. The next restriction must use the same
ordinary source that supplies the full clock and carry equations.

[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|The all-height
sector corollary]] removes the logarithm threshold at the explicit
constant 2^(-18433). For every hypothetical nontrivial positive integer
cycle it gives minimum m<(2^18433/3)K^(17/3), without a coprimality
condition or an external effective-measure premise. This supplies a
minimum bound for other consumers; the global maximum and full-language
comparison remain open.

The [[research/g0_cycles/dyadic_hole_lifting/reset_height/_index|complete
reset-budget attempt]] isolates ordinary integrality in that height gap.
[[theory/g0_cycles/L2923_bounded_clock_rational_height/_index|Closed rational
cycles with bounded clocks and arbitrarily small total reset]] can still
have exponential maximum relative to a bounded minimum.
[[theory/g0_cycles/L2922_two_run_cycle_exclusion/_index|Ordinary run
divisibility excludes their entire two-run class]] by an explicit
conductor bound. Arbitrary switching retains a coupled integer quotient
system; per-run factor support, real quotient bounds and a direct literal
interpretation of those quotients fail at their stated scopes. These
author-recorded results leave the full cycle exclusion open.

The [[theory/g0_cycles/L2924_bounded_run_rational_height/_index|bounded-run
rational family]] retains exponential height even when every P-run has
length two or three, every extra E-run has length one, and all real run
quotients exceed one. [[theory/g0_cycles/L2925_grouped_block_cycle_exclusion/_index|A
full ordinary divisor excludes all grouped powers of those two blocks]].
The [[research/g0_cycles/dyadic_hole_lifting/reset_height/bounded_runs/_index|guarded
switching witness]] has a cancellation prime outside the grouped core,
so the divisor does not extend by block counts alone. The actual cyclic
integer quotient system and the complete context/height supplier remain
open; neither rational obstruction refutes an integer-specific repair.

[[theory/g0_cycles/L2926_isolated_one_block_descent/_index|Literal block
descent]] supplies a different integer repair for every isolated-one
binary source, with arbitrary switching and unbounded runs. Its explicit
affine substitution constructs a positive ordinary nontrivial target with
smaller primitive block count. The target may leave the source class;
the consequence concerns a globally least-block countercycle, and is
not an exclusion of every cycle in that class. The
[[research/g0_cycles/dyadic_hole_lifting/reset_height/literal_block_descent|mixed-return continuation]]
has a conditional descent with normalizer seven and an exact residual.
[[theory/g0_cycles/L2927_paired_exponent_normalizer/_index|The general
paired-exponent fold]] sends (1^s,k,(2k-1)^r,k) to
(1^(s+1),(2k-1)^(r+1)), with normalizer 2^k+3. Its k=2
normalizer-sharing residual is even-even, without supplying its
half-coordinate coverage. The
[[research/g0_cycles/dyadic_hole_lifting/reset_height/paired_exponent_normalizer|coupled carry continuation]]
rules out bounded residue-only offsets, supplies a height-dependent
local repair, and gives exact three-rotation and two-choice subset
repairs on guarded rational sources. The
[[theory/g0_cycles/L2929_rational_binary_rotation_supplier/_index|binary rational supplier fails even above minimum 153]],
while one extra rotation repairs its retained witness. The
[[research/g0_cycles/dyadic_hole_lifting/reset_height/paired_integer_selection|integer interval construction]]
keeps every intermediate bound and congruence; its ordinary nonvanishing
remains open. [[theory/g0_cycles/L2928_least_excess_paired_admission/_index|A lexicographic excess/block rank combines same-count folds and half targets]]
and admits seven paired-exponent families to changing-height reconstruction.
Its normalizer-order condition, arbitrary source coverage and the half-target
existence gap remain explicit.
The [[theory/g0_cycles/L2930_paired_phase_state_descent/_index|paired phase-state descent]]
constructs an ordinary smaller-block target on a 182-state source language,
including all R_1/R_2 mixtures and the mixed generators 102111 and 202111.
A complete fixed-phase comparison leaves only rotations on all three R_s.
Its exact mixed rational witness bypasses a surviving seven-normalizer;
the L2929 rational guard is still outside this graph. Uniform ordinary
phase selection and arbitrary-source coverage remain open.

For the paired ordinary-source restriction, the
[[research/g0_cycles/nonone_returns/fuel_packets/_index|crossing-seeded fuel argument]]
has an exact cumulative accounting law but no uniform price theorem.
An ordinary debt-two path refutes unrestricted fuel positivity;
complete low-face inverse graphs leave a sufficient high-debt version
open. Constant cost per reset fails even on continuing ordinary paths.
A complete packet pays such an unbounded loss on fifteen parameter
classes, and selected residual returns keep their actual residues,
height and clocks. Arbitrary successive left kicks remain unpriced.
Uniform seeded confinement would additionally exclude compatible
nonpure paired $3N-17$ cycles; defects 16 and 32 are excluded, while
larger defects remain open. None of these open pairs supplies both
half-conductors of a closed ordinary source.

The [[research/g0_cycles/nonone_returns/source_ancestry/_index|ordinary-source ancestry restriction]]
removes the entire continuing-loss family: its unique predecessor has no
second ordinary paired predecessor. Finite ternary ancestry and the
forward dyadic interface nevertheless coexist on one ordinary pair;
mixed finite pasts can have unbounded debt decrease. Complete frozen and
one-switch packets admit an original-debt price even with unbounded
precision refill. The exact open link is cumulative height control for
arbitrary changing motifs, with both source conductors retained.
The [[theory/g0_cycles/L8647_ordinary_source_crossing_bound/_index|restricted crossing statement]]
is implied by Collatz through its ordinary-source domain; the broader
uniform cone remains open. All these retained results are author-recorded.

[[theory/g0_cycles/L13054_unit_carry_past_windows/_index|Unit-carry ordinary
past windows]] make a fixed-lookback obstruction precise: every two paired
after-one pasts of equal finite length admit a height class with actual
positive integer pasts and arbitrarily long finite common futures. On a
paired ordinary cyclic source, the same relation $Y=2^hX+1$ requires
$h\equiv1\pmod4$ and $h\ge777$, but no source is forced to supply a
covered height. The
[[research/g0_cycles/source_context_carries/joint_profiles/unit_carry_pasts|remaining
height-dependent repair]] must compare the least ternary height
representative with the necessary past length for two changing words.
The sharp common-history price does not supply that mixed-history estimate.

The [[research/g0_cycles/nonone_returns/commutator_sources/_index|paired commutator source argument]]
has exact positive transport including changing block multiplicities,
but ordinary intermediate inputs need not fit between native endpoints.
Guarded rational sources can have arbitrarily large minimum; a complete
source above the extra-shift height threshold has only its antipodal
reversing comparison and retains an unread minus conductor. These
refutations preserve the need for a native-word-sensitive estimate on
one ordinary closed source. They do not exclude the paired branch.

[[theory/g0_cycles/L2439_cycle_spread_twelve_fifths/_index|The complete
physical strip count]] excludes every nontrivial positive ordinary cycle
with X<=12m/5, at author tier zero. It counts all binary lifts of the
logarithmic phase, keeps endpoint patterns and both ends of each context,
and opposes distinct original integer endpoints to L2921 and the finite
continued-fraction certificate of L2920. There is no coprimality or
restricted return-alphabet hypothesis. Arbitrary wider sources still
need the full clock or ordinary-source fold supplier.
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505 (tier 0, importing a published bound on primes and two textbook theorems on continued fractions) raises the factor to 5/2]]:
every nontrivial cycle has an odd element above `5/2` of its least
element. Its proof is separate from L2439's. In order of size the odd
elements, doubled where they are below twice the least, rotate; above
the fourth power of their number they form a strictly convex list, which
has few equal pair sums, while paths with a binary choice at each
available step have many. The same claim sharpens the one-sided bound of
L2921 to `n ln 2 - K ln 3 > 2^(-53) K^(-25/6)`, using the published
bound on primes where L2919 is elementary. The method stops near the
factor 2.5056; a cycle whose odd elements lie in `[z, 4z)` is not
excluded.

[[theory/g0_cycles/L2440_two_state_return_fold/_index|Compatible target
phase changes]] give a two-state literal fold on arbitrary U,V
background returns separated by alternating J,Z defects. Their complete
six-row grammar strictly reduces exits around every closed walk and
retains ordinary target integrality. A single map closing each atom
separately cannot give this descent: its complete comparison leaves
only five exit-preserving shifts. This repairs compatibility on an
unbounded restricted language; it supplies no coverage of arbitrary
return depths or suffixes. A least-block exclusion applies only when
one primitive source turn has that coding.

The [[theory/g0_cycles/L2289_global_lowbit_selector/_index|pair-or-canonical-lowbit
selector]] is refuted by two actual positive rational cycles with counts
(306,485), although both admit strict four-point certificates. The
[[research/g0_cycles/dyadic_hole_lifting/lowbit_circuits|larger circuit repair]]
therefore remains open. Its exact greedy trap has a two-move uphill
escape; a separate closed-cycle padded vector defeats universal two-step
strict lookahead on all primitive coefficient vectors. The latter does
not refute selection from canonical seeds or a justified quotient by
zero values. A parameterized nonclosed construction also blocks deriving
bounded compression from literal binades and a small value ideal alone.
These author-recorded barriers preserve their separate domains; none
refutes an ordinary-source strict-norm supplier.

The [[research/g0_cycles/ordered_gap_transport/_index|ordered-gap comparison]]
retains bounded-multiplier rounding and decoupled matching obstructions.
[[theory/g0_cycles/L2905_ordinary_edge_projection_obstruction/_index|L2905]]
adds exact positive ordinary edge balances for quadratic moments and
residue-tagged prime valuations. It rules out strict pointwise descent in
that precise linear potential family, while its nonzero actual boundary
leaves methods retaining shared integer values outside the obstruction.

The [[research/g0_cycles/shared_integer_values/certificate_limits|shared-value
certificate analysis]] retains two uniform author-recorded scope barriers.
L2182 rules out finite-window additive binary potentials, with length
and finite-image corrections, that increase strictly on every sufficiently
large odd input. L2184 defeats every fixed prefix and finite integer
linear-core family on positive rational unit cycles; its constructed
family has a proved rejecting pair outside that prefix. An irregular
all-pairs-plus-six-ranks control has a twelve-rank repair. Adaptive ranks,
actual-matching constraints and the literal-unit recurrence supplier
remain open; none of these results excludes an integer cycle.

The [[research/g0_cycles/shared_integer_values/coupled_pencils/_index|shared-value
coupled-pencil argument]] retains full source divisors in coefficient
contents of actual stable observations. Its uniform least-carry formulas
give a three-state full-divisor bound on a specified two-mark lane family.
Separate resultants have unbounded false five powers and an additional
941 shadow; even common-root coupling has a two-state 71 shadow.
A primitive 17-state literal source refutes exact-content equality through
four observations, while neutral observations remove that example's
surplus. The general strict D-part supplier remains open at control of
arbitrary matching-dependent carries and all prime powers. These are
author-recorded results, not a proof of the whole cycle statement.

The [[research/g0_cycles/synchronous_mixing/_index|synchronous orbit-mixture
argument]] preserves literal forcing and integer closure through an exact
denominator intersection. Positive mixtures are rigid on primitive words with
adjacent exponent values. Signed coefficients and a larger admissible
denominator ring repair individual examples, but a primitive three-block
rational word in the (K,A)=(8,13) cell has a mod-7 prefix-module annihilator
blocking every smaller-block target. The obstruction survives arbitrary finite
composition and repeated presentations. These are source-free author
arguments with complete finite witnesses, not integer-cycle exclusions. The
integer-only decreasing-target supplier remains equivalent to L526 with the
stated small-block calibration; module-changing additive corrections and
changing-magnitude literal folds remain outside the obstruction.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/finite_support_cycle_rigidity/_index|finite-support cycle argument]]
keeps exact integer exponents but meets a precise analytic obstruction:
[[theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction/_index|L1130]]
(author-recorded, tier 0) constructs an infinite Hardy fixed space
inside the known trivial basin and proves nonclosed range for the
identity difference. A finite Fredholm index for that operator cannot
bound the cycle count. Summability and positivity repairs leave the
target-equivalent cycle classification open; they do not provide a
one- or two-block exclusion by a new mechanism.

[[theory/g0_cycles/L1131_finite_depth_cycle_quotient_obstruction/_index|L1131]]
extends that obstruction to every closed invariant quotient by a subspace
of a fixed finite generalized fixed-space depth: the quotient still has
infinite kernel and nonclosed range. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/finite_support_cycle_rigidity/boundary_quotients|boundary-quotient analysis]]
also rules out every monotone diagonal weight with bounded transfer as a
Fredholm repair. A cyclic-observation quotient has a one-dimensional fixed
space and preserves each cycle sum individually, but maps all normalized
cycle sums to the same vector. Its faithfulness on their complex span is
equivalent to L526, so the dimension computation alone supplies no exclusion.
These results are author-recorded, with no independent review.

The [[research/g0_cycles/rotation_fourier_counting/_index|rotation-counting
argument]] retains full-conductor divisibility and raises the zero-count
threshold to the least period. Its aggregate Fourier bound and centered
collision repair both fail on the same complete three-block family at
$(N,K,m)=(16,10,3)$, by the exact author-recorded
[[theory/g0_cycles/L1132_blockwise_fourier_collision_obstruction/_index|L1132
counterexample]]. Their union restricted to two blocks remains unproved
here. On individual necklaces, either strict bound is equivalent to the
original nonintegrality test, so that partition supplies no weaker uniform
input. A different partition or an estimate retaining phases is outside
this obstruction's scope and has no supplied construction.

The [[research/g0_cycles/phase_sensitive_cycle_counting/fixed_modulus|fixed-modulus
phase-auxiliary argument]] supplies an explicit rounding construction.
[[theory/g0_cycles/L1118_fixed_modulus_auxiliary_completeness/_index|L1118]]
bounds its normalized size by \(1/q+\Sigma X/(2M)\) and makes the
fixed-modulus criterion complete for q>1, with L328's published-source
qualification for the uniform tail. It does not establish q>1.
[[theory/g0_cycles/L1119_nonseparation_run_obstruction/_index|L1119]]
exhibits a primitive eight-run word with no separating phase pair,
refuting reduction of that class to one or two runs. Positive coefficients
and the two-sided residue image leave, respectively, a fixed-modulus
size bound and carry-extinction estimate open. These are author-recorded
results at tier 0; the uniform zero-class bound and L526 remain open.

The arithmetic certificate route also has precise scope limits.
The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/_index|joint-defect count]]
preserves the ordinary seams and bounds a fixed unit word's reversal
count by one (L2836), leaving the final residue phase open. Two
selected-half no-addition and negative-defect cone repairs are refuted
at their distinct forcing and sum-closure scopes (L2837-L2838).
All-cut addition weights are constant at unit forcing (L2839), while
the varying linear cyclic-carry weight is exactly a full-conductor lift
identity (L2840). None evaluates the same-source nonzero half-target
count. Exact sum closure with the original integer filters remains an
unrefuted continuation; zero closing defect is retained.

[[theory/g0_cycles/L1057_uniform_weighted_pair_certificate/_index|L1057]]
refutes universal weighted-pair coverage on positive rational words, including
both signs and all integer powers of two and three, using published logarithm
bounds with explicit source qualifications.
[[theory/g0_cycles/L1058_bounded_positive_certificate_obstruction/_index|L1058]]
constructs an obstruction to every fixed positive coefficient-mass bound,
with any prescribed odd/even block count at least two. Its words have ordinary
pair certificates, while L1057's witness has a positive-combination certificate.
The union remains open. Neither result refutes an integer-specific construction;
the [[research/g0_cycles/uniform_gcd_cycle_exclusion/_index|uniform arithmetic sketch]]
retains the missing coverage principle and the failed sufficient density test.

The [[research/g0_cycles/integer_cycle_divisibility/_index|structural sketch]]
retains [[theory/g0_cycles/L1098_near_far_cycle_dichotomy/_index|near-cell positivity
and an elementary far-cell bound]], and
[[theory/g0_cycles/L1099_three_valuation_block_exclusion/_index|excludes the
valuation words 3^p 1^q 2^r]] for positive p,q,r with its stated Rhin premise.
The latter family has unbounded odd/even block count but does not cover arbitrary
interleavings. [[theory/g0_cycles/L1100_fixed_conductor_residual_transport/_index|Exact
prefix transport]] keeps the full conductor, but paired target congruences are
dependent; [[theory/g0_cycles/L1101_paired_target_strict_descent/_index|canonical
strict descent]] fails on rational-lattice controls. The
[[theory/g0_cycles/L1102_adaptive_dyadic_residual_ceiling/_index|adaptive dyadic
ceiling]] and [[theory/g0_cycles/L1103_farey_complement_two_branch_return/_index|three-branch
return counterexample]] decide two further proposed repairs. A new word preserving
positive integer closure and unit offset, with a proved decrease, remains
unconstructed. These arithmetic results retain author standing, tier 0.

[[research/g0_cycles/integer_cycle_divisibility/spacing_limits|The spacing
analysis]] retains L1104's canonical near-cell classification and the exact
L1105-L1106 rational controls. A far cycle passes every two-sided real
spacing bound; a near cycle passes the original and primitive transformed
bounds at one specified anchor. Only two of its 41 anchors pass, leaving
the stronger all-anchor condition unrefuted. These failures concern the
stated real inequalities, not the original integer near/far exclusions.
L1107 supplies the rotation criterion used in the counting argument above.

L1, L2, and L375 form the kernel-proved base; L1 and L2 read tier 1 and L375
is author-recorded at tier 0, each pending an independent fidelity audit. The
corner program isolates the `m = 92` frontier and records the limits of a
complete census. Its phase-blind, local `p`-adic, and normalized-kernel
families meet explicit walls. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/relative_phase_wall|relative-phase wall]]
was reviewed whole under the refutation charge with refutation failed and
asserts no claim tier; the independent report and decisive harness are in the
corner approach's
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/verify/_index|verification evidence]].

[[theory/g0_cycles/L13509_no_cycle_with_92_circuits/_index|L13509 (tier 0) excludes the cycles with exactly 92 circuits, conditional on two published statements]].
Its ceiling on the odd elements comes from exhaustive finite checks on
pairs of consecutive runs and lies outside the published inputs, which
by L136 cannot reach 92.
[[theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_index|L13510 (tier 0) runs the same checks at eleven cutoffs up to `2^12832` and excludes 92 to 98 circuits on the same statements]].
The published record is 91 circuits. The method stops at 98 because the
published floor on the odd elements drops there; each circuit beyond
costs about four times the work of the one before. An explicit bound on
two consecutive runs at every height, which
[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499 (tier 1) has only with a constant that is not effective]],
would replace the finite checks by a theorem.

The end-to-end approaches are
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/corner_integrality_path/_index|corner integrality]],
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/_index|S-unit ascent]],
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/_index|return-time census]],
and
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/_index|order-carrier omission]].
The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/conductor_discrepancy_orbit/_index|conductor-discrepancy orbit]]
is a further study, not a complete map. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/_index|corner-window]],
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/new_arithmetic/_index|new-arithmetic]],
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/wild_primes/_index|wild-primes]],
and
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/d1_d3_orbit_partition_enrichment/_index|d1/d3 orbit-partition]]
programs preserve their posed targets and limits. Actual-phase/full-modulus
methods, the universal carry ladder, and conductor discrepancy remain distinct
directions. Auxiliary-modulus, bounded-term-reduction, character-only, and
conjugation approaches retain their recorded obstructions; the research
indexes also retain the closed ideation and unexplored possibilities.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/_index|one-defect UCK rung]]
is closed as a family:
[[theory/g0_cycles/L717_one_defect_uck_exclusion/_index|L717]] (author-recorded,
tier 0) excludes every positive integral cycle quotient on one-defect circuit
words, uniformly in the length and circuit parameters, from L328's width bound
at tier 1, an exact 2-adic depth, and Hercher's Theorem 23 for at most 91 local
minima at claims-checked standing. It closes neither L526 nor the corner. Its
named successor, the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/_index|two-defect
circuit words route]], has a complete author-recorded candidate exclusion
of `C' C^s C'' C^t`, uniformly in both runs and all six circuit parameters.
Its
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/uniform_closure|signed-depth
closure]] bounds `K<8192` for a prospective Wronskian-divisible member
with `m>=92`, then an exact finite width certificate closes that range.
The small-`m` leg retains Hercher's qualified source standing. Whole-conclusion
independent review is owed; no claim ID or accepted family theorem is
asserted. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/bounded_defect_sketch|cyclic
depth extension]] excludes the stronger Wronskian-divisibility condition
through three defects. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/integral_cycle_bound|actual
integral-entrance argument]] gives `K<11(64/25)^r(10+14 log2 K)` for
every fixed defect count, uniformly in every circuit and run parameter.
It excludes integral quotients through seventeen defects using Hercher's
published all-m floor at claims-checked standing, with its source and
computation qualifications. Its whole-conclusion independent review
and separate passing grade preserve that conditional source use and the
L328 qualification. The remaining hard
link is the exponential dependence on `r`; the finite reduction for each
count does not bound a count that grows with the cycle.
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/defect_count_dependence/_index|A direct attempt on that dependence failed its own test]]:
a subexponential dependence would give a subexponential ceiling for every
m-cycle, and non-integral tower words meet every integrality input of the
argument through `r=8`.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/_index|balanced
phase-exclusion sketch]] takes a separate counting route to the whole
cycle problem. Its exact conditional convolution repairs the false
two-point top-peel premise in the Shmerkin lead. Its integer-count
consumer retains the actual zero residue. The eventual total-count
phase bound in its
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/repetition_consumer|repetition
consumer]], with all repetitions included, is equivalent to L526 at
the stated author standing: the forward implication repeats any
hypothetical cycle into the estimate's range; conversely L526 makes
the closing count H zero throughout the nontrivial entropy strip, so
the exact identity `1+R=Delta H/binomial(A,K)` makes the bound immediate.
It is therefore a whole-target supplier, not an easier intermediate
milestone. A useful coarse-scale estimate must separately control its
structured complement, including repetitions. That supplier remains
open; the sketch excludes no new nontrivial-cycle family.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/contribution_interfaces|composed
phase interfaces]] retain the complete right factor needed by L893's
folded norm estimate and the affine endpoint in L894's renewal operator.
Neither supplies a signed point estimate. The remaining local input is
an arithmetic bound on the actual paired conditional labels, retaining
original masses, repeated words, frozen classes and all propagated errors.
The fixed mixed-radix endpoint still owes its displayed terminal factor;
the adaptive endpoint has complete accounting but no uniform payment.

The S-unit route's
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse/_index|literal two-block parse]]
has an author-recorded conditional cap, but its term count and cell factor
are unbounded and it omits letters above 2. Its displayed omitted family
for `m>=2` is already a one-defect circuit family; it does not show failure
on the surviving integral target. The cap separately excludes an area-6
word with at least 52 circuit defects. The remaining global interface
requires whole-word gcd control uniform in the number of runs; the
fixed-K Levin specialization and effective K=2 calculation do not provide it.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_sketch|whole-conductor
sketch]] retains the original gcd on the exact remaining integral domain.
Its author-recorded structural exclusions cover specified residual,
independent-channel, terminal-block and coefficient-width classes; they
do not classify all survivors. The author-recorded
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/relation_margin|signed-relation
consumer]] turns a relation `2^u 3^v = +-1 mod g` with `0 < |Av+Ku| <= 3AK/4`
into `log2 g < 7A/8 + 1`. At `g = Delta` that bound and the qualified L328
width bound involve only the cell, so no such relation exists modulo `Delta`
at any positive cell with `A >= 88 + 112 log2 K`, whether or not a cycle
exists. At every positive cell with `Delta > 1`, the least determinant of a
signed relation modulo `Delta` is the order of the image of `<2,3>` in
`(Z/Delta)^x / {+-1}`, doubled only at `(K,A) = (2,4)`. On the integral domain,
where `g = Delta`, extracting the margin is therefore the same as excluding the
survivors on that range, not an intermediate step. Among the positive cells
with `Delta > 1`, the margin holds modulo `Delta` at exactly `(1,3)`, `(2,4)`,
`(3,5)`, `(5,8)` (exactly below `A = 2048`, on qualified L328 beyond), none
holding a primitive integral word; the order-carrier route's
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/post_mortem|post-mortem
retires the relation as a link]] and leaves the route open with that plan
walled. The tier-0
[[theory/g0_cycles/L725_primitive_large_gcd_bounded_spread/_index|primitive
rational counterfamily]] rules out the proposed relaxed margin, while
the integral-lattice controls show why nonnegative residual inequalities
cannot replace the original exact unit-carry equations. These obstructions
leave the positive integral target open.

The moving-conductor question is an **avoidance count**, not a multiplicity
bound. In the notation of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/mcld_program|MCLD program]],
for `r >= r_2` count starts `x` whose actual tail target
`t_x(r) = 2^(A-n_r) x - 3^(k_r) x_(n_r) mod L'_r(x)` belongs to the
free-tail carry interval. One certified empty band excludes its entire admitted
`lambda` range. Completion is already a zero-or-one indicator, so a bound on
fiber multiplicity cannot supply that exclusion. The needed comparison is
oriented, global, and at the full modulus. Fourier magnitudes, local decodes,
and nonnegative normalized kernels do not provide it.

The universal carry-ladder lemma was reviewed whole under the refutation charge
with refutation failed and asserts no claim tier; the report and keeper leg are
linked from
[[theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/universal_ladder_lemma|its lemma page]].
Three narrower scope or identity failures must travel with the surrounding
survivors: least pinning depth is 46, not 47, in the `p`-adic depth wall;
the theta dual expansion has the wrong sign at `t = 2147977`; and L620's
universal bounded-depth survival clause failed. The theta repair remains
mathematically required despite the genre's independent dead status.
[[theory/g0_cycles/L620_corner_crossing_survival_density/_index|L620]] records its
repaired threshold event and certified probability brackets at tier 0. Two
examiner reports have read the repaired form without an accepted grade: the
[[theory/g0_cycles/L620_corner_crossing_survival_density/evidence/verify/conditional_certificate/_index|focused L620(B) assessment]]
as of 2026-09-12T01:20:11Z is refutation-failed for (B) under the stated L2 and
L369 assumptions and does not examine (A), (C), (D), the Haar law or the
consumers; the
[[theory/g0_cycles/L620_corner_crossing_survival_density/evidence/verify/repaired_statement/_index|whole-statement examination]]
as of 2026-09-12T05:41:45Z is refutation-failed for (A)–(D), refuted-as-stated
for the proof page's universal Scope gloss, and unverified for Lemma E's DP
provenance. A whole-row standing decision still needs their scopes
reconciled with the card.
[[theory/g0_cycles/L718_finite_depth_two_corner_band/_index|L718 counts
exact depth-two firing in the r = 20 band]] and leaves 84429716461
candidates outside that event;
[[theory/g0_cycles/L720_finite_depth_three_corner_band/_index|L720 counts
depth-three firing in the same band]], 501465628781 firing and 35562207328
outside the event.
[[theory/g0_cycles/L719_bounded_start_position_threshold/_index|L719
proves a threshold from bounded positive starts and crossing position]],
with a uniform depth-85 corollary.
[[theory/g0_cycles/L723_conditional_alpha_survival_bound/_index|L723 bounds
alpha-test survival exponentially]] under L620(C)'s law; the exact exponent
is open. These author-recorded partial results preserve the finite/Haar
distinction; none clears the band or the remaining corner window.

The [[research/g0_cycles/primitive_parity_bridge/_index|omitted-parity bridge]]
asks whether a globally least nontrivial ordinary cycle must have both
counts even; it remains open. Full quadratic reach is q^(-1)O, which
does not select a literal target and does not prohibit source-conditioned
selection. Signed periodic transport can have different signs on different
phase-shift orbits, and its integrality requires full prime powers, not
first-order divisibility. The
[[research/g0_cycles/primitive_parity_bridge/phase_gap_closure|phase-gap repair]]
passes ordinary control descents but lacks a uniform nontrivial return
lemma. [[theory/g0_cycles/L2392_dyadic_pair_conductor_obstruction/_index|L2392]]
blocks every bounded dyadic two-phase descent on one positive rational
period-15 source, even with arbitrary transients; it does not refute an
integer-only supplier. Reopening needs a literal-return or reanchoring
identity preserving the original primitive rank, beyond module membership
or reduction of one real embedding.

## G1: no tower-horn divergence

L527 uses the *tending* H1 horn, not mere unboundedness. L577, the
anchor-clearance equivalence, is tier 0, the independent grade of its
review being void; of L578–L580 (its financing cap,
bounded-recycling exclusion, and bounded-bank S-unit exclusions), L579 is
tier 1 on its filed review while L578 and L580 are tier 0. The
anchor-clearance reduction supplies
the common coordinate bridge for the approaches
[[research/spine_potential/g1_tower_kill_l527/routes/clearance_rate_path/_index|clearance rate]],
[[research/spine_potential/g1_tower_kill_l527/routes/tape_path_map/_index|tape]],
[[research/spine_potential/g1_tower_kill_l527/routes/countable_family_exclusion_map/_index|countable-family exclusion]],
[[research/spine_potential/g1_tower_kill_l527/routes/fixed_point_return_composition/_index|fixed-point return composition]],
and
[[research/spine_potential/g1_tower_kill_l527/routes/record_financing_map/_index|record financing]].

The deep face of the horn is empty, and what remains is its slow face.
[[theory/g1_tower/L3863_future_minimum_state_scale/_index|L3863 (tier 0) proves that on an H1 orbit the depth is of smaller order than the height along the present-dominated anchors whose depth is a future minimum]].
So no H1 orbit keeps its depth comparable to its height at all late
present-dominated times, and L527 is equivalent to its slow face: the
exclusion of H1 orbits whose depth is of smaller order than the height
along those anchors.
[[theory/g1_tower/L13494_pd_depth_lnln_rate/_index|L13494 (tier 1, conditional on a published quantitative Subspace Theorem) adds a rate]]:
on every divergent orbit the lower limit of `a_t ln ln h_t / h_t` over
present-dominated times is at most `10^7`. It rests on
[[theory/g1_tower/L13493_increasing_hop_window_count/_index|L13493, a bound on sequences of windows whose hop lengths increase]].
The rate says nothing about orbits whose depths are of smaller order
than `h_t / ln ln h_t`: the logarithmic-depth family and the other hard
cases named in this section are untouched.
[[theory/g1_tower/L13502_depth_change_deviation_count/_index|L13502 (tier 0, conditional on the same published theorem) counts, on the logarithmic-depth family, the changes of depth at which a followed word's two windows stay within k deviations of constant words]]:
at most `2^(160 (k+2))` late depths for each k. It excludes in
frequency only, and it says nothing about a word whose windows have
more than `(log2 d)/160` deviations at every late depth, which is every
word with balanced windows.

The logarithmic-depth family would follow from a hop bound: at
infinitely many depths d, every positive integer that follows
`2^(d-6)` near-critical blocks of depth d has more than three bits for
each block.
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|The page on the log-depth case]]
states the chain, what is proved, and the routes tried with the reason
each stopped.
[[theory/g1_tower/L13507_plateau_contact_row_lattice/_index|L13507 (tier 0) bounds the followers of a window through the last successive minimum of its lattice of contact rows, through one row whose value at `A/D` is not tiny, and through the sign when the word has a rational series]].
It also proves two limits of the first form: a periodic family whose
last minimum has about `N^2/64` bits, and a word at every depth from 17
on which neither full rank nor periodic windows give the bound. The
family would follow from one short row, on a window of n letters of
every word, whose value at `A/D` is at least `2 (2A/D)^n` times its sup
norm; no such row is known for a general word.
[[theory/g1_tower/L13513_fixed_depth_hop_bounds/_index|L13513 (tier 0) proves the hop bound with four bits a block for every word through a^2/8 blocks, for words made of the pairs 01 and 10 through 2^(5d/3) blocks, and for plateau words of width below one, and a bound above the plateau's multiplier for plateau words of locally bounded spread]].
So no positive integer follows a member of the family whose plateau
words are paired at an unbounded set of depths, or of locally bounded
spread at all large depths.
[[theory/g1_tower/L13514_finite_entry_price_and_box_capacity/_index|L13514 (tier 0) gives about a^2 bits for every word of at least about 2 a^2 blocks, and shows that a box of digits chosen without the word holds no more]].
Every
mechanism on file prices a word only up to a length that is a power of
d, or only when the word has a regularity; the plateau has `2^(d-6)`
letters. A bound that is unchanged when the set of followers is
multiplied by a unit cannot work, a bound that holds for rational
followers cannot work, and no tool on file handles a number of terms
that grows with the depth. The family is open.

The
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/dilation_transport|original-graph dilation and return comparison]]
instead constructs growing normalized analytic corrections at one integer
source. L3734 retains the complete joint dilation balance; L3735 gives
centered outer-factor corrections with exact full Gram energy and periodic
controls. L3736 certifies that an earlier normalized saving can be erased
by a complete return, even for a finite bidisk polynomial. These results
are author-recorded, tier 0. The cumulative return forcing minus new
full-metric savings remains unbounded by the available inputs; no cofinal
H1 estimate or exclusion follows yet.

[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]] rephrases this horn as
tape infinitude: divergence and H1 are word conditions, leaving integrality of
the actual 2-adic seed as the obstruction. It is an equivalence, not a proof
of the horn. Its repaired mathematical statement, disclosure surfaces, and
vacuity-family witnesses are present, including both parallel witness modules.
The row is `proved`, tier 0, with a Lean rendering; its repaired whole-statement
and fidelity obligations are still open.

The
[[research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/seed_irrationality|dyadic
block witness has an independently reviewed seed-irrationality argument]]:
completing selected prefixes by ones gives rational approximants whose
exact 2-adic errors beat their ordinary heights. Its exact word argument
establishes DIV* and H1/TENDING. Its whole-conclusion review and
separate passing grade retain the exact scope and helper-method
qualification. This supplies a TIF* instance for one designed word;
it does not settle the other word families or the full horn.

[[theory/g1_tower/L765_perron_schedule_seed_transcendence/_index|L765
proves linear independence of 1 and both individual series values
over the algebraic numbers on its finite cone]] at tier 0. The words
satisfy DIV*/TENDING and have transcendental seeds. A putative
relation would put a tail and finitely many subsequent terms in
one of finitely many proper subspaces by the finite-place Subspace
Theorem. Growing valuation gaps exclude every fixed relation.
The adverse review concerns a different argument. Its
[[theory/g1_tower/L765_perron_schedule_seed_transcendence/_refutation|common-scale
family]] contradicts the general near-unit theorem proposed for a
coset argument. The direct proof avoids that theorem.

The
[[theory/g1_tower/L821_primitive_matrix_seed_transcendence/_index|primitive-matrix
theorem L821 excludes the whole positive-projection Perron stratum at
tier 1]]: every valid positive-run, positive-gap schedule on a
fixed primitive nonnegative integer-matrix orbit has transcendental seed.
Finite prefixes, singular matrices, reducible characteristic polynomials,
and bounded positive gaps are allowed. Its proof uses
[[theory/g1_tower/L823_lacunary_run_seed_transcendence/_index|L823's
fixed-cluster degree bound]], which applies Corvaja–Zannier (2002),
Theorem 4, to a moving tail and finitely many exact units. This proof
does not consume the unresolved analytic coset-cover premise.
The 7B/11B x^5=x+1 family has DIV*/TENDING and lies outside every
tail of L765's cone. L823 also proves seed transcendence for every
paired-dyadic word with arbitrary bounded positive gaps. Their
[[theory/g1_tower/L823_lacunary_run_seed_transcendence/evidence/verify/_index|whole-conclusion
review and passing grade]] retain the polynomial-boundary correction,
with L823 accepted before L821. These reviews do not cover L765's
separate independence proof.

[[theory/g1_tower/L822_cascade_tower_seed_irrationality/_index|L822]]
proves irrationality of THEOREM T's literal cascade-tower seed at
tier 1. Its three-unit approximation is independent of the
tower's candidate membership assertions and of L696–L699.
[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_index|L824]]
uses cancellation in the rational normalized tail to exclude an
arbitrary-choice near-critical family with linear run depths. Its
DIV*, TENDING and strict subcriticality are proved directly.
The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/finite_unit_seed_exclusion|combined
sketch]] gives an explicit logarithmic-depth DIV*/TENDING family
that defeats both fixed-cluster criteria. No full horn exclusion
follows. These value arguments have separate whole-conclusion
reviews and passing grades at tier 1; the remaining uniform approximation
suppliers retain author standing and their stated gaps.

For the logarithmic-depth family, the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/_index|residual-certificate
argument]] refutes a uniform short evaluated pair at the fixed degree cap on
actual binary-choice windows. Degree slack repairs the two-run subclass and
supplies short formally independent rows in the stated module-degree branch.
Evaluated independence at the rational point and coverage of the rational
exceptions remain open. The separate
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/run_prefix_normalization/_index|run-prefix
normalization]] prices ordered gap discrepancy and gives a conditional
height margin; it does not supply affordable windows for every DIV*/TENDING
word. Its literal word controls show that TENDING can coexist with arbitrarily
long bursts of bounded odd-run depth. These are author-recorded results;
neither all-run depth growth nor a general window supplier follows from H1.

[[theory/g1_tower/L604_toll_transfer_seed_lift/_index|L604]] gives the exact
toll-transfer seed-lift law, and
[[theory/g1_tower/L605_toll_selected_subcritical_family/_index|L605]] gives two
toll-selected subcritical families with `beta(N) -> infinity`. Both are tier 0.
They exclude those explicit families, not the concentrated word `w*` and not
L527. The
[[research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/_index|digit-forcing]]
Mahler package L696–L699, with its `periodic_gap_family_reach` companion, is
also tier 0. Its scope is the stated schedule grammar. The owning approach
records the broader independently verified
[[theory/g1_tower/L781_tower_mahler_linear_obstruction/_index|L781 obstruction]]:
the literal tower series has no nonzero finite linear Mahler relation at
any integer base, and no finite common-base rational-affine auxiliary
system can recover it. Signed consecutive-block telescoping does not
evade that result. Its exact evaluation identity preserves the odd-branch
constant; the proof uses none of L696–L699. Value-only identities,
nonlinear or non-rational recovery, unrelated substitutions or bases,
and infinite or level-dependent systems remain outside the conclusion.
No seed irrationality or nonintegrality follows from that formal
obstruction. L822 supplies the separate value argument above.
Bounded-gap reach within that Mahler grammar is exactly eventual
periodicity at the recorded candidate standing; L823's arithmetic
exclusion also covers aperiodic bounded gaps.
The digit-forcing alignment bridge has an independent
six-part verification record distinguishing narrow refutations from surviving
cores.

The
[[research/spine_potential/g1_tower_kill_l527/routes/pair_rigidity_saturation/_index|pair-rigidity saturation route]]
(author-recorded, tier 0) proves, for the saturation-first `(6/5, 3/10, 3/20)`
designed schedule and every integer `d_0 >= 24`, that no two consecutive blocks are
unsaturated, that the carry-corrected deficit diverges on saturated indices, and
that the designed word has no nonnegative integer realizer. The schedule also
satisfies its stated H1/TENDING and DIV* word conditions. It is a sub-critical
family kill outside the parametric wedge. Its two-gap selector does not
cover the fixed-gap `w_R` or `w*`.

[[theory/g1_tower/L1450_unequal_toll_pair_exclusion/_index|L1450 supplies the fixed-gap `w_R` exclusion]]
at author tier 0, for every positive initial depth. Comparing the two
actual unequal Mersenne tolls forces half-depth saturation in every
adjacent pair from depth 500. Carry-preserving seed bounds then diverge,
excluding an integer realizer while retaining the word's H1/TENDING and
DIV* properties. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/_index|adaptive-carry argument]]
keeps the remaining general supplier explicit: select affordable windows
with sufficient residue floors on arbitrary orbit-selected H1 tapes,
including slow depth ramps and shallow-run bursts. L527 remains open;
the word `w*` lies outside L1450's schedule hypotheses.

The
[[research/spine_potential/g1_tower_kill_l527/routes/sunit_alignment_bridge/_index|S-unit alignment bridge]]
records normalized nondegeneracy and leaves a growing-term-count `p`-adic
finiteness statement open. Its core is author-recorded at tier 0. The
[[research/spine_potential/g1_tower_kill_l527/routes/sturmian_corridor_annex/_index|Sturmian corridor annex]]
has an unverified tier-0 candidate for B3. The
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|ledger-rate]]
and
[[research/spine_potential/g1_tower_kill_l527/doors/recycling_funnel/_index|recycling-funnel]]
approaches need a divergent-side demand-rate law and a recycling composition
that threads the relevant fibers. Finite-window additive versions are dead.
A surviving rate argument must instead supply an ineffective per-orbit tail
law, or a functional `Psi(w,K)` that lower-bounds every realizer and tends to
infinity on the residual cell.

The author-recorded
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/moving_threshold_recurrence/_index|exit-price recurrence screen]]
gives an exact residue-class null and an endpoint-only short-return
count. The count supplies no lower exit payment and uses no TENDING
hypothesis. Suffix-pd selection can bias the null, and H1 controls
clearance, not immediate next-anchor depth. The finite census has
raw payment excess and block-deduplicated deficit; neither settles a
divergent-side law. A new TENDING-specific lower-supply or integer-orbit
avoidance argument is still needed. No case of L527 is removed.

The
[[research/spine_potential/g1_tower_kill_l527/doors/kesten_timetable_discrepancy/_index|Kesten timetable discrepancy]]
approach reopens only if a verified statement forces unboundedly many
fixed-band revisits or a forbidden rotation interval, so the forced count
exceeds `O(1)` per band. For general words, packet nonvanishing does
not follow from the alignment recurrence alone: the missing theorem
must control the cofinal family, not isolated packets. L822's value
argument excludes the particular cascade word without establishing
that general amortization law.

A separate route goes through a count of exceptional starts.
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523 (tier 0) reduces L527 to a bound on the odd terms per maximal odd run]]:
if on every orbit segment without repeat the odd terms are at most `a`
times the runs started, up to a multiple of the bit length of the
start, with `a <= 7/3`, then L527 holds. The same claim shows that the
slope `23/10` follows from any power saving in the number
`E_(9/4,32)(H)` of odd starts below `2^H` that keep, over about 32 odd
terms per bit, more odd terms than `9/4` times the gaps on every
suffix, and that a slope below `2.2731` gives the saving back. The
passage from the count to the slope uses
[[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522 (tier 0), the counted predecessor paths of Lau's preprint with a bound for the steps left at every value]],
which is checked by Lean against the preprint's public formal
development and is outside the corpus's Lean tree. What is proved for
every orbit is unchanged:
[[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|L13501 bounds the bit heights of run starts subexponentially in the number of runs]],
and no slope is known to hold.
[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|L13535 (tier 0), clause (b), shows that a slope would also give the uniform linear floor for the even steps that the growth ceiling asks for]];
a slope asks more, since it counts runs and not even steps.
[[theory/spine_potential/L13527_exceptional_starts_logarithmic_density/_index|L13527 (tier 0) weakens the open step for L527 itself]]:
it is enough that the counted starts have lower logarithmic density
zero, and a positive upper logarithmic density would give one integer
with a divergent orbit and long stretches at a critical score. The
counted starts whose orbits repeat have logarithmic density zero, with
no hypothesis. The open step is that density, or the power saving for
the slope. The count is zero for every start below `2^40`, which
decides nothing: no start that small has 32 odd terms per bit before a
repeat.
[[research/g1_tower/power_saving_count_l13523/_index|A research page records the count as measured and a model of it]].
[[theory/spine_potential/L13529_core_above_floor_slope/_index|L13529 (tier 0) gives a second count, with a floor]]:
if no odd start keeps, for 16 odd terms per bit, more odd terms than
`9/4` times the gaps on every suffix without falling below half its
bit length, then the slope `16/7` holds; and a failing slope above
`16/7` gives at least `2^((21/64 - o(1)) h)` such starts of h bits
along a sequence of h.
[[theory/spine_potential/L15000_depth_count_threshold_one_half/_index|L15000 (tier 0) raises that number to `2^((1/2 - o(1)) h)`, so an exponent below `1/2` for the number of such starts is enough for L527]];
it rests on
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795 (tier 0), an explicit count of predecessors that has no independent review]].
[[theory/spine_potential/L13530_no_long_core_above_half_floor/_index|L13530 is the open statement that there is no such start]].
[[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528 (tier 0) bounds their number with no hypothesis]],
with an exponent below 1, and shows that starts above a floor cannot
be produced in number through one target or along one orbit.
[[theory/spine_potential/L13531_two_parity_windows_half_floor/_index|L13531 (tier 0) brings that exponent to `0.9739`]],
by reading more parities of a term than it has bits, through a
published Subspace theorem and with a constant that is not effective;
the same argument bounds the terms of one orbit below X by
`C X^0.94932`, below the entropy bound `0.94995...` of one window.
[[theory/spine_potential/L13532_block_energy_half_floor/_index|L13532 (tier 0) brings the exponent of the count to `0.96928`]],
with the energy of the parity words taken on blocks of letters; a
calculation of that kind cannot go below `0.96663...`.
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533 (tier 0) brings it to `0.9654`]],
below that value, by separating many pieces of the word at once and
charging them together; its estimate holds on every set of `2^h`
consecutive integers.
[[theory/spine_potential/L13537_guarded_count_horizon_171/_index|L13537 (tier 0) brings it to `0.96446`, with the same estimate at the horizon `171/100`, longer blocks and a finer clock]];
what is asked for is an exponent below `1/2`.
[[research/g1_tower/starts_above_floor_l13528/_index|A research page records the measured shells, the two closed routes and a barrier]].
No case of L527 is removed.

## G2 prime: no bounded-depth horn

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/paid_carry|paid carry construction]]
has proper ordinary entries, a negative-level ternary repayment and
actual binary replenishment after original seed exhaustion
(L9395--L9399, author standing). Its full-depth consumer requires
an eventual bound on insertions' distance from either end of their
output odd run. A native signed-carry family gives arbitrarily long
paid pre-descent bursts, refuting a source-uniform initial bound
without refuting an eventual bound for one original.
Cofinal amplitude and that eventual guard remain separate supplier
gaps. The
[[theory/g2_divergence/L9408_paid_capture_amplitude_bound/_index|original-paid negative-capture ceiling is false]],
and
[[theory/g2_divergence/L9409_unbounded_paid_capture_leakage/_index|an ordinary adjacent family has $Q>n^{1/3388}$ after capture and before original descent]].
This defeats universal and subpolynomial ceilings, not every
original-dependent or cofinal estimate. Its outputs converge, and
its sources are not proved divergent H2. The
[[theory/g2_divergence/L9400_binary_macro_ordinary_exclusion/_index|GE_bin ordinary exclusion for infinite $1101110,1110110$ block tapes]]
is explicitly open; their bounded source depth does not supply the
required paid output.
[[theory/models_computation/guarded_mod8/L13508_two_block_first_stage_obstruction/_index|L13508 (tier 0) excludes a first stage of a termination certificate by affine maps over the naturals or the arctic semiring, in every dimension, for this pair of blocks and for the pair `110`, `101` of L9960]].
So that route is closed for both, and what is left is an arithmetic
statement: infinitely many lengths j at which no positive integer below
`2^(qj)` starts 2j blocks, q the length of a block.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/ge_bin|The research page on the block problem states it, with what was computed and what was only reported]].
It is open, and it would give two cases of
[[theory/spine_potential/L10884_aligned_language_small_representative/_index|L10884]].

L683 and L582 are author-recorded (tier 0); L647's equivalence is tier 0
while L683 and L115 read below tier 1. L581 is tier 0 as a whole, despite its
unconditional kernel fragment L581-PI. The DIV/CARRY reduction claims L565,
L566, and L568 are tier 0. The chain
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_deficit_partition/_index|band-deficit partition]],
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/confinement_digit_ledger/_index|confinement digit ledger]],
and
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/carry_nonstabilization_principle/_index|carry nonstabilization]]
is author-recorded at tier 0. It exhausts the named Archimedean mechanism on
its stated families and exposes a pointwise nonstabilization/nonvanishing
input; it does not prove L528. L651 is a tier-0 KS-ledger power-saving bound
under its cited inputs; its source-scope ruling and whole-row audit obligation
remain part of the claim. The
[[research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/_index|carry-flatness instrument]]
poses the counting theorem with its weight-tilted completion remainder; that
remainder remains part of the mathematical target.

The recorded approaches include
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/div_face_direct_kill/_index|direct DIV exclusion]],
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/face_freeze_anchor_form/_index|face-freeze anchor form]],
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/board_composition_path/_index|board composition]],
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/reset_chain_transience/_index|reset-chain transience]],
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/omega_core_reformulation/_index|omega-core reformulation]],
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/pd_word_class_dictionary/_index|pd-word dictionary]],
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/occupancy_capacity_squeeze/_index|occupancy/capacity squeeze]],
and the tier-0
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/band_coordinate_end_to_end_map/_index|band-coordinate map]].
Their owning pages distinguish complete chains from gaps and hypotheses.

The DIV face is closed by the recorded
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/_index|post-floor composition]]:
L683 (tier 0) with L325(e) (tier 1) gives that every divergent orbit is
never-cofinally-tame. This composition still lacks its own claim card. Its
mathematics supersedes the KS-mass approach as a way to close that face while
preserving the latter's results. L393(a)+(b) survived two ungraded
refutation-failed cycles and carry no tier; the whole L393 row is tier 0, and
(c)+(d) have no independent verification. L683 with L393(a)'s factorization
also yields `kill(FD)`: the divergent-reciprocal-sum cell is excluded. No tier
is inferred from that fragment.

[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980 (tier 0)
gives FLOOR an explicit form by an independent route]]: every divergent orbit
has at most `9.03 V^(1-eta*)` values at most `V`, for every `V`, with
`eta* = 1 - H(log_3 2) = 0.0500444...`. So `sum_t 1/x_t < 171`, and the running
maximum exceeds `((T+1)/10)^(20/19)` from time zero. This dominates the
occupancy bound of L609 at every scale. Counts of parity classes of a single
length stop at `eta*`. The
[[research/g2_divergence/occupation_exponent_l980/_index|occupation-exponent
page]] records that barrier and the multi-window non-descent link `(K_kappa)`
that would pass it. A report on that page, not derived there, which a second
reader judged and repaired, obtains the Fourier decay to which the first open
step of its sketch reduces from
[[theory/models_computation/tao_power_rate/L1162_uniform_odd_core_decay/_index|L1162, the open claim of uniform twisted decay at odd integer cores]].

[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index|L13503 (tier 1, conditional on a published Subspace theorem) excludes one residence pattern for every orbit with distinct values]]:
for large X, no such orbit has about `sqrt(X)` consecutive odd steps of
which all but a fraction `10^-10` lie in separated bands `[L, 4L)` below
X. The count behind it is at most `X^0.499` endpoints of odd-clock paths
of length `ceil(0.7 log2 X)` that start and end in the bands. It needs
no hypothesis on depths. It does not prove L528 or a conjunct of it: an
orbit that rises faster, or that leaves the bands more often, is not
touched. Its threshold is not effective, so it says nothing at any
explicit size, and its proof does not reach wider bands or another
clock.
[[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|L13504 (tier 1, conditional on the same theorem and on an exact finite count) reaches bands `[L, 5L)` by a longer argument]]:
with a third octave label, coincidences of sums no longer split
position by position, and the proof counts them exactly, over carries,
on blocks of 120 steps. Its margin below the square root is about
0.0005 in the exponent. For bands `[L, 8L)` the same count gives the
exponent 0.6204, so residence of length about `sqrt(X)` in bands of
width eight is not excluded.
[[theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/_index|L13569 (tier 0), clause (a), proves that on an orbit with H1 residence in bands of width eight is logarithmic: N consecutive odd values, with at most `N/20` of them outside bands `[L, 8L)` below X whose lower edges are a factor 16 apart, have `N <= 12 log2(X + 1) + 20 K_0 + 108`, where `K_0` is the number of pd odd values of depth at most 6 on the orbit]].
Clause (a) uses no other claim. Without H1, by clause (b1) a stretch
of `N >= c sqrt(X)` distinct values almost wholly in the bands holds
more than `lambda N` pd values of depth one, for every
`lambda < 0.0585...` and large X; that clause rests on an exact
finite count. Clauses (b2), (c1) and (c2), and (c3) for `n >= 65`,
rest on L328.
[[research/g2_divergence/band_residence/_index|The pages on residence in bands report, without deriving them, where each count stops without H1]].

The residual consists of never-cofinally-tame orbits with cofinal bounded-depth
pd times. The
[[research/spine_potential/g2_prime_top_density_kill_l528/doors/carry_four_gaps/_index|four CARRY gaps]],
[[research/spine_potential/g2_prime_top_density_kill_l528/doors/coset_minimum_gate/_index|coset-minimum gate]],
and
[[research/spine_potential/g2_prime_top_density_kill_l528/doors/zeta_splice/_index|zeta splice]]
remain research targets, alongside
[[research/spine_potential/g2_prime_top_density_kill_l528/doors/mod2_parity_program/_index|mod-2 parity]],
[[research/spine_potential/g2_prime_top_density_kill_l528/doors/stabilization_bridge/_index|stabilization]],
and
[[research/spine_potential/g2_prime_top_density_kill_l528/doors/steady_drift_lift_forcing/_index|steady-drift lift forcing]]
(exclude positive integer realizers of infinite steady-drift germs).

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|global
CARRY interface]] explicitly adopts global never-cofinal tameness and
separates bounded from unbounded odd-point depth. Its
[[theory/g2_divergence/L785_bounded_depth_survivor_bounds/_index|bounded-depth
survivor bound]] supplies occupancy, reciprocal mass and the scalar
Kummer Cesaro estimate at tier 0, without the general FLOOR input.
Recurrence of consumable configurations remains open. On the unbounded
branch, signed repetition lifts identify the size and interior-address
conditions that an actual-orbit inventory must force. Maximal repetition
alone does not bound the lift. The accompanying number-wall period test
constrains a specified finite-state coding model and does not supply the
inventory or a windowed-minimum theorem.

On the canonical depth-{2,3} unit-gap cell, the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/steady_drift_return_residual/_index|steady-drift return residual lead]]
records, at tier 0, the PB4 realizability verdict: the countable class of
pair-balanced germs whose source zero/one set is eventually a quadratic
progression, including PB4's germ `d*`, has no positive integer realizer, from
the consumed author-recorded seed identity (THEOREM U, at tier-0 candidate
standing) and the 2-adic irrationality of Tschakaloff values; an effective
prescribed-prefix bound and an uncountable window-exclusion class follow.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/complement_splice_selection/_index|complement-splice construction]]
supplies a separate independently reviewed exclusion on the explicit uncountable
aperiodic class AC. Its depth germs have finite collision excess and lie
outside QP and TW; its sources are not eventually shifts of Thue–Morse,
paperfolding or their complements.
[[theory/g2_divergence/L798_complement_splice_modular_selection/_index|L798]]
supplies `Q=1+X^L` of height one, with `Q(1)=2`, in the unshifted order
window at unbounded levels. The positive-integer exclusion composes this
selection with THEOREM U, I.5/(0.1) and SM0–SM2 at the precise
interfaces covered by the whole-conclusion review and passing grade.
Their enclosing packages are not promoted outside that use; L683 is not
consumed. The separate
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sign_run_exclusion/_index|sign-run argument]]
uses L797's rational-value bound to exclude sources with unbounded
right-maximal anti-agreement scores. Its fixed-weight measure bound supplies
no pointwise statement about positive integer realizers.

A different structured restriction is
[[theory/spine_potential/L1568_rudin_shapiro_source_exclusion/_index|L1568's author-recorded Rudin-Shapiro source exclusion]].
Its explicit three-row determinant proves independence of
\(1,R(q/p),R(-q/p)\) in \(\mathbb Q_2\) when \(q\) is a power of two,
\(p>q\) is odd and \(q^{11}>p^9\). Its source-selected refinement
uses integrality or positive real forcing to choose a cheaper fixed
minor, excluding normalized integer chains and the stated positive
fixed-suffix chains already when \(q^{11}>p^7\). Full linear
independence is only claimed at the first threshold. It excludes fixed Rudin-Shapiro
orderings of the native pairs with ratios \(9/8\), \(243/128\) and
\(2187/2048\), including fixed suffixes. Its finite-defect extension
retains the last-error denominator. Arbitrary-order acquisition and
each complete binary language remain open; the strict criterion fails
at \(3/2\).

The separate author-recorded
[[theory/g2_divergence/L773_nested_antiperiodic_selection/_index|nested
anti-periodic construction]] supplies a computable source and an uncountable
class with bounded signed-agreement scores, actual qualifying jumps, and
height-one selectors with value four at one. Its
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/nested_antiperiodic/three_block_transfer|223/322
transfer]] derives its own affine seed identity at `1024/2187` and its own
modulus `1163`. It excludes an aperiodic class outside pair balance at tier 0.
The `222/322` extension has weights depending on cumulative choices; a
relation among the signs need not annihilate those weights. That transfer
requires a new kernel and height argument.

P5 and rung (ii) stay open. For general aperiodic pair-balanced sources, the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|sum-modulus criterion]]
still needs sufficiently short kernel vectors with `Q(1)` nonzero modulo
5 or 23 at infinitely many levels, or another value-nonvanishing input.
The finite height table and the designed classes do not supply that
general selection. The three-block extension also covers only its specified
classes, leaving the full P5 germ family open.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/doors/twisted_continuant_invariant/_index|twisted-continuant]]
approach reopens only through a quantity other than net in-block Archimedean
contraction, or a recorded primitive-hit/fast-valuation exhibit beyond its scan
fences. The dead
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/forced_window_reduction/_index|forced-window reduction]]
requires a non-finitary, divergence-only family cut satisfying all three
conditions: it contains divergent events; it excludes every finite
integer-prefix event; and its decider is neither value-comparable from below
nor of linear-corridor type.

### The paperfolding instance and its limits

The carry-nonstabilization page, section 7.3, closes the named instance
`T_pf(128/243) not in -(27/2)(269/115 + Z_{>=0})` by prior art. Its
clause-by-clause source read applies the Remark after Bugeaud–Yao Theorem 3.1
at `(p,w,r,s) = (2,7,1,243)` to the paperfolding series `G_(0,2)`, then uses
the proved affine transfer to obtain transcendence in `Q_2`. The source read
is author-recorded. The Remark's transcendence leg rests on the carded Wang–Xu
theorem, with a proposed second cover by the carded Wang 2006 Theorem 1; both
applications, and the independence of the second cover, are unverified author
reasoning, and each source card's retained verification record is a scoped
FAIL of its original transcription, repaired only at author standing. This
does not close the general nonstabilization problem or justify re-opening that
point instance as unsolved.

The exact-integer partial remains useful methodology: if the value is `p/q`
in lowest terms, then `max(|p|,|q|) > 2^617`; all 110 examined degrees are
certified. The corrected crossing criterion travels with that result. The
elementary truncation approach is dead by its height telescope. The remaining
audit seams are resummation legality (THEOREM U), even-period counting (LEMMA
M(1)), the odd-`K` alternating factor (THEOREM W), `|u|` growth (U2(iii)),
and the truncation-height telescope itself.

## Positive source transport and countable integer heads

The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/_index|positive-source transport sketch]]
keeps one summable positive atom on every integer burst state. Its energy
criterion is equivalent to convergence. L5150 gives an exact bounded-error
reduction to a single-halving core, but L5151 refutes a fixed smooth envelope
for the actual evolved forcing. The
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/head_grammar|literal head grammar]]
retains sparse exponent labels and coupled valuation tails: L5155 supplies
a shifted head, L5156 an unbounded excursion family, and L5157 bounds the
entire correction cost by the original logarithmic height moment.
L5162 enlarges the paid excursion domain to 4s>=3d with an explicit
eighth-power original-record guard and the same occupation-error bound.
These are author-recorded results, not an estimate on the surviving positive
occupation.

The remaining link is exact: each original atom makes only finitely many
record decreases and can then retain an uncontrolled actual Q tail. A finite
contracting catalogue at the two fixed roots H or 3(H+1)-1 misses arbitrarily
deep t=2 ternary classes. The countable excursion guard also misses an
explicit infinite family whose chosen inverse branch ends at a multiple of
three. Neither obstruction excludes all adaptive heads or later roots.
L5158 gives a complete later-endpoint predecessor split and integer-shadow
pruning through q=r odd letters; at q=r+1 an explicit fractional carry
must be retained. Global production and sublinear residual energy are open.
The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/inverse_constructor|guarded inverse construction]]
has a complete first-crossing bound at every fixed odd budget (L5160),
an exact first fixed-shadow clock (L5161), and literal ladder class
certificates (L5163). The all-clock ternary-reserve barrier L5159 applies
only before the original reserve is exceeded. The coupled source
(16,28223), with excursion valuations (d,s)=(4,1), remains uncovered
at the stated q<=b+12 frozen-root budget and by every single incoming
fiber along its excursion chain. The
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/symbolic_prefixes|compatible-prefix construction]]
gives a paid negative-17-cycle head (L5164), preserves the low-secondary
condition on a successful subprogression, and compresses mixed-prime
prefixes captured by fifteen known negative-cycle phases (L5165).
Exact realization at every evolved pre-descent state still gives no
original-record improvement for the principal and triple-corner sources
at the tested slope-matched meetings. The complete two-head test also
fails there. L5166 exhausts all inverse paths inside a finite principal
height envelope: a smaller partner meeting its first 21 Q states must
have intermediate rank above 14979412324540. Larger excursions,
transient shadows and later compatible meetings remain outside these
obstructions. A universal strictly-before-descent producer is itself
false at H=7; it is stronger than the actual target.
L5167 pays logarithmic local costs from a finite log-square source
moment under constant-factor original-record decreases. This remains
a signed correction bound, with no estimate of the surviving positive
occupation. Finite guard coverage alone does not control its original atom.
The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/transport_limits|class-mass and excess-length analysis]]
explains why signed class conservation is not a general no-go theorem for
such a construction and why a bounded first-endpoint excess is only a
bounded-radius supplier.

The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/pair_returns|coupled-return construction]]
retains fractional carries and both actual integers. L5168 gives a
unit-defect cone; L5169--L5170 realize arbitrary finite sequences of
expanding closed returns on one original pair, without a forward
original-rank decrease during the prescribed path. L5171 bounds any
fixed repeated compound period, while an active single-center valuation
can increase when the word changes. The shifted ternary condition remains
exact. The
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/positive_forms|positive-form continuation]]
retains actual earlier growth and full ternary-content cancellation.
L5179 bounds repetitions on one original, but full-language codes can
have either bounded or unbounded repetition score. L5180 identifies the
original positive-form lattice after pullback; L5183 records finite
coupled-form failures and content gains, with its height theorem open.
The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/guarded_exits|guarded-exit construction]]
supplies actual half-rank mergers with logarithmic cost for repeated
blocks or at most four effective expanding blocks (L5181--L5182).
Its terminal guard and block-count hypotheses are not universal.
An actual center8 exit misses both guards, so broader source coverage
and the full residual positive estimate remain open. The
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/symbolic_limits|precision analysis]]
also retains arbitrary-depth sparse numerators and scopes the binary
closure obstruction to its actual finite-prefix hypotheses. Neither
result supplies the all-source occupation estimate.

The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/phase_transport|fixed-progression transfer and phase-budget continuation]]
constructs an all-horizon comparison from a positive full-support source to
one coupled boundary progression (L5193). Its positive occupation estimate
is C-equivalent, with no separate admission gap. L5194 completes the exact
tail normalization and certifies whole paying classes, while L5195 gives
actual counterexamples to one-block contraction, three-block payment and
constant-error odd budgets. L5196 bounds any fixed number of actual odd
runs with unrestricted even tails, using the published Subspace Theorem
and exact partial-sum valuations. Its constants do not control a growing
number of bursts. The remaining supplier must retain cumulative original
height across adaptive blocks or directly bound the positive tail; finite
passing panels and a qualitative growing burst count do neither. L5197's
adjacent return-count bound also permits growth. These results remain
author-recorded and do not prove convergence.

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/_index|growing-burst arithmetic sketch]] keeps the same original through all dimensions. Its complete local relation lattice is already saturated when intervening tails are one or two (L8170), so an anchor, bounded rows and saturation do not by themselves restrict the native itinerary. L8171 gives a positive full-group product floor and a large-parameter obstruction for positive partitions of hypothetical bounded-run, tail-one divergent paths; it leaves small-parameter and other form systems open. L8172 rules out the proposed two-form real-completion product. L8173 qualifies the single-space wording of the quantitative small-parameter source while retaining an elementary finite cover. L8174 pays for consecutive repeated words, but a sourcewise occurrence and amortization theorem remains missing. The exact open link must control all conductor valuations for one fixed positive integer, already in the unexcluded test class with tails one and run lengths two or three. Formal flags and separately realized finite tapes do not supply that link; no divergence exclusion follows.

The [[research/spine_potential/g1_tower_kill_l527/coherent_carry/depth_payment|complete-word depth-payment sketch]]
retains one original-height reserve. H1 forces
unbounded accumulated depth (L12610), while the actual-word potential
has a finite source-height bound and an unpaid cumulative bill
(L12612--L12613). L12616 identifies equivalent depth-average and
fresh-depth second-moment suppliers, without proving any of them.
Repeated defects exclude two regular H1 test words (L12621),
but quadratic switches occur at genuine pd heads after the source
height (L12617, L12619). Source normalization can fall below one
(L12618), and separate primitive floors with arbitrary consecutive-block
memory admit a formal H1 ramp (L12620). The missing bound still
requires one unchanged positive integer source and one original-height
reserve; none of these formal or finite witnesses refutes L527.

The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/renewal_transport|exact renewal transport]]
resolves the bounded-gap grouping test at its precise scope. L5198 gives
primitive actual chains whose displayed grouping cost grows faster than
their original height, while their completed exits remain unpaid. L5199
removes unequal-time mergers inside one exact renewal forest and sums all
nonleast source lifts, with geometric bounds uniform over changing words.
The least source atom is retained: a fixed integer that renews forever
eventually occupies that term at every depth. Its extinction estimate,
positive complementary exit occupation and the other originals remain
open. One complementary five-letter return has a disjoint image code and
a full original first test; mixed internal-state decoding and the original
occupation bound are not supplied by that test.

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/_index|signed native exact sequence]] supplies a positive
paid local division for arbitrary conductors (L8182): its conservative
increment is log2(243*115/128), with integer coefficients, odd denominator
and full primitive content retained. The missing input is now joint:
inexpensive initial rows, relative lifts and coverage of a source-nonzero
direction. Selected near bases do not force rank loss (L8183); native
pointwise multiplication volume can fall below its leading-coefficient
power even at a good final order (L8184); positive rational data can fail
whole-chain volume amortization (L8185). The native cumulative bound is
also false: [[theory/models_computation/growing_burst_arithmetic/L8186_native_cumulative_volume_bound/_index|L8186]]
retains all 48 conductors of a noncontracting m=12 example. The exact
loss balance cancels its leading quadratic terms. At odd-good balanced
orders, [[theory/models_computation/growing_burst_arithmetic/L8187_native_relative_image_saturation/_index|L8187]]
identifies the odd-saturated full image with the native congruence lattice;
least-positive-evaluation selection fails for its entire fiber. Whole-image
reduction gives better paid finite rows, but the relative minimum over all
evaluation multiples and its lift height on one fixed source remain unknown.
No finite calibration closes L529. Formal real shadows do not supply
ordinary integers; the [rational-base analysis](models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/rational_base_limits.md)
retains the exact arithmetic gap and the failed dimension/denominator shortcuts.

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/digit_series/_index|paid digit-series refinement]]
has an exact source-priced Padé consumer (L8194), but its proposed
polynomial short-basis closure fails: L8193 gives a fixed-aspect binary
Toeplitz family whose recurrence component requires exponential integer
height. This obstruction leaves cheap useful rows in other directions.
The live input is one affordable separating row on cofinal prefixes of
the same positive source. Exact finite useful-row tests and a shared-value
counterexample distinguish it from the false basis and functional-identity
inferences. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/_index|all-parity repair]]
handles arbitrary conductors directly, with full original integer lifts.
L8195-L8197 prove finite source divisibility, sharp recurrence gluing and
native parity rigidity; L8198 supplies an actual separating direction in
the hard recurrence component. L8199 eliminates joint rank at most one
and consumes a bounded Gamma-normalized directional price. That price is
the open same-source assertion L8200. Common row/column normalization
leaves exponential native cross-ratios, local companions have additional
prime costs, and a bounded real normalization alone fails on an explicit
aperiodic rational path. None refutes L8200 for one ordinary original. L8201 makes the required
binary-block class GE_bin explicit: its exact 243/128 block growth gives
an exponential lower price and a conditional BQ exclusion without L6000.
The native upper price and unconditional GE_bin exclusion remain open.
No calibration exclusion or L529 proof follows.

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/_index|primitive-source filter and reversed-jet repair]]
keeps that same source. L8214 shows that shortening a primitive dual filter
requires an exact content or rescaling divisor; a low-order shift relation
alone does not create a cheap positive native path. L8215 constructs a useful
binary row conditionally from short vectors satisfying reversed jets. L8216
refutes the single-value-congruence shortcut, and L8217 refutes transferring
the unweighted root-removal factor to the weighted norm. Generic full-index
box, root-rank and weighted certificates miss the source budget. Finite
full-degree index savings do exist, so these failures leave open a
source-specific arithmetic index estimate with a paid geometric conversion,
or an inverse theorem supplying recurrences on a gluing chain. None excludes
GE_bin or either of the two additional block classes, supplies the full native
Gamma price, or refutes every source-specific construction.

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/_index|source-conditioned continuation and differential repair]]
pays the complete delayed-family source transient (L11592), while the
native endpoint comparison retains its factor3^L (L11591). A cheap row
with nonzero A(q/p) can still have zero source value; Bezout pole removal
preserves that zero and forces numerator degree at least the precision
(L11593). Differentiation can leave this annihilator through a simple
determinant root (L11594). Constant combinations cannot restore degree N
on four exact fixed-ceiling inputs (L11596), but reduction by the complete
source-zero polynomial module does restore low degree in the retained
tests and preserves the useful source value (L11595). Its primitive height
and native directional price remain unpaid on cofinal unchanged-source
prefixes. The strongest remaining repair needs a binary-specific
cofactor/content estimate or a paid positive-continuation inverse theorem;
the infinite full-digit ceilings at the same ratios prevent a generic
module-reduction argument from supplying that estimate.

## Cross-horn assembly and keyhole coordinates

L529's
[[research/spine_potential/no_divergent_orbit_l529/routes/cross_horn_live_board/_index|cross-horn map]]
contains five held links and five gaps, joined by the exact horn partition.
Its
[[research/spine_potential/no_divergent_orbit_l529/routes/residual_region_map/_index|residual-region panel]]
and
[[research/spine_potential/no_divergent_orbit_l529/routes/three_cell_partition/_index|three-cell partition]]
organize the geometry. The latter is an equivalent reformulation, not a
reduction; its continuation is
[[research/spine_potential/no_divergent_orbit_l529/routes/bare_cell_deep_entry_budget/_index|bare-cell deep entry]].
The
[[research/spine_potential/no_divergent_orbit_l529/doors/two_horn_factoring/_index|two-horn factoring]]
approach needs both horns. The
[[research/spine_potential/no_divergent_orbit_l529/doors/derandomization_transfer/_index|derandomization transfer]]
must satisfy its two recorded kill tests and concludes no divergence, not entry
into a finite set. Its direct-ideation obstruction and cross-gap possibilities
remain in the research record. The
[[research/spine_potential/no_divergent_orbit_l529/routes/entry_ceiling_ladder/_index|entry-ceiling ladder]]
and CS-R renormalization are tier-0 studies, not complete end-to-end maps.

The shared candidate obstruction is the sign/integrality bit of
`Delta = 2^A - 3^K` at the wild places. Vertical transfer along the S-unit
conductor ladder, including L568's rung-transfer question, studies a coordinate
that the existing magnitude bounds do not settle. This is a research judgment,
not a new reduction theorem. On the charted carrier families the remaining
L527/L528 questions concern the actual cylinder seed or full-modulus phase;
Archimedean deficits and phase-blind summaries still admit counterexamples.
The odd-branch `+1` enters through cylinder carry and deposit recurrences and
must survive the proposed comparison.

L690–L692 record a machine-checked keyhole rigidity core at tier 0. L568's
completion-reading score `Read <=> S = 0` is distinct from the integrality
predicate `NatKR`/`EZ` in the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/_index|keyhole iff program]];
the latter does not consume the former. Its claim
[[theory/spine_potential/L714_keyhole_form_conjecture/_index|L714]] is open with no
tier: equivalence over every stated spread ladder, with the bridge to L315
still an obligation and no conjunct proved. The NatKR rendering remains
fidelity-sensitive across L684–L689. A conditional interface or a coordinate
change must not be read as a proof of any kill.

The author-recorded
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/prefix_mergers|prefix-merger construction]]
preserves the whole future tail, but its tested uniform inverse covers fail:
[[theory/g1_tower/L827_positive_anchor_backtrace_bound/_index|L827]]
prices positive-anchor backtracing and
[[theory/g1_tower/L828_single_run_companion_cover_bound/_index|L828]]
bounds the single-run cover. These results leave adaptive inverse availability
open. The
[[theory/g1_tower/L829_finite_pd_profile_completion/_index|finite pd-profile completion]]
supplies actual natural witnesses without asserting H1. Applied to the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/goodstein_descent/_index|hereditary-base comparison]],
it rules out the proposed local composition and every fixed linear-depth exit
bound; the unrestricted later-exit implication remains open. All three claims
are tier 0, and none proves a conjunct of L714.

The author-recorded
[[theory/g1_tower/L830_ternary_prescribed_pd_completion/_index|ternary-phase]]
and
[[theory/g1_tower/L840_post_support_pd_profile_completion/_index|post-support]]
completions extend this finite-profile freedom. They do not produce one
natural seed realizing an infinite prescribed H1 history. The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse/_index|guarded-inverse
operations]] retain exact phase and height conditions; L831's complete
controls rule out the tested greedy and height-cap policies, while
whole-H1 availability stays open. The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_ancestry/_index|ordered
carry account]] proves live-label preservation and conservative normalized
mass transport in L838, with L839's finite pd-floor recycling controls.
Those currencies supply no irreversible consumption law. The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/continued_fraction_lifts/_index|continued-fraction
transfers]] also retain their exact denominator and height obstructions.
The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reciprocity_transport/_index|quadratic-symbol
transport]] retains primitive content and the positive reset carrier.
Its moving symbols do not telescope, and actual pd triples defeat the
proposed symbol-preserving pair lift. Reanchoring restores the endpoint
identity at a conductor dividing the initial core. A different transport
and an incompatible endpoint forced by the whole H1 tail remain missing.
All these results are tier 0; a new whole-H1 arithmetic coupling remains
necessary for the keyhole exclusion or the cross-horn demand law.

### Orbit-free sufficient conditions

Seek statements `K` in residue, digit, or tape coordinates with an auditable
`K -> Collatz` certificate. The truth of `K` is a separate research question;
even a plausibly false sufficient condition can expose useful mathematical
structure. A candidate must have no orbit quantifier, factor its implication
through the precise kill shells it addresses, and offer an independent truth
question in a named mathematical domain. A strict weakening `K'` needs both
`K -> K'` with strictness and a new `K' -> Collatz` certificate. If the converse
`Collatz -> K` also holds, the candidate is equivalent to Collatz and cannot
have a strictly weaker sufficient successor; it is an alternative coordinate
surface, not a truth reduction.

The author-recorded tier-0 families are
[[research/spine_potential/reaching_one_iff_kills_l315/leads/anchor_coordinate_sufficiency/_index|anchor-coordinate sufficiency]],
[[research/spine_potential/reaching_one_iff_kills_l315/leads/integrality_floor_sufficiency/_index|integrality-floor sufficiency]],
and
[[research/spine_potential/reaching_one_iff_kills_l315/leads/coset_minimum_descent_sufficiency/_index|coset-minimum descent sufficiency]],
with the `anchor_horn_split` and `delta_partition_truth_cell` companions.
Their certificate chains and orbit-free scope need independent verification.
The earlier record draws on [[../library/korec_znam_1987_note_3x1/_index|Korec–Znám]], [[../library/monks_2006_ap_sufficiency/_index|Monks' sufficient
sets]], [[../library/bohm_sontacchi_1978_cycles_given_length/proposition_5|Böhm–Sontacchi]], [[../library/berg_meinardus_1994_functional_equations/_index|Berg–Meinardus]],
Simons–de Weger, and the corpus's own
fragments. Conditional implications can be kernel targets while `K` stays
open. A separate hardness direction asks for reductions to or from other hard
problems, conditional implications, a precise universality boundary, and
unification of the corpus's barrier theorems; merely naming another hard
problem supplies no implication.

## The growth ceiling: no orbit of odd density one

[[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984]] (open)
asks that every positive orbit have upper odd density below one; by
[[theory/g2_divergence/L982_growth_exponent_odd_density/_index|L982]]
(tier 0) this is the first improvement on the exponent `log(3/2)` of the trivial
ceiling `x_t + 1 <= (3/2)^t (x_0 + 1)`, and such orbits form the fast end of
L529's divergent orbits.
[[theory/g2_divergence/L983_superlogarithmic_even_step_floor/_index|L983]]
(tier 0, from L823) gives the even-step floor `E_t / log t -> infinity`,
with no rate.
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534 (tier 0) gives the best floor proved for the even steps]]:
`E_t >= (log2 t)^2/400` up to a term in the seed, from `2^1000` steps
on, by an elementary and effective argument that uses positivity and
integrality together; it cannot give a power of t, and a remark on its
proof page shows that its estimates give no larger order than
`(log t)^2`, with any choice of windows and grids.
[[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|L13501 (tier 0), clause (i), gives a floor for the runs]]:
at least about `(ln t)(ln ln t)/530`, with explicit constants, at
times too large to compute with.
[[theory/g0_cycles/L13550_deepest_half_crossing_ceiling/_index|L13550 (tier 0), clause (b), gives the best constant proved for that floor, `1/C` with `C < 48.96`, in the limit]].
The
[[research/g2_divergence/growth_ceiling_l984/_index|growth-ceiling attack]]
records the surviving density-one words, with unboundedly many runs in
every window of a fixed multiple of the bit length. The approximants by
truncation and the balanced Tschakaloff–Padé pair
stop at one base mismatch: precision grows like `2^t` while heights grow like
`3^(O_t)`. That mismatch fixes L823's cluster threshold `log_2 3` and the
density threshold `3/(2 log_2 3) = 0.9463...` of the single-value
Tschakaloff–Padé pair of L774's shape; the Siegel-lemma pairs of L777–L779 are
untested at density one.
[[theory/g1_tower/L3964_rectangular_single_component_certificates/_index|L3964]],
[[theory/g1_tower/L3432_affine_depth_bank_irrationality/_index|L3432]]
and
[[theory/g1_tower/L10444_arithmetic_ramp_source_height/_index|L10444]]
(each of tier 0) pass the mismatch on arithmetic ramps: their
unbalanced pairs have a precision up to `1.0208` times what the
mismatch demands, and no positive integer has a tail of runs of
lengths `A j + D` with a constant number of even steps between them.
The linear ramp `1 0 11 0 111 0 ...` is among them, and its 2-adic
seed is irrational.
[[theory/g1_tower/L3335_three_phase_mixed_grid_supplier/_index|L3335 (tier 0) excludes the ramps with run lengths `d + ceil(j/3)`]].
Ramps whose run lengths are eventually `a + D t` and `b + D t` in turn
are excluded on a published theorem, and
[[theory/g1_tower/L13539_alternating_ramp_exclusion/_index|L13539 (tier 0) proves the cases `c j + d + (j mod 2)` with no outside premise, with a lower bound for the start of a finite prefix that is linear in the number of steps]].
[[theory/g1_tower/L13541_periodic_phase_ramp_exclusion/_index|L13541 (tier 0) does the same on the ramp `4j + 5 + b_j` for bits of period at most three, in every phase, and for two families of words with long windows of periodic bits, one of them with bits that are not eventually periodic]].
The ramp whose run lengths are perturbed by the Thue–Morse sequence
is open, by the search recorded on the attack's page: the pairs
recomputed for it lose the margin at every order tested.
The attack records a separate reason for each of the
other methods, and conditional reformulations through Rozier's Lower Bound
Hypothesis and Mazur's predecessor theorem.
[[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|L13506]]
(tier 0) reduces the explicit form to the growth of one sequence of integers,
the largest state `M_k` of a finite game with k paid moves: a bound
`M_k <= A^(k+1)` gives a linear floor on even steps uniform in the seed, and
it is equivalent to power decay at the integers of the Fourier transform of
one self-similar measure. Neither is proved.
[[theory/g2_divergence/L13512_uniform_seed_even_step_floor/_index|L13512]]
(tier 0) proves `ln ln M_k = o(k)`, with constants that are not effective, and
from it the floor of L983 with one constant for every seed:
`E_t >= A log t - C_A (1 + log(n + 2))` for every `A`. That is still a
multiple of `log t`.
[[theory/g2_divergence/L13515_game_bound_digit_forms/_index|L13515]]
(tier 0) gives equivalent forms of the exponential bound and of the
polynomial bound `ln M_k <= C (k+1)^d`, in terms of one integer recursion,
the digits of one division by `27/8`, and 2-adic valuations of polynomials
with few terms.
[[theory/g2_divergence/L13516_one_ratio_digit_hypothesis/_index|L13516]]
(tier 0) isolates a hypothesis on the single ratio `2/3`, that `m (2/3)^j` is
far from the integers for at least `c log m` indices: it follows from the
exponential bound, is equivalent to power Fourier decay of a biased Bernoulli
convolution of ratio `2/3`, and would give `E_t >= c' sqrt(t)` up to a term
in the seed. Neither hypothesis is proved. The estimate `M_k <= A^(k+1)` is at
least as strong as the link it replaces, and it asks for the same thing, a
2-adic bound for ordered sums of terms `2^a 3^b` that is uniform in the number
of terms.
[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|L13535 (tier 0) proves that the uniform linear floor, `E_t(n) >= c t - B (1 + b(n))`, is equivalent to four other open statements]]:
a uniform saving in the height; the 2-adic bound for the staircase
sums, uniform in the number of terms; an empty count of the positive starts
below `2^h` with at most `h/100` even steps among their first `D h`,
which is also a signed sum over ternary digits; and, with L13522 for
one direction, a bound for the mixed moment over `[0, 2^h)` at the
horizon `6.528...`. Toward the empty count, what is proved for the
positive starts below `2^h` is a budget of the order of `log h` even
steps at a clock proportional to h, and the budget `h/100` only at the
clock `2^(3 sqrt(h))`.
[[theory/g2_divergence/L13540_neighbouring_row_repair_criterion/_index|L13540 (tier 0) reduces the empty count to an open bound on the quotients of one root descent, on a pair of short polynomial rows that it supplies from the word; it proves no floor]].
[[theory/g2_divergence/L13536_few_even_steps_counts_and_fibers/_index|L13536 (tier 0) counts the starts with few even steps]]:
in any set of `2^h` consecutive integers, at most `K^(s+1)` have at
most s even steps among their first `h^(1+eta)`; and the integers that
reach one endpoint at one time with s even steps number at most
`C v^s` for every `v > 1.5814`, and at least about `(3/2)^s` for some
endpoints. With L13534 these counts bound the mixed moment on
`[0, 2^h)` below the weight of the single start `-1`, past the horizon
`6.528...`, in three cases: at a tilt that grows with h, for the
starts that end in one short interval, and at a clock that is a power
of h. Each bound fails on the mirror interval, and none bounds the
whole sum at a fixed tilt and a clock proportional to h.
[[research/g1_tower/mixed_mass_past_bit_length/_index|A research page on the mixed mass records the limits of a bound on every interval, why a proof must use that the interval is the first one, and why a count by single endpoints says nothing about the starts with at most half of their steps even]].
[[theory/g2_divergence/L13538_odd_count_horizon_criterion/_index|L13538 (tier 0) says what a bound on the first interval would give]]:
on L13522, a loss below an explicit allowance at any horizon past
`2 kappa = 4.818...` gives that every orbit reaches 1, and so does a
count, few starts below `2^h` with `2.51 h` odd terms among their
first `5h`. No bound on every interval has so small a loss, by
`(2/5)(L - 2 kappa) log2 z`, and no such bound is proved.
No link toward L984 has moved.

## Scope barriers and kernel work

**The sign test.** The `3n - 1` twin's cycles refute sign-blind conclusions
that forbid such cycles, force every orbit to dip, or force reaching one.
Those cycles alone say nothing about divergence. Divergence arguments face
their own constant-stride ghost and almost-all/all barriers in
[[theory/wall/_index|the wall chapter]]. A successful comparison must explain which
actual sign, phase, seed, or integer-realizability condition defeats the
relevant counterexample.

**Automatic-order scope.**
[[theory/models_computation/L5450_finite_rectangle_height/_index|L5450]]
excludes well-founded finite unions of global Cartesian products from
containing the unbounded Collatz chains. It does not exclude synchronous
automatic relations: numerical order separates the classes. The
[[research/models_computation/automatic_order_exploration/_index|automatic-order exploration]]
also gives an automatic well-founded order orienting every odd edge,
lexicographic descent in \((v_2(n+1),n)\), which fails at \(6\to3\).
Adding that edge creates a two-cycle with an existing comparison.
[[theory/models_computation/L5451_deterministic_comb_criterion/_index|L5451's finite comb graph]]
tests well-foundedness once irreflexivity and transitivity are established;
finite cousin cycles show why those guards cannot be omitted. No
synchronous binary regular relation in numeric alignment is irreflexive
and transitive and contains every nonterminal Collatz edge: that is
L9486, cited below. L5450, L5451 and L9486 are author-recorded, tier 0.

The
[[research/models_computation/automatic_order_exploration/constructions/_index|specified replacement comparisons]]
handle \(2\to1\) and \(6\to3\) but fail other edges. Exact automaton
emptiness checks cover irreflexivity, transitivity and every nonterminal
edge, including unequal word lengths and both cousin maps.
[[theory/models_computation/L7600_expanding_periodic_local_order/_index|L7600]]
excludes finite-centre valuation keys with numerical tie-breaking by forcing
increasing accepted pairs near a dense set of expanding periodic points.
[[theory/models_computation/L7601_endpoint_window_order_obstruction/_index|L7601]]
excludes comparisons determined by bounded endpoint windows and a common-prefix
state. These are author-recorded structural obstructions. Bounded-offset
valuation orders and even a length-parity key escape the latter class, so
it does not exclude arbitrary middle-run states. The exact affine relation
\(8y=9x+10\) exhibits an integer divisibility budget that prevents free
suffix steering. By L9486 no synchronous regular comparison in numeric
alignment handles compositions across different parity blocks with
irreflexivity and transitivity on every edge.

**Regular invariant and additive-cost boundaries.**
[[theory/models_computation/L9486_no_automatic_strict_extension/_index|L9486]]
excludes the specified synchronous binary regular strict transitive
extension of every shortcut edge.
[[theory/models_computation/L13430_orbit_pair_relation_cycles/_index|L13430 gives every synchronous relation that contains the halted orbit pairs a cycle through a positive integer not divisible by 3, transitive or not]].
The
[[research/models_computation/odd_normalized_binary_costs/_index|odd-normalized cost construction]]
replaces that comparison with accumulated finite-state costs, but
[[theory/models_computation/L9488_additive_binary_cost_obstruction/_index|L9488]]
excludes every nonnegative rational additive normalized binary readout, and
[[theory/models_computation/L9489_parity_window_cost_obstruction/_index|L9489]]
excludes every finite additive reader of the specified canonical parity
window. Both use literal ordinary-integer families with correlated guards.
They do not refute convergence or arbitrary nonlinear comparisons.
The changed
[[research/models_computation/base_six_costs/_index|full base-six construction]]
has an exact finite carry product and conditional natural-tuple descent;
[[theory/models_computation/L9490_base_six_cost_census/_index|one and two
states fail exactly]].
[[theory/models_computation/L9491_mixed_radix_additive_obstruction/_index|L9491 excludes arbitrary finite additive readouts]]
in every fixed mixed radix 2^a 3^b and binary-plus-ternary additive sums.
It uses cylinder steering and AP-window means on literal odd chains.
[[theory/models_computation/L9492_regular_bounded_odd_height/_index|L9492]]
shows that a regular bounded-odd-height set is finite in every radix not a
power of two, forcing properness of any paying integer matrix readout.
[[theory/models_computation/L9493_expanding_register_obstruction/_index|L9493]]
excludes uniformly expanding sequential, strictly positive matrix and
diagonal matrix readouts. General sparse non-diagonal registers with
[[research/models_computation/base_six_costs/registers|correlated cone certificates]]
remain open. Finite sample fits have actual counterexamples; solver
timeouts remain UNKNOWN, distinct from the analytic obstructions. All these claims have
author-recorded standing.

The binary
[[research/models_computation/correlated_arithmetic_readouts|correlated arithmetic-readout construction]]
has a complete source and double-image product but no all-unit payer or
complete paying cones. Its exact joint finite fits have ordinary
counterexamples; its selected-bank duals leave explicitly priced escapes.
[[theory/models_computation/L10954_payer_periodic_growth/_index|L10954 forces a putative payer's periodic growth to its uniform exponent]]
and yields a necessary constant-spectral-radius productive component.
[[theory/models_computation/L10955_binary_positive_product_obstruction/_index|L10955 excludes a positive product of the whole binary core]],
including a halted constant offset.
[[theory/models_computation/L10956_zero_exponent_natural_payers/_index|L10956 extends the positive-exponent obstruction to general sparse and reducible payers]],
forcing polynomial growth in binary length and a regular marked-path form.
[[theory/models_computation/L10957_payer_polynomial_degree_transfer/_index|L10957 transfers maximal degree to complete components and full-matrix collisions]],
using an explicit published ambiguity premise.
[[theory/models_computation/L10958_linear_natural_payer_obstruction/_index|L10958 excludes all linear natural readers, including terminal gates]].
Unconditional leading-mass equality and unrestricted progression averaging
are false. Degree alone does not control the next-order maximum.
[[theory/models_computation/L10960_correlated_collision_moments/_index|Two exact guarded quadratic moment calculations]]
are first tests of the remaining coefficient comparison, not a universal
drift theorem. [[theory/models_computation/L10959_polynomial_reader_bank_separators/_index|Five exact finite sub-cone duals]]
leave the full ordinary-gated product bank undecided; raw factor growth
cannot exclude masked products.
[[theory/models_computation/L10967_finite_natural_binary_payer_obstruction/_index|L10967 gives a general finite natural binary payer obstruction]]
using capped degree layers, residue-preserving junction edits, exact
canonical rational strips and a shrinking-density telescoping argument.
It covers arbitrary finite noninvertible diagonal monoids and the scalar
readouts in the complete arithmetic closure, with independent scrutiny
still outstanding for its author proof and named premises.
[[theory/models_computation/L10968_ternary_pattern_bank_separator/_index|An eleven-row exact dual excludes a specified 1561-column ternary bank]];
arbitrary ternary readers remain outside both exclusions. The unrestricted
natural payer and all three ordinary survivor targets remain open. These
results are author-recorded, tier 0, and give no ordinary infinite-survivor
exclusion.

The [sparse matrix boundaries and binary repair](models_computation/base_six_costs/sparse_and_binary.md)
retain positive-product and irreducible weighted-track exclusions
(L9494, L9495), and exact duals for three reset or affine generating
cones (L9496). The countermodels in L9499 block unrestricted reductions
from zero rows to mortality or from zero typical growth to polynomial
pattern counts. Binary odd-part normalization pays every halving edge
identically, but its tested two-register bound-one cone still fails on
odd edges. General coupled binary matrices are open. The necessary
[[theory/models_computation/L9497_binary_block_integer_exclusion/_index|GE_bin exclusion]]
concerns one positive integer with an infinite tape in {1101110,1110110}.
L9498 proves unbounded literal switching resets for the individual
shifted-valuation block ranks, without excluding the infinite tape.

**The backward-counting barrier.**
[[theory/g2_divergence/kl/L99_sw_full_package/_index|L99]] and
[[theory/g2_divergence/kl/L716_sw_positive_density_second_basin/_index|L716]]
jointly show that the full backward package BX(eps, K) and the literal Q(KL)
basin requirements of
[[theory/g2_divergence/kl/L101_kl_question_routing/_index|L101]] permit a
positive-density second basin in the two-track witness S_W: given L715, B2 = 5R
with lower natural density at least c/5. Separately,
[[theory/g2_divergence/kl/L102_kl_profile_transport/_index|L102]] transports any
genuine uniform-exponent backward-counting floor in its stated class to the
corresponding roots of the family S_W(m) at the same exponent with changed
constants; this is covariance of the class of positive constants and does not
cover a constant-sensitive separation. These are limits on proving universal
convergence to the distinguished attractor from those inputs alone. The bad sets
involved are model-internal complements of that attractor's basin, not asserted
divergent sets, and a second-cycle witness does not obstruct a proof that no
orbit diverges. This is a research judgment consistent with the L100, L101 and
L102 verdicts, not a new theorem.

**Conductor-anchored effective bounds (CV1).** The existing Baker-type
linear-form engines, including [[../library/stewart_1980_two_bases/theorem_1|Stewart's two-base theorem]], Yu's
`p`-adic forms, and Bugeaud–Laurent two-log bounds, do not supply the needed
keyhole/coset-minimum window estimate. Their doubly logarithmic strength in
the value scale falls below the recorded polylogarithmic target. The
[[research/g2_divergence/coset_minimum_reduction_l419/leads/stewart_two_base_engine/_index|Stewart source and crossover]]
records the exact statement, locality/alignment gaps, and finite-scale
comparison. Such references are survey context, not established load-bearing
inputs for the unmet window bound. A changed bound or a special-family
improvement must establish its exact scope and quantitative bridge. A
non-Baker effective-irrationality input needs its own comparison; it is not
excluded merely by the word "effective". Non-anchored counting, character
sums, equidistribution, and positional counting remain distinct possibilities,
with no theorem imported by genre alone. A search by name of the source of the
[[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|Lean
development that proves the Riemann hypothesis and the Riemann hypothesis for
Dirichlet L-functions]], at the cleanup commit its card names, found no lower
bound for linear forms in logarithms, no effective irrationality measure, no
Padé construction and no finiteness theorem for S-unit equations. A search by
name is not a proof of absence, but no formal source for any of these engines
is known there.

**Formalization shapes.** L325 is tier 1 despite its Lean claim declaration;
whole-statement fidelity remains unverified. L581-PI has no separate claim row;
its enclosing L581 remains tier 0. L326's global-cap premise is discharged in
the kernel package, making the L581-PI fragment unconditional at its stated
scope. L577 has a resident L527 statement interface, two explicit fences, and
the seed-27 negative control available for a conditional lift. Consuming an
L527 or L529 statement shell consumes a hypothesis, not a theorem.

L328's recorded derivation uses Rhin 1987 and supports the L371/L372 uniform
tails; its tier 1 covers that derivation, not Rhin's proof. Its Lean claim
declaration proves the measure without assuming Rhin's Proposition, by a Padé
construction, and passes the axiom audit; no whole-statement fidelity audit
of it is retained. L369's `1.04e9`
census exceeds the recorded practical kernel scale; a `native_decide` proof of
it in `lean/Collatz/` is a compiler-assumed accepted proof with
`assumes: compiler` on its card under `docs/compiler_trust.md`, and the
kernel-only pass is owed only when a full problem is closed on it. A named
census predicate plus a proved reduction, or explicitly small-scale clauses,
preserves the distinction between finite computation and kernel certification.

Claim-local unfolded statement digests do not cover shared bare-namespace
dependencies; each `lean/Manifest.json` row's `surface` fingerprint does,
digesting the statement's whole definitional closure, as
`docs/lean_authoring.md` states under "Statement digests and the bare shared
namespace". The fingerprints detect change; a change in meaning still needs a
fresh grade.

## Paid binary-ramp polynomial subspaces

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/_index|original-prefix binary-ramp sketch]]
has a uniform six-direction height theorem, retaining the full polynomial
gcd and specialization costs. It does not yet exclude binary-ramp integer
sources, arbitrary no-33 schedules or all divergent H2 orbits.
[[theory/models_computation/burst_compression/L4491_permanent_specialization_index/_index|A differentiated prime-seven obstruction]]
refutes eventual integral specialization onto the ordinary kernel, even
beyond every modular minimal index; rational spanning and odd-vector
selection remain available. An intrinsic minimal-degree generator also
rules out bounding every generator by primitive exterior Mahler measure.

[[theory/models_computation/burst_compression/L4492_six_paid_kernel_directions/_index|Primitive exterior specialization with degree slack]]
supplies six independent paid integer directions at every order at least
400. Kernel rank does not force source-pair rank two. A paid relation with
coprime Padé polynomials can also fail the weighted first-tail test.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/selection|Adding an explicit companion and jointly saturating]]
repairs the retained coprime example, and every distinct phase of the
tested least-period-five and least-period-ten words passes. The cofinal
choice of such a useful paid subspace remains open. All these results
are author-recorded, with exact replayable witnesses and no independent
review claimed.

## Native phases at moving-height block boundaries

The [[research/moving_height_block_potential/weighted_population|native weighted block sketch]]
retains one original integer, every changing height and the full affine
carry. Its [[theory/models_computation/moving_height_blocks/L9782_native_phase_reduction/_index|clock and first-congruence reduction]]
pays all first-height changes caused by carry, and the Fourier projection
already determined by the native first block, with unbounded bounds.
The remaining signed high-conductor estimate would prove an absolute
two-block core inequality. Relative continuation through later boundaries
remains a separate open step; neither that estimate nor D16 is proved.

[[research/moving_height_block_potential/local_phase_failures|Exact high-height cell and reflected-cell counterexamples]]
exclude local phase compensation. The
[[research/moving_height_block_potential/certificate_scope|invariant-certificate obstruction]]
requires validity under arbitrary rearrangements and does not cover
native source/carry-dependent identities. Its two-slack support premise
is false, while a three-slack repair follows from a complete finite tail
cover. The [[research/moving_height_block_potential/native_phase|signed interval construction]]
retains phases outside that obstruction's domain; its aggregate bound
and the whole Collatz conclusion remain open. These results are
author-recorded, without independent verification.

## Kills, linear floor, and cross-pillar synthesis (`L13575`–`L13771`)

The [[research/kills_and_linear_floor/_index|kills-and-linear-floor synthesis]]
organizes `L13575`–`L13771` across the three open kills (`L526`–`L528`), no
divergence (`L529`), and the linear floor `(LF)`, separating unconditional
results from conditional applications of provisional statements:

- **Unconditional structural advances and proved ceilings (`L13575`–`L13635`).**
  On `L526`,
  [[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index|L13578]]
  proves `(V2)` rational-cycle Simons–de Weger sharpness,
  [[theory/g0_cycles/L13627_two_profile_conservation_crossing_ceiling/_index|L13627]]
  lowers `L13550`'s circuit constant to `5.4032...`,
  [[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628]]
  establishes `K >= 12276` without `(H68)`, and
  [[theory/g0_cycles/L13577_signed_dual_lattice_l1_barrier/_index|L13577]]
  blocks homogeneous signed dual-lattice `l_1` detectors for `DEN(c, C)`.
  On `L527` and band residence,
  [[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632]]
  reaches dual-spectral occupation `beta = 9219/10000` (`eta = 781/10000`),
  [[theory/g2_divergence/L13633_spectral_h1_band_residence/_index|L13633]]
  achieves `5711/10000` unconditionally and `< 1/2` at `a_0 = 541/1250`,
  [[theory/g2_divergence/L13588_multiblock_l2_h1_start_count/_index|L13588]]
  breaks `1/2` via coupled multi-block `L^2` cancellation (`0.412036...`),
  [[theory/g1_tower/L13620_cubic_plateau_entry_and_doubling/_index|L13620]]–[[theory/g1_tower/L13621_log_depth_partial_tube_exclusion/_index|L13621]]
  lift `log_depth_case` entry to `Omega(d^3)` and prove partial-tube
  exclusions, and
  [[theory/g1_tower/L13622_lyapunov_clearance_density_and_drift/_index|L13622]]
  sharpens clearance-inequality density error to `9769/10000` (including the
  depth-weighted `pi_(d_r(x))(u)` bound). Separated moment, grid/Padé,
  Mahler, tame-depth, and occupation-only ceilings are recorded in
  `L13590`, `L13597`, `L13598`, `L13607`, `L13608`, `L13610`, `L13616`,
  `L13626`, and
  [[theory/spine_potential/L13634_base2_tilted_h1_floor/_index|L13634]]
  (uniform finite-`b` Base-2 tilted lower bound `0.556732...`,
  `a_tilt* = 0.432500...`).
- **Provisional Diophantine statements archive (`L13636`–`L13676`, proofs
  unreleased) and conditional sweep (`L13677`–`L13706`).**
  Strictly segregated from unconditional claims,
  [[theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions/_index|L13706]]
  catalogues all 41 provisional statements
  ([[../library/alpoge_2026_diophantine_statements/_index|L13636–L13676]])
  across 29 downstream conditional cards (`L13677`–`L13705`), sorting the 41
  into 12 Tier-1, 19 Tier-2, 8 Tier-3, and 2 Tier-4 unverified specializations
  (`L13640` via `L13700(d1)` and `L13647` via `L13680(c2)`). Conditionally on those
  unreleased premises, the sweep effectivizes occupation, `H1` residence,
  and `L13524(d)` (`L13678`–`L13680`, `L13696`, `L13702`) and proves
  sub-exponential `H1` growth (`L13690`) and adaptive gap floors (`L13701`).
  Together with `L13687`,
  [[theory/wall/L13689_erdos_szemeredi_orbit_sumset_and_barriers/_index|L13689]],
  `L13698`, and `L13702`, `L13706` shows that the displayed applications
  `L13677`–`L13705` leave `L526`–`L529`, `(LF_c)`, `L1152`, and `DEN(c, C)`
  unresolved.
- **Unconditional cross-pillar suite (`L13707`–`L13736`, zero provisional
  premises).**
  - *Density, occupation, and corner `(2, kappa)`:*
    [[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_index|L13707]]
    (Vandehey-free four-density equivalence with survivor-filtered tilted-head
    mass, relative to `s02`/`s04`/`s08`/`s14.1`–`14.3`, and through it
    `D(B) <<_d B^(-0.056032)` from an effective shell count),
    [[theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/_index|L13708]]
    (unconditional `L13632`-backed `E_d(X, B) <<_d X B^(-781/10000)`,
    freely-placed return-chord `< 0.908253`, and parametric multilevel-arch
    transfers), `L13709`–`L13710`, and
    [[theory/spine_potential/L13711_corner_two_kappa_resolution_and_first_interval_lf_wall/_index|L13711]]
    (zero power saving at corner `(2, kappa)` and `3x + 1` excess-pressure
    mirror-atom `(LF)` wall).
  - *Cycles (`L526`):*
    [[theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/_index|L13712]]–[[theory/g0_cycles/L13716_sixcopy_ab_cycles_superlog_route33_and_valley_sieves/_index|L13716]]
    (binary cycles `< H^(1.895248)`, all-alphabet spreads `S > 2.8464`,
    `S > 2.68179`, and full-window `S > 3.83525` / `3.836307` through
    `2^16777216`, binary eightfold on `<= 2^83` and sixfold on
    `[2^7873878, 2^16777216]`, pointwise multi-cut and moving-modulus
    denominator floors, and `{110, 10}` cycles `< H^(0.899166)`).
  - *Floors, covering, Shmerkin, `L9960`, and substitutions:*
    `L13717`–`L13724` (Minkowski-optimal rational prefix floors, zero-import
    `> 0.21921 N` and degree-16 `> 0.30005 N` slopes, covering record
    `c > 0.04824224714425` and exact `M_11` in
    [[theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/_index|L13719]],
    Shmerkin critical exponents and `4/3` transition, tapered `L9960`
    `0.277809`, fixed-macro/joint-limit morphic and linear-complexity
    exclusions, and two-state substitution slopes).
  - *Tower horn (`L527`), `log_depth_case`, KL, hubs, and `L13587`:*
    `L13725`–`L13736`, including wild-prime `W`-hop finiteness (`L13725`),
    hypertranscendence and explicit first-order ODE exclusion (`L13726`),
    two-sided `H1` occupation `O_orbit(X^(147/250))`, `< 186/125` critical
    `10/7` crossing, and unbounded `k`-regular exclusion (`L13727`),
    `42.03%` (`46.96%` stabilizing) prefix-truncated `log_depth_case`
    exclusions breaching the `50%` wall
    ([[theory/g1_tower/L13728_prefix_truncated_log_depth_exclusions_and_moving_slope_blaschke_rigidity/_index|L13728]]),
    full-entropy de Bruijn and depth-15 certificates (`L13729`–`L13730`),
    sublinear-`K(B)` sawtooth start counts removing `L13613`'s
    fixed-`K` height obstruction
    ([[theory/g2_divergence/L13731_sublinear_sawtooth_fejer_band_residence_and_fixed_pattern_floor/_index|L13731]]),
    superpolynomial KL deficit and level-22 ladder (`L13732`), complete
    climber equivalence `L5975 => L529 <=> [exists dyadic R_j -> infinity : A(R_j) = o(R_j^(7/4))]`
    ([[theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization/_index|L13733]]),
    Vandehey-free `pair_kernel` TV cancellation and sharp postcritical
    high-component survival on `c = +-1` (`L13734`), nonmaximal fiber
    renewal and `M(17/16)` cutoffs (`L13735`), and realizable `L13587`
    threshold pinned to width `7.06187 * 10^(-10)` (`L13736`).
- **Obstruction controls and cross-pillar expansion suite (`L13737`–`L13759`,
  zero provisional premises).**
  - *Obstructions (`L13737`–`L13741`):* headroom-only `L13622` rational cycle
    and `P1-B` ceiling (`L13737`), quadratic refutation of binary-contact `(HS)`
    (`L13738`), unbounded-period support-`<= 6` dual-vector obstruction and
    convergent split impossibility
    ([[theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/_index|L13739 (tier 1)]]),
    inhomogeneous Kummer ideal collapse and primitive Parseval floor (`L13740`),
    and uncut `20`-window physical-moment and late-label singleton walls
    (`L13741`).
  - *Cycles (`L526`):*
    [[theory/g0_cycles/L13745_nonlocal_phase_cycle_floor_14271_and_den_upgrade/_index|L13745 (tier 0)]]
    (non-local circle-phase coupling with `[1, 23 * 2^20]` descent giving
    `x > 24,117,248`, `k >= 14,271`, `p >= 22,619`, linear `DEN` `109.00` /
    `535.20`),
    [[theory/g0_cycles/L13749_effective_circuit_floor_21_10_den_850_and_nonbase_stratum/_index|L13749 (tier 0)]]
    (effective `m > (21/10) ln K` for `m >= 92` / all cycles under Hercher
    Thm 23, `< 26.4%` bounded-descent, `F_1 > (2n)^802`, nonbase stratum maxima
    through `(260, 164)`, `g < 1250` at `(22619, 14271)`, unconditional linear
    `DEN > 850` via `L13745`, `L13628(1a)` and `L328`, cost-optimal hole `H_*`),
    [[theory/g0_cycles/L13750_two_circuit_crossing_threshold_23_and_valley_rigidity/_index|L13750 (tier 0)]]
    (LTE single-profile collapse, `F_(12/5)(2) <= 1.96 * 10^13`, cycle
    dominance threshold `ln m >= 23` / `m >= 9,547,073,247`, sharp double-spike
    valley rigidity `alpha + beta > 1`), and
    [[theory/g0_cycles/L13751_l8138_noncircular_excess_clearance_and_twototal_violations/_index|L13751 (tier 0)]]
    (non-circular `L8138` `J_y(D)` and `O_D(y^1.9273)`, density-1 `c < 1.0784`,
    bounded-head `O(M^0.081704...)` for `y <= M^(5/3)`, all-cycle
    `O(M^(25 nu / 6))`, two-total `y >= 2^319` equivalence, first ordinary
    floor violation `(61, 34, 63)`, and deep witness `(5, 582, 3743559068799)`).
  - *Tower horn (`L527`):*
    [[theory/g1_tower/L13743_effective_linear_headroom_and_sharp_return_finiteness/_index|L13743 (tier 0)]]
    (effective weighted Matveev linear headroom `> 2^(-48) Z`, Bugeaud–Laurent
    Theorem 3 source-only `ln max(2, m) > 2^(-48) d` on ordinary hops with
    `d' >= d/2`, sharp `c < log_2 3` fixed-`W` returns, `W1`–`W4`),
    [[theory/g1_tower/L13747_uniform_complementary_pair_height_floor_satz/_index|L13747 (tier 0)]]
    (uniform complementary-pair height floor for every binary orientation via
    Väänänen–Wallisser Satz),
    [[theory/g1_tower/L13748_symbolic_drift_cone_certificates_slow_escape_and_irregular_h1/_index|L13748 (tier 0)]]
    (dim-`0.576850...` symbolic drift exclusion, `1,880`/`5,522`-bit expanding
    positive-cone certificates, adversarial slow-escape rank plateaus, and
    irregular geometric `H1`),
    [[theory/g1_tower/L13754_period_8_bank_irrationality_5k_flips_and_period_17_perturbed_ramp/_index|L13754 (tier 0)]]
    (zero-import pair periods `1..8`, `5^k`-flips, affine-block iff balance,
    and period-`<= 17` perturbed expanding ramp), and
    [[theory/g1_tower/L13755_full_dim_three_fifths_exponential_h1_and_pade_v3_exclusions/_index|L13755 (tier 0)]]
    (full Hausdorff dimension `3/5` exponential-growth irregular `H1`
    exclusion, raw-row core, adapted Padé `v_3(X/G) = J` / diagonal-dominance /
    multi-row obstructions, Gauss 2-cut witnesses, and slow-growth long-gap
    `H1`).
  - *Bounded-depth horn (`L528` / `PF-H2-minus`):*
    [[theory/g2_divergence/L13742_twosided_2adic_3adic_determinant_exclusions/_index|L13742 (tier 0)]]
    (two-sided `2`-adic/`3`-adic `T_*` gain `3.809018...`, periods `2, 3, 4`,
    `2^j`/`2^(2^j)`, a.e./computable golden Sturmian, closed-cone optimum),
    [[theory/g2_divergence/L13746_finite_signed_recurrence_dubickas_and_two_word_exclusion/_index|L13746 (tier 0)]]
    (Finite Signed Recurrence, effective Dubickas `[N, O(N(log N)^0.223)]`,
    maximal-complexity `2^ell` two-word tiling exclusion evading `L9971`,
    centered `3/2` radius `1/5`),
    [[theory/g2_divergence/L13752_period_5_determinant_arbitrary_jitter_and_positive_cone/_index|L13752 (tier 0)]]
    (zero-import period `5` `kappa_5 > 1/5` via `C_(n, r)`, period-`6` /
    half-rung / 6-col Padé barriers, arbitrary-jitter `c_B d^(3/2)`, global
    aperiodic pd family, periodic affine theorem, HNF positive-cone threshold),
    and
    [[theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/_index|L13753 (tier 0)]]
    (near-linear `[N, N exp(O(log* log N))]` Dubickas window, `89.27%...`
    free-digit fixed-suffix Hankel exclusion, depth-2 `10.72%...`
    periodic-stretch ceiling, `70.95%...` macro floor, `H^(-2)` Subspace wall,
    and finite-prime CRT counterexamples).
  - *No-divergence (`L529`), full Collatz (`L315`, tier 2), and Syracuse
    phases:*
    [[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744 (tier 0)]]
    (one-edge `s_2 = o(2^k)` full-Collatz reduction, simultaneous pair fusion
    `O(sqrt((1 + ln(1 + h))/k))`, full-family gate equivalence, `s14`
    omitted-branch-`13`),
    [[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (tier 0)]]
    (zero-import Uniform Absolute Continuity of untimed physical first-entrance
    laws on `3x + 1, 3x - 1, 3x + 5`, pointwise ceilings, ternary `O_A(k^(-A))`
    / quinary `e^(-c_0 k)`, 96-row census, cofinal band equivalence),
    [[theory/models_computation/tao_power_rate/L13757_universal_odd_class_collatz_reduction_and_exact_ternary_lp/_index|L13757 (tier 0)]]
    (corpus-only universal odd-residue-class full-Collatz reduction, exact
    rational LP `X^0.863` at `3^13` and 2-step `X^0.845` at `3^11`, quinary
    Haar ceiling `beta = 0.650918...`, retarded `< 3/4, < 1/2`),
    [[theory/models_computation/tao_power_rate/L13758_sink_pair_exponent_168_small_boundary_and_cheeger_wall/_index|L13758 (tier 0)]]
    (`P_sink = o(X^1.68)` / `max W = o(X^0.84)` implies `L529` without Lau,
    fixed-anchor equivalence `(5)`, zero-import small-boundary localization &
    shallow loads `< 5.897423... k`, internal Cheeger `Theta(1/X)` via
    `13 -> 5`, relative to `L13709(c1)`'s `entropy_route` sections), and
    [[theory/models_computation/tao_power_rate/L13759_quadratic_multiplicative_syracuse_decay_and_dirichlet_balance/_index|L13759 (tier 0)]]
    (zero-import exponential decay `(2/3)^(r/2)` / `(8/9)^(r/2)` of quadratic
    and multiplicative Syracuse phases closing `L1166`, Gauss counterexample,
    positive-kernel ceilings `kappa_2..4`, `p = 139` full-group 17-cycle,
    exact Dirichlet transfer / full-rank barrier, and unconditional Component
    Balance `(9)`–`(11)`).
- **Elementary transport, universal cycle dominance, hypergeometric Padé,
  all-moduli `L529` lifting, and bounded-depth plateau suite
  (`L13760`–`L13771`, zero provisional premises).**
  - *Cycles (`L526`):*
    [[theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/_index|L13760 (tier 0)]]
    (zero-import elementary four-trough `a_1`-canceling transport at rate
    `57/40 = 1.425`, exact 8-state spectral rate `1.424623323407...` on
    `1 -> 5 -> 6 -> 7 -> 1`, restart `< 20018.78`, holding on every arbitrary
    or hypothetical divergent positive integer orbit down to `x_0 = 1`, plus
    scoped `62 -> 138 -> 62` alternating cut `H_2/H_0 < (1.39958)^2`),
    [[theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/_index|L13761 (tier 0)]]
    (unconditional on `L3`, `L328`, and `L13760` alone, zero `F_71`/Hercher/Subspace:
    mod-`2^15` descent `x > 1,450,000,000`, reduced cell `k >= 79,335` and
    `p >= 125,743`, linear `DEN > 3,611` with tail `> 9,408`, conductor
    `2^p - 3^k > (2N)^3610`, bounded-even-gap `< 0.261395`, 40 rise rows,
    `m >= 60`, universal global dominance `m > 2.77 ln K` giving
    `ln K < m ln(log_2 3)` for every nontrivial cycle, and asymptotic
    `m > 2.82 ln K - O(1)`),
    [[theory/g0_cycles/L13762_certified_cycle_circuit_floor_138_under_barina_f71/_index|L13762 (tier 0)]]
    (certified `m >= 138` under Barina `F_71`, `L3`, and Rhin `L328` alone via
    `L13760` and `L13761`'s 40 rise rows, excluding all 45 dyadic cell/pair
    combinations for `1 <= m <= 137` and pinning the exact `m = 138` open
    relaxation at `(73, 74]` / `p41`),
    [[theory/g0_cycles/L13763_arbitrary_cofactor_competition_density_one_and_e2_lossless/_index|L13763 (tier 0)]]
    (arbitrary-cofactor two-run competition: lossless `e = 2` reduction
    `M_2(N) <= M_1(N)`, primitive coprime `e >= 3` obstructions up to gap `12`
    at `N = 5055, 7567`, natural density-1 excess `M_1(N) >= N + d`, fixed
    `t = 5` logarithmic i.o. bound, and `t = 1, e >= 3` Hensel family with
    `e = 1` endpoint exclusion strip),
    [[theory/g0_cycles/L13764_upper_relaxation_barrier_and_c8_frozen_height_optimality/_index|L13764 (tier 0)]]
    (upper-relaxation cycle barrier and 278-phase unrestricted frozen-height
    optimality kill-gate: fixed-length tolerance impossibility, cyclic
    difference-inequality projection and sharp ramp lengths `m = 125, 138` and
    `m = 188, 196`, flat height-`143/2` family separating from `L13578`'s lower
    product cut, and determinant-1 optimality of the 278-phase countermodel
    `Lambda < 2^(-100)` over the entire unrestricted frozen height sum), and
    [[theory/g0_cycles/L13765_cycle_frontier_upgrades_l8138_2pow53_dual_vector_and_unit_den/_index|L13765 (tier 0)]]
    (sharp `y >= 2^53` two-total equivalence threshold and elementary ballot
    clearance `E_y(D) <<_y 2^(h D)/sqrt(1 + D)` upgrading `L13751`, growing
    signed support `floor(sqrt(n / (256 ell)))` (`3,426` at `n = 114208327604`)
    and zero-import `log_2 q = n - (7/6 + o(1)) n^(2/3)` obeying `1.46`/`L13760`
    upgrading `L13739`, and `L13505`-free unit-valuation `DEN > 756.1656` at
    `(20511, 12941)` plus `(27, 17)` Padé controls upgrading `L13740`).
  - *Tower horn (`L527`):*
    [[theory/g1_tower/L13766_zero_import_small_cofactor_divergence_kill_and_h1_bank_floors/_index|L13766 (tier 0)]]
    (zero-import, prime-free, Padé-free two-hop determinant suite: `1.46`
    ordinary-clock transport, small-cofactor ceilings `1.18386` (`A = 1/4`),
    `1.05247` (`A = 1/10`), and `1` (`A <= 1/50`) ruling out positive integer
    divergence outright under eventual `alpha <= 1/50` or `alpha <= 1/4` with
    nondecreasing depths, mixed `H1` clock-variation bands, `> 23%` cofactor
    floor on `L13755(a3)` followers, local ramp floors on `W1`–`W4`/paired/jitter
    tapes, and Evertse-free `L13748(a)` exclusion for `B < 1.6622868846...`),
    [[theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom/_index|L13767 (tier 0)]]
    (effective hypergeometric Padé approximants at `z = -8, 9` with defect-2
    Kummer divisor `D_N` at both `p` and `p + 1`: zero-import prime-free
    `mu = 1.55478` growth, `0.23304 / 0.003136` single-hop floor, and
    zero-height counterfamilies; Chebyshev Triple B 77-cell `sigma > 0.32866`,
    one-sided headroom `0.019208 L` / `0.22589 L` / `0.03406 theta M`
    (`> 10^12`–`10^13x` over `L13743`), and `0.891 < 1` vanishing-cofactor
    limit at `v_i = 1` (divergence there already excluded zero-import by
    `L13766(b1)`); Chebyshev Triple A `mu = 1.4409` arbitrary-orbit growth,
    restricted `1.372 / 1.385 / 1.43`, and simultaneous `W1`–`W4` source/target
    headroom `0.065 d`–`0.668 d` at `d >= 2 * 10^9`), and
    [[theory/g1_tower/L13768_two_hop_differencing_wall_bridge_through_three_fifths/_index|L13768 (tier 0)]]
    (two-hop exponent differencing crossing the single-hop `[0.46, 0.60]` Padé
    wall through `L13743(a1)`'s `2 g_i = 3 d_(i+1)` boundary across all four
    normalizations up to `0.56` by divisibility alone, `0.58` by prime-free
    Padé, and `0.60` via BKLNW Corollary 2.1 + Schoenfeld 1976 Theorem 6* alone).
  - *Bounded-depth horn (`L528` / `PF-H2-minus`):*
    [[theory/g2_divergence/L13771_bounded_depth_plateau_period_6_7_8_cone_and_farkas_obstructions/_index|L13771 (tier 0)]]
    (zero-import width-dependent plateau theorem `log_2 H >> d^2/(w + 1)`
    beating `L13752(b1)`'s `d^(3/2)` whenever `w = o(sqrt(d))`, exhaustive
    `1,344` period-6/7/8 positive-cone certificates forcing `max(u, q) >= 2^777`,
    lifted degree-1 Farkas negative certificate `K_v <= -0.5559496957... < 0`
    plus stage-intercept Padé and scalar growth-envelope obstructions, sharp
    `[1/4, 1)` true-trough correction, global depth-7 separation floor
    `(3/2)^6 < 16`, and three-carry zero-determinant controls).
  - *No-divergence (`L529`), full Collatz (`L315`), and all-moduli transfer:*
    [[theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport/_index|L13769 (tier 0)]]
    (zero-import elementary full-horizon ballot counting
    `W_m asymp 2^(alpha m) m^(-3/2)` with explicit constants `0.37895`,
    `5448.31`, `18627.87`, non-existence of a single limiting constant, and
    exact AP dichotomy; plus quantitative all-moduli physical transport
    `T_*, log_2 D = O_(a,b)(ord_m(2) log(2 m))`, proportional-band padding,
    `3x - 1`/`3x + 5` mirrors, and independent all-moduli `5x + 1` transport)
    and
    [[theory/models_computation/tao_power_rate/L13770_all_moduli_l529_synthesis_uac_sinks_and_dirichlet_transfer/_index|L13770 (tier 0)]]
    (universal all-moduli `L13707`/`L13757` density and `O(V^(-0.056032))`
    transfer without Mazur, ballot-saved bidirectional single-AP `L13756`
    entrance UAC at identical `(R, M, H, S)`, all-moduli `L13758` AP sink gates
    `P_A >> X^1.726` and `c < 3.0315417658...`, same-box `P_A = o(X^2) <=> P_sink = o(X^2)`
    and clocked `(log X)^(-3/2)` endpoint closure, odd-moduli `L13759`
    Dirichlet transfer/rank/balance and uniform mixed `3^n` phase decay, and
    `L13741` AP tilted moments plus unconditional CRT own-length escapes).

These claims are author-recorded at tier 0 (with
[[theory/g2_divergence/L13586_arbitrary_width_band_residence/_index|L13586 (tier 1)]]
and
[[theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/_index|L13739 (tier 1)]]
independently verified); `L526`–`L529` and `(LF)` remain open. See
[[research/kills_and_linear_floor/barriers|barriers]] (including the twelve
dead-end kill-gates),
[[research/kills_and_linear_floor/routes_tried|routes tried]],
[[research/kills_and_linear_floor/open_statements|open statements]], and
[[research/kills_and_linear_floor/next_steps|highest-leverage open doors and ranked post-barrier routes]]
for details and verification priorities.
