---
name: research/frontiers
desc: |
  A mathematical map of the three open Collatz kills, their held
  reductions, approaches, obstructions, and kernel interfaces.
tags: []
sources: []
created: 2026-09-05T00:40:29Z
updated: 2026-10-07T21:18:24Z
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

## G0: no nontrivial cycles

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
named successor is the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/_index|two-defect
circuit words route]] (open, tier 0): the words `C' C^s C'' C^t` with two
circuits distinct from the repeated one, where the composite-block Wronskian
transfer is the foothold and a separation-uniform statement about
`W(C, C' C^s C'')` is the missing input.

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

## G1: no tower-horn divergence

L527 uses the *tending* H1 horn, not mere unboundedness. L577, the
anchor-clearance equivalence, is tier 1; of L578–L580 (its financing cap,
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

[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]] rephrases this horn as
tape infinitude: divergence and H1 are word conditions, leaving integrality of
the actual 2-adic seed as the obstruction. It is an equivalence, not a proof
of the horn. Its repaired mathematical statement, disclosure surfaces, and
vacuity-family witnesses are present, including both parallel witness modules.
The row is `proved`, tier 0, with a Lean rendering; its repaired whole-statement
and fidelity obligations are still open.

[[theory/g1_tower/L604_toll_transfer_seed_lift/_index|L604]] gives the exact
toll-transfer seed-lift law, and
[[theory/g1_tower/L605_toll_selected_subcritical_family/_index|L605]] gives two
toll-selected subcritical families with `beta(N) -> infinity`. Both are tier 0.
They exclude those explicit families, not the concentrated word `w*` and not
L527. The
[[research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/_index|digit-forcing]]
Mahler package L696–L699, with its `periodic_gap_family_reach` companion, is
also tier 0. Its scope is the stated schedule grammar. The owning approach
records a tier-0 obstruction to raw scalar fixed-base and normalized termwise
finite-residue grammars for `w*`; the surviving possibility requires exact
non-termwise repackaging with the sign-site preserved. Bounded-gap family
reach is exactly eventual periodicity at the recorded candidate standing.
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
family kill outside the parametric wedge; it reaches neither `w_R` nor `w*`.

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

The
[[research/spine_potential/g1_tower_kill_l527/doors/kesten_timetable_discrepancy/_index|Kesten timetable discrepancy]]
approach reopens only if a verified statement forces unboundedly many
fixed-band revisits or a forbidden rotation interval, so the forced count
exceeds `O(1)` per band. On `w*`, the exact digit-forcing target remains
`beta(N) -> infinity`. Its obstruction is nested-cylinder amortization:
packet nonvanishing does not follow from the alignment recurrence alone.
The missing theorem must control the cofinal family, not isolated packets.

## G2 prime: no bounded-depth horn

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

On the canonical depth-{2,3} unit-gap cell, the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/steady_drift_return_residual/_index|steady-drift return residual lead]]
records, at tier 0, the PB4 realizability verdict: the countable class of
pair-balanced germs whose source zero/one set is eventually a quadratic
progression, including PB4's germ `d*`, has no positive integer realizer, from
the consumed author-recorded seed identity (THEOREM U, at tier-0 candidate
standing) and the 2-adic irrationality of Tschakaloff values; an effective
prescribed-prefix bound and an uncountable window-exclusion class follow. P5 and
rung (ii) stay open. For general aperiodic pair-balanced source words,
evaluating a short-form remainder nontrivially at `128/243` for unbounded order,
or an infinite selection satisfying the real lower bound SR2, remains open; this
is not yet a construction for all P5 germs.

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

## Scope barriers and kernel work

**The sign test.** The `3n - 1` twin's cycles refute sign-blind conclusions
that forbid such cycles, force every orbit to dip, or force reaching one.
Those cycles alone say nothing about divergence. Divergence arguments face
their own constant-stride ghost and almost-all/all barriers in
[[theory/wall/_index|the wall chapter]]. A successful comparison must explain which
actual sign, phase, seed, or integer-realizability condition defeats the
relevant counterexample.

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
with no theorem imported by genre alone.

**Formalization shapes.** L325 is tier 1 despite its Lean claim declaration;
whole-statement fidelity remains unverified. L581-PI has no separate claim row;
its enclosing L581 remains tier 0. L326's global-cap premise is discharged in
the kernel package, making the L581-PI fragment unconditional at its stated
scope. L577 has a resident L527 statement interface, two explicit fences, and
the seed-27 negative control available for a conditional lift. Consuming an
L527 or L529 statement shell consumes a hypothesis, not a theorem.

L328's uniform-tail route uses Rhin 1987 and supports the L371/L372 uniform
tails. Whether that exact input exists in pinned mathlib must be checked when
formalizing it; the record does not establish absence. The honest conditional
shape is `RhinProposition -> L328statement`, with the elementary
certified-window half available as a genuine partial result. L369's `1.04e9`
census exceeds the recorded practical kernel scale; a `native_decide` proof of
it in `lean/Collatz/` is a compiler-assumed accepted proof with
`assumes: compiler` on its card under `docs/compiler_trust.md`, and the
kernel-only pass is owed only when a full problem is closed on it. A named
census predicate plus a proved reduction, or explicitly small-scale clauses,
preserves the distinction between finite computation and kernel certification.

Claim-local unfolded fingerprints do not cover shared bare-namespace
dependencies. The proposed per-claim `sharedDeps` digest is a tooling gap
described in `docs/lean_authoring.md`; no completeness guarantee follows from
the current fingerprint alone.
