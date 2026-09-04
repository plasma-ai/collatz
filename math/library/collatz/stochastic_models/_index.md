---
name: library/collatz/stochastic_models
desc: |
  Averaging and density structure of 3x+1 orbits: Terras's stopping
  time distribution (the founding density theorem), Korec's n^theta
  density estimate, Chamberland's averaging-structure paper on
  weighted orbit averages and the functional equations they satisfy,
  and the Kontorovich-Lagarias stochastic models paper (3x+1 versus
  5x+1 as the canonical negative control).
tags: []
sources: []
created: 2026-07-23T19:53:05Z
updated: 2026-09-04T06:53:36Z
---

# library/collatz/stochastic_models

[[library/collatz/_index|..]]

[[library/collatz/stochastic_models/chamberland_2015_averaging_structure.pdf|chamberland_2015_averaging_structure.pdf]]:
Chamberland (2015): weighted averages over 3x+1 orbits and the
functional-equation structure behind the contracts-on-average heuristic.

[[library/collatz/stochastic_models/kontorovich_lagarias_2009_stochastic_models.pdf|kontorovich_lagarias_2009_stochastic_models.pdf]]:
Kontorovich-Lagarias (2009): stochastic models for the 3x+1 and 5x+1 problems
-- the canonical negative control separating what heuristics predict from what
they prove.

[[library/collatz/stochastic_models/korec_1994_density_estimate.pdf|korec_1994_density_estimate.pdf]]:
Korec (1994): the set of n whose trajectory dips below n^theta has density 1,
for every theta > log 3 / log 4.

[[library/collatz/stochastic_models/terras_1976_stopping_time_problem.pdf|terras_1976_stopping_time_problem.pdf]]:
Terras (1976): the stopping time has a limiting distribution F with F(k) -> 0
-- almost every n stops; the parity-vector engine's founding paper.

***

## Card catalog

### chamberland_2015_averaging_structure.pdf

Marc Chamberland, *Averaging Structure in the 3x+1 Problem*, J. Number
Theory 148 (2015) 384-397 (author's version; 14 pp.). Studies averages
over 3x+1 orbits and the functional-equation and density structure
behind the heuristic "orbits contract on average" argument. Hook
prospective -- consumed nowhere: no corpus page runs machinery for
weighted orbit averages, and the corpus's stochastic heuristics enter
through the falsifier discipline grounded on the
kontorovich_lagarias_2009 card instead. Vocabulary caution:
"Chamberland" in corpus prose means the entire extension f_C of the
shortcut map (wall/smooth_flow L171/L177/L178, sourced on
library/collatz/real_dynamics), a different paper.

Read status: unread — no consumer: nothing in math/ cites this paper (every corpus "Chamberland" is the 1996 extension f_C sourced on library/collatz/real_dynamics), so no statement is consumed and none has been read against the text; the card is a bibliographic summary, and the debt opens only when a page runs weighted orbit averages.

### kontorovich_lagarias_2009_stochastic_models.pdf

Alex V. Kontorovich and Jeffrey C. Lagarias, *Stochastic models for the 3x+1 and
5x+1 problems*, arXiv:0910.1944v1 (2009; published in "The Ultimate Challenge:
The 3x+1 Problem", AMS, 2010; 66 pp.). Builds the repeated-random-walk and
branching-process models for 3x+1 orbits side by side with their 5x+1 twins,
where the same heuristics predict divergence — the canonical negative control
against arguments that "prove too much". Consumed at lead grade only — tier-0
context that moves no standing:
[[wall/wallb/d1/L225_bs4_corridor_bar/leads/rrw_band_pricing/_index|L225's
rrw_band_pricing lead reads eqs. 4.3-4.4's RRW rate function and Theorem 4.2
against the corridor band]],
[[g2_divergence/b1/L192_bs4_excursion_profile/leads/rrw_extremal_shapes/_index|L192's
rrw_extremal_shapes lead runs Theorems 4.1-4.4's excursion laws and the
two-segment extremal shape at the p^{5/6} bar]], and
[[g0_cycles/L135_difference_lattice_autocorrelation/leads/sinai_structure_source/_index|L135's
sinai_structure_source lead reads sec. 5.1's Structure Theorem restatement
(Theorems 5.1-5.2) at the run-start rider]]. Beyond those it is held as the
literature home of the believed-divergence of 5x+1 that the corpus wields
pervasively as falsifier discipline: [[g1_tower/_index|the g1 area chapter's
graded scope bound rejects on sight any tower proof whose premises hold at the
5x+1 cousin]],
[[g2_divergence/gf/L180_pinning_package/doors/mt1_below_radius_one_criterion/_index|L180's
mt1 door attaches the 5x+1 kill test to its residual route (d)]],
[[g2_divergence/_index|the g2 chapter's Z_5 transport test declares any
mechanism working verbatim over Z_5 dead on arrival]],
[[wall/foundations/L65_shadow_episode_structure/_index|L65(iii)'s binding
falsifier constraint]] with
[[wall/foundations/L94_entry_chaining_rigidity/_index|L94's map-genericity
control]] on the wall, and
[[spine_potential/L142_syracuse_wedge_price/_index|L142's lemma-grade 5x+1
reversal on the spine]] (the 3n-1 leg is priced separately by L143 and is not
this paper's subject). Prospective:
[[g0_cycles/L374_m92_free_kills/doors/m94_wide_cells/_index|L374's
m94_wide_cells door asks for return-time mathematics on the residual's orbit
statistics]] -- exactly this paper's toolbox, not yet consumed. Map-convention
caution (T vs C vs Syr) applies to every quoted constant.

Read status: claims checked, at lead grade only — eqs. 4.3-4.7 and Theorem 4.2 (RRW rate function and scaled stopping-time distribution, alpha range included) read from the held copy at L225's rrw_band_pricing lead; Theorems 5.1(iii) and 5.2 (the Structure Theorem restatement, sec. 5.1, pp. 28-29) read at L135's sinai_structure_source lead; Theorems 4.1-4.4 and the two-segment extremal shape quoted with the printed constants at L192's rrw_extremal_shapes lead, without page pins. All three are open leads whose upgrade computations have not run; proofs not verified (the paper attributes them to Lagarias-Weiss and Kontorovich-Sinai, neither held); the pervasive 5x+1 falsifier discipline consumes the paper's heuristic divergence prediction as attribution only, no theorem; nothing is consumed at warranted grade.

### terras_1976_stopping_time_problem.pdf

Riho Terras, *A stopping time problem on the positive integers*, Acta Arith. 30
(1976) 241-252 (ICM/matwbn digitized scan via EuDML doc 205476; two journal
pages per sheet, no text layer). Works with the shortcut map T = (3^X(n)
n + X(n))/2, introduced here -- the map convention is pinned from this primary
text. Proves the stopping time chi(n) possesses a well-defined limiting
distribution F(k) = lim (1/m) mu{n <= m : chi(n) >= k} with F(k) -> 0: almost
all n in natural density have finite stopping time, via the coefficient stopping
time and the uniform distribution of parity vectors over residue classes mod
2^k. The founding text of the density family. Consumed where
[[wall/wallb/d4_d5/L205_terras_instrument/_index|L205 rebuilds exactly this
certificate family as the wallb door program's measure instrument, re-deriving
the density-1 finite-stopping-time statement constructively]] -- the q in {5, 9}
infinite-time refinement it deliberately does not assert is
[[wall/wallb/d4_d5/L205_terras_instrument/doors/infinite_never_descend/_index|L205's
own open infinite_never_descend door]]. The b2 class-A layer formalizes the
counting-statistics face axiomatically:
[[g2_divergence/b2/L32_class_a_statistics/_index|L32 derives Terras-type and
Korec-type statistics from its axioms Ax1-Ax3 alone]], citing the classical
theorems as comparison only -- deliberately weaker constants, nothing consumed
from this text -- and [[g2_divergence/bx/L71_counting_grade_nogo/_index|L71
proves the Terras/Everett/Korec-grade counting inputs, as axiomatized, cannot
make the bad set null in any density notion]]. Frame-grade and unattributed on
the spine: [[spine_potential/L93_entry_sequence_realizer/_index|L93's stage-1
correspondence -- every valuation word is exactly one odd residue class]] and
[[spine_potential/L37_vt_transition_structure/_index|L37's transition-class
densities tiling the odds]] restate this paper's word/residue machinery in
valuation-word vocabulary, never naming Terras. The coefficient stopping time is
housed at [[models_computation/L22_sigma_chi_agreement/_index|L22's sigma-chi
agreement claim]]. Prospective:
[[g0_cycles/L135_difference_lattice_autocorrelation/leads/terras_run_start_source/_index|the
terras_run_start_source lead names this primary text the decisive read for
L135's Part B run-start rider -- the coding theorem at the all-ones word]] and
[[g2_divergence/b1/L83_asymptotic_size_floor/leads/ccchallenge_pipeline/_index|L83's
ccchallenge_pipeline lead cites the held scan in its source row]] -- open
leads, nothing yet consumed at warranted grade.

Read status: unread — no statement consumed at warranted grade: L205 and L64 cite the scan for attribution only (L205 re-derives the density-1 finite-stopping-time statement itself; L64 takes only the T-convention namesake), L32 cites the theorem as comparison only, and the limiting-distribution theorem, the coefficient stopping time and the parity-vector coding theorem have not been read against the scan (no text layer); L135's terras_run_start_source lead names that read — the coding-theorem clause pinned by page and display — as its upgrade condition still to be run.

### korec_1994_density_estimate.pdf

Ivan Korec, *A density estimate for the 3x+1 problem*, Math. Slovaca
44 (1994) 85-89 (DML-CZ digitized copy, dml.cz/dmlcz/133225; 5 pp.
plus repository cover). Works with the shortcut map T. For every
theta > log 3 / log 4 ~ 0.7925, the set of initial values y whose
trajectory eventually drops below y^theta has asymptotic density 1 --
the strongest almost-everywhere descent estimate of the pre-Tao era,
by a self-similarity refinement of Terras's density machinery. Cited
as comparison, never consumed:
[[g2_divergence/b2/L32_class_a_statistics/_index|L32's Korec-type
dip statement is derived from its own axioms at the deliberately
weaker exponent theta = 0.97]], and
[[g2_divergence/b2/L32_class_a_statistics/doors/sharper_constants/_index|its
dormant sharper_constants door names driving theta toward the Korec
exponent log 3 / log 4 as the target]];
[[g2_divergence/bx/L71_counting_grade_nogo/_index|L71's no-go]]
bounds what that whole input grade can prove. The library/collatz
interface caveat records that Korec's a.e. n^theta dip carries the
same exceptional-null-set gap as Tao's ensemble method, at lower
grade. Map-convention caution applies to the quoted exponent.

Read status: unread — no consumer: L32 cites the n^theta density theorem as comparison only (its Korec-type dip is derived from Ax1-Ax3 at theta = 0.97) and L71 bounds the whole input grade; the theorem's statement has not been read against the held copy, so the exponent theta > log 3 / log 4 quoted above is bibliographic until the sharper_constants door consumes it.
