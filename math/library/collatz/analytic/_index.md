---
name: library/collatz/analytic
desc: |
  Analytic reformulations of the
  3x+1 problem: inverse-orbit generating functions and their natural
  boundaries (Bell-Lagarias, with the Bell-Miles-Ward Polya-Carlson
  dichotomy shelved beside it), the transfer-operator/functional-analysis
  reading of cycles and divergence (Neklyudov), the density-bounds line
  (Applegate-Lagarias I/II to the Krasikov-Lagarias x^0.84), Tao's
  almost-all-orbits log-density theorem, and the Bernstein/Bernstein-Lagarias
  2-adic conjugacy pair.
tags: []
sources: []
created: 2026-07-23T19:53:05Z
updated: 2026-09-04T06:53:36Z
---

# library/collatz/analytic

[[library/collatz/_index|..]]

[[library/collatz/analytic/applegate_lagarias_1995_density_bounds_1.pdf|applegate_lagarias_1995_density_bounds_1.pdf]]:
Applegate-Lagarias (1995), part I: tree-search density bounds -- pruned
backward trees to depth 30 certify pi_a(x) >= x^0.65.

[[library/collatz/analytic/applegate_lagarias_1995_density_bounds_2.pdf|applegate_lagarias_1995_density_bounds_2.pdf]]:
Applegate-Lagarias (1995), part II: Krasikov's difference inequalities as a
nonlinear program mod 3^9, certifying pi_a(x) >= x^0.81.

[[library/collatz/analytic/bell_lagarias_2014_genfun_natural_boundaries.pdf|bell_lagarias_2014_genfun_natural_boundaries.pdf]]:
Bell-Lagarias (2014): 3x+k inverse-orbit generating functions have the unit
circle as natural boundary for almost all starting points -- the
analytic-continuation no-go.

[[library/collatz/analytic/bell_miles_ward_2013_polya_carlson_dichotomy.pdf|bell_miles_ward_2013_polya_carlson_dichotomy.pdf]]:
Bell-Miles-Ward (2013): towards a Polya-Carlson dichotomy (rational or natural
boundary at the unit circle) for dynamical zeta functions of compact group
automorphisms.

[[library/collatz/analytic/bernstein_1994_noniterative_2adic.pdf|bernstein_1994_noniterative_2adic.pdf]]:
Bernstein (1994): the 3N+1 conjecture restated non-iteratively as Z^+ contained
in Phi((1/3)Z), via the 2-adic permutation Phi.

[[library/collatz/analytic/bernstein_lagarias_1996_conjugacy_map.pdf|bernstein_lagarias_1996_conjugacy_map.pdf]]:
Bernstein-Lagarias (1996): the 3x+1 conjugacy map Phi with Phi o S o Phi^{-1} =
T, studied through its induced permutations mod 2^n.

[[library/collatz/analytic/krasikov_lagarias_2003_bounds_difference_inequalities.pdf|krasikov_lagarias_2003_bounds_difference_inequalities.pdf]]:
Krasikov-Lagarias (2003): the x^0.84 density lower bound from systems of
difference inequalities -- the strongest unconditional bound of its kind.

[[library/collatz/analytic/neklyudov_2021_functional_analysis_collatz.pdf|neklyudov_2021_functional_analysis_collatz.pdf]]:
Neklyudov (2021): a composition/transfer-operator dictionary for Collatz --
cycles and divergent trajectories as fixed-point classes, with an index bound
on the number of cycles.

[[library/collatz/analytic/tao_2019_almost_all_orbits.pdf|tao_2019_almost_all_orbits.pdf]]:
Tao (2019): almost all Collatz orbits attain almost bounded values in
logarithmic density, via fine-scale equidistribution of the Syracuse random
variables mod 3^n.

***

## Card catalog

### bell_lagarias_2014_genfun_natural_boundaries.pdf

Jason P. Bell and Jeffrey C. Lagarias, *3x+1 Inverse Orbit Generating Functions
Almost Always Have Natural Boundaries*, arXiv:1408.6884v1 (2014; published Acta
Arith. 170 (2015) 101-120; 15 pp.). For the 3x+k map, the generating functions
of backward orbits are shown to have the unit circle as natural boundary for
almost all starting points (for k = 1, all points except the orbit of 1 are
conditional on the 3x+1 conjecture). A no-go for analytic-continuation attacks
through inverse-orbit generating functions: it marks where the analytic door is
walled. Consumed directly:
[[g2_divergence/gf/L172_rational_genfun_periodicity/_index|L172 resolves this
paper's section-7 open problem (Corollary C3) and links this PDF as its primary
source]], with the novelty scan recorded on
[[g2_divergence/gf/L172_rational_genfun_periodicity/doors/prior_art_positioning/_index|its
prior_art_positioning door]]. Context:
[[g2_divergence/gf/L180_pinning_package/doors/ap_dichotomy_indicator/_index|L180's
ap_dichotomy_indicator door]] runs the same Polya-Carlson dichotomy engine at
radius exactly 1 on a forward-orbit object.

Read status: claims checked — the consumed statement is the Section 7 open problem on the forward-orbit generating functions h_{k,n} (with its easy half, eventually periodic orbit implies rational h_{k,n}), read directly from the held PDF and quoted verbatim in L172's _proof.md (C3), author-recorded (the novelty scan records "a direct read of section 7 from the paper PDF"); L172's fresh-context verifier flagged the family scope k == +-1 (mod 6) from the quoted passage, with no re-read of the PDF recorded on its part. The paper's natural-boundary theorems (its main results) are not consumed and were not read against the text -- summary grade only. Proofs not verified (there is no proof to check behind an open problem; C3 supplies the missing implication itself).

### neklyudov_2021_functional_analysis_collatz.pdf

Mikhail Neklyudov, *Functional Analysis Approach to the Collatz Conjecture*,
arXiv:2106.11859v9 (2022; published in Results Math. (2024); 15 pp.). Associates
a linear (composition/transfer) operator to the Collatz map; cycles and
hypothetical divergent trajectories correspond to classes of fixed points,
absence of nontrivial cycles implies hypercyclicity, and the index of Id-T on
the Hardy space H^2(D) bounds the number of cycles. The operator-theoretic
dictionary for the corpus's cycle and divergence questions -- hook prospective,
consumed nowhere: no corpus page cites the paper or runs
Hardy-space/hypercyclicity machinery. Nearest adjacent fronts:
[[g2_divergence/zeta/L269_realized_zeta_atomicity/doors/operator_fredholm_promotion/_index|L269's
operator_fredholm_promotion door prices a transfer operator whose Fredholm
determinant is the untruncated cycle zeta]], and
[[wall/foundations/L289_exact_mahler_data/_index|L289 computes the corpus's own
composition operator on Mahler coefficients over Z_2]] -- a different space with
no hypercyclicity content; the fit is not verbatim.

Read status: unread — no consumer; the Fredholm-index cycle bound (index of Id - T on H^2(D) bounds the number of cycles) and the hypercyclicity dictionary are summarized from the paper, not read clause by clause, and the only in-tree contact is L269's open neklyudov_index_twin_audit lead, whose author-recorded page-level pass through the held PDF (sign-covariance of the quantitative skeleton) awaits the fresh-context audit and consumes nothing. Proofs not verified.

### krasikov_lagarias_2003_bounds_difference_inequalities.pdf

Ilia Krasikov and Jeffrey C. Lagarias, *Bounds for the 3x+1 Problem using
Difference Inequalities*, arXiv:math/0205002v1 (2002; published Acta Arith. 109
(2003) 237-258; 21 pp.). Sets up systems of difference inequalities for the
occupancy of congruence classes under backward iteration and derives the density
lower bound: the count of integers below x whose orbit reaches 1 is at least
x^0.84 for all sufficiently large x -- the strongest unconditional bound of its
kind. Consumed statement-grade by
[[g2_divergence/b1/L83_asymptotic_size_floor/_index|L83's asymptotic size floor,
which imports Theorem 6.1 through a three-step bridge to the T-successor target
and flags the numeric-LP provenance of the k = 11 constants]]; discharging that
flag in exact arithmetic is
[[g2_divergence/b1/L83_asymptotic_size_floor/doors/exact_lp_certification/_index|the
open exact_lp_certification door]], whose feasible point and Table 2 constants
this paper is the printed source for. The ladder rungs
[[g2_divergence/b1/L148_kl_ladder_rung3/_index|L148]] and
[[g2_divergence/b1/L149_kl_ladder_rung4/_index|L149 pin their
untruncated-supremum identities to Table 2's gamma_k values to all printed
decimals]].

Read status: claims checked — Theorem 6.1 (pi_a(x) >= x^0.84 for each positive a with 3 not dividing a, for all sufficiently large x, threshold unspecified), Theorem 2.2's scale-free form (phi_k^m(y) >= (c_k^m / (4 max c_k^m)) lambda^y with the infimum over non-cycle targets and the LP constraint c_k^m >= 1) and the Table 2 k = 11 row (lambda = 1.7922310, C_max = 98.4009647, attributed to D. Applegate's numeric computation) read against the primary text with hypotheses discharged line by line in L83's _proof.md, and re-read verbatim by L83's fresh-context refutation campaign in its literature-interface audit (tier 1); L148/L149 pin Table 2's gamma_k digits as consistency data only. Proofs not verified: L83 does not re-prove Theorems 6.1/2.2, and the k = 11 LP feasibility is consumed at numeric-LP grade behind the open exact_lp_certification door.

### bernstein_1994_noniterative_2adic.pdf

Daniel J. Bernstein, *A non-iterative 2-adic statement of the 3N+1
conjecture*, Proc. Amer. Math. Soc. 121 (1994) 405-408 (author-hosted
copy, cr.yp.to/papers/231.pdf; 4 pp.). Defines the permutation Phi of
the 2-adic integers by paired expansions Q = 2^{d_0} + 2^{d_1} + ...
and N = (-1/3)2^{d_0} + (-1/9)2^{d_1} + ..., and restates the 3N+1
conjecture non-iteratively as Z^+ contained in Phi((1/3)Z). The
integer-side statement of the 2-adic frame the spine states internally
and unattributed:
[[spine_potential/L27_schema_v1_impossibility/_index|L27's killer
classes -1 mod 2^d are exactly its integer shadows of the 2-adic fixed
point -1]], and
[[spine_potential/L112_germ_channel_lockin/_index|L112's germ channels
are v2-depth classes -- 2-adic balls in substance, stated in
ultrametric vocabulary]]. Frame-grade hooks: neither claim names
Bernstein (the corpus's attribution home for the 2-adic conjugacy is
L219 -- see the bernstein_lagarias_1996 card).

Read status: claims checked — the consumed statement is the defining expansion of Phi (display (2): Phi(z) = -sum_i 2^{a_i} 3^{-(i+1)} over the ones-positions a_i of z), with Corollary 1 (Phi(Q cap Z_2) subset Q cap Z_2) and Theorem 3 (a positive integer's parity word is never finite or cofinite), read against the held PDF (SHA-256 pinned) on L527's phi_conjugacy_dictionary lead and machine-checked against the corpus's 2-adic seed nu(w) (sparse_bank_stratification evidence, PROBE 1: four seeds, 120 letters, zero mismatches), author-recorded; consumed by L601 (nu(w) is Phi(w) verbatim, so TIF* is a slice of the Periodicity Conjecture's open half) and read again at display (2) by L563's published_rebase_imports route; L27/L112 state the frame unattributed. Proofs not verified.

### bernstein_lagarias_1996_conjugacy_map.pdf

Daniel J. Bernstein and Jeffrey C. Lagarias, *The 3x+1 conjugacy map*,
Canad. J. Math. 48 (1996) 1154-1169 (author-hosted retypeset copy,
cr.yp.to/papers/3x1conjmap-19960215-retypeset20220326.pdf; 16 pp.).
The conjugacy Phi on Z_2 with Phi o S o Phi^{-1} = T (S the 2-adic
shift, T the shortcut map), studied through its induced permutations
Phi_n on Z/2^n: cycle structure of order 2^{n-4} for n >= 6, 1-cycle
counts, and the generalization to ax+b maps. Consumed at attribution
grade by [[wall/adelic/L219_halo_law/_index|L219's halo law, which
credits the underlying isometry -- parity agreement equals 2-adic
proximity, T conjugate to the shift -- to Bernstein and Lagarias as
folklore and packages it as the law itself]];
[[wall/adelic/L218_adelic_dichotomy_void/_index|L218's proof consumes
the isometry by name as its 2-adic pinning step]], and L220/L221
consume it mediated through L219's packaged form. The spine's
germ/channel frame (L27, L112) states the same 2-adic reading
unattributed -- see the bernstein_1994 card. Vocabulary caution: the
corpus writes "parity word", never "parity vector", and does not
distinguish this paper from bernstein_1994; this shelf holds both.

Read status: claims checked — the consumed statements are the conjugacy's defining displays (1.4) Phi(x) == x (mod 2), (1.5) Phi^{-1}(x) = sum_i (T^i(x) mod 2) 2^i, (1.6) the Phi expansion, and Appendix A's isometry (parity agreement equals 2-adic proximity; Cor. A.3 for uniqueness), read against the held retypeset PDF (SHA-256 pinned) on L527's phi_conjugacy_dictionary lead -- which also records the paper's k == +-1 (mod 6) no-divergence equivalence and its "not related to the 3x+1 Conjecture" disclaimer -- and at (1.6)/Cor. A.3 by L563's published_rebase_imports route, author-recorded; consumed by L601 (TIF* as a slice of the Periodicity Conjecture's open half, via the lead's machine-checked identification nu(w) = Phi(w)) and at attribution grade by L219/L218, whose proofs re-derive the isometry self-contained rather than checking the paper's. Proofs not verified; the Phi_n cycle-structure theorems are not consumed.

### tao_2019_almost_all_orbits.pdf

Terence Tao, *Almost All Orbits of the Collatz Map Attain Almost Bounded
Values*, arXiv:1909.03562v7 (2019; published Forum Math. Pi 10 (2022) e12; 58
pp.). For the Collatz map Col on the positive integers (3N+1 at odd N, N/2 at
even N — a convention distinct from the corpus's T and Syr; pin before quoting),
shows Col_min(N) <= f(N) for almost all N in logarithmic density, for any f
tending to infinity. The proof establishes fine-scale equidistribution of the
Syracuse random variables mod 3^n via Fourier-analytic character-sum decay
estimates. Consumed statement-grade by
[[g2_divergence/b2/L437_tao_grade_boundary/_index|L437's boundary theorem, whose
witness clauses cite the almost-bounded-values theorem as their sole
statement-grade external input]]; the Tao-grade interface is minted against this
paper in [[g2_divergence/b2/L433_tao_grade_axioms/_index|L433's axioms
Ax4/Ax5]], and [[g2_divergence/b2/L434_tao_consumption_map/_index|L434 matches
the mechanism inventory object by object]], holding character-sum decay as an
abstract import whose exact quantifiers
[[g2_divergence/b2/L434_tao_consumption_map/doors/character_sum_import/_index|the
character_sum_import door mandates pinning from this paper]] before any
load-bearing use. On the wall, [[wall/wallb/d4_d5/L302_tao_mechanism/_index|L302
classifies a self-contained reconstruction of the paper's mechanism behind a
source fence]] -- stale verification, not refuted: its terminal residue clause
consumes refuted-as-stated L249, so the row warrants nothing until re-verified;
cited from memory, the line-by-line audit that would retire the fence
deliberately not claimed; this holding is what that audit would read -- with
[[wall/wallb/d4_d5/L302_tao_mechanism/doors/sigma_variant_refinement/_index|the
open sigma_variant_refinement door]] on the exceptional-set structure.
Prospective beyond that:
[[g2_divergence/b2/L435_tao_axiom_compliance/_index|L435's compliance table]]
needs character decay for inhomogeneous offset-word functionals that the cited
import does not cover, and
[[models_computation/L492_survival_spectral_gap/doors/reopened_spectral_program/_index|L492's
reopened spectral program]] prices Tao-adjacent character-sum contraction
without citing the paper.

Read status: unread — the consumed statement is the almost-bounded-values theorem (Col_min(N) < f(N) for almost all N in logarithmic density, for any f tending to infinity), consumed statement-grade by L437 (Step 3 of (alpha-3)) and minted into L433's Ax4/Ax5 and L434's inventory from the arXiv citation and a survey-grade inventory, never read against the held text: L437's convention bridge covers "whichever of the three standard conventions" the theorem carries rather than pinning the paper's, no consuming page or verify record cites a theorem number or page, and L302's reconstruction is cited from memory behind its source fence. L434's headline_decay_pin lead reads Proposition 1.17, Proposition 1.14, Remark 1.18 and Lemma 1.12 against the paper, but as tier-0 context consumed by nothing while the character_sum_import door's pin stays unrecorded. Proofs not verified.

### bell_miles_ward_2013_polya_carlson_dichotomy.pdf

Jason Bell, Richard Miles, and Thomas Ward, *Towards a Polya-Carlson dichotomy
for algebraic dynamics*, arXiv:1307.2369v1 (2013; published Indag. Math. 25
(2014) 652-668; 19 pp.). Results and background rationale for a dichotomy
between rationality and a natural boundary at the unit circle for the dynamical
zeta functions of compact group automorphisms, with the natural-boundary side
proved for families of S-integer systems. Raw material for
[[g2_divergence/gf/L180_pinning_package/doors/mt1_below_radius_one_criterion/_index|L180's
mt1_below_radius_one_criterion door, whose named theorem target is a
Polya-Carlson/Szego analogue below radius 1 -- this paper is the shelf's
specimen of pushing the dichotomy beyond its classical home]], including that
door's residual routes (d)/(e) and the algebraization-criteria upgrade path (the
Borel-Dwork line) on [[g2_divergence/gf/L180_pinning_package/_index|L180's
pinning package]]. Hook prospective -- no corpus page cites this paper. Shelved
beside bell_lagarias_2014_genfun_natural_boundaries.pdf.

Read status: unread — no consumer; no corpus page cites the paper, and the card summarizes the rationality/natural-boundary dichotomy and its S-integer results without reading any statement clause by clause; L180's mt1_below_radius_one_criterion door names it as the shelf's specimen only. Proofs not verified.

### applegate_lagarias_1995_density_bounds_1.pdf

David Applegate and Jeffrey C. Lagarias, *Density bounds for the 3x+1
problem. I. Tree-search method*, Math. Comp. 64 (1995) 411-426 (AMS
open back issues, S0025-5718-1995-1270612-0; 16 pp.). For the shortcut
map T: exhaustive search of pruned backward trees to depth 30 gives
(1.302)^k <= n_k(a) <= (1.359)^k for the level-k counts of the inverse
tree, hence pi_a(x) >= x^0.65. Held as the tree-search opening of the
density-bound line this shelf carries forward (part II, then
krasikov_lagarias_2003); hook prospective -- no corpus claim consumes
the tree-search method itself. The nearest live front is
[[g2_divergence/b1/_index|the b1 program's C-native
predecessor-pressure ladder]], the same backward-tree counting
mathematics rebuilt with exact Perron certificates.

Read status: unread — no consumer; the card summarizes Theorem 1.2's bound ((1.302)^k <= n_k(a) <= (1.359)^k, hence pi_a(x) >= x^0.65) without a clause-by-clause read, and the pages that open the held PDF are open leads, not consumers: L83's tree_search_cycle_root lead reads Theorem 1.2 and Theorem 2.1's proof (display (2.15)) off the source for a door route, and L191's tree_search_fence_bypass and L564's four_move_supply_weld leads cite it at survey grade; no claim consumes the tree-search method. Proofs not verified.

### applegate_lagarias_1995_density_bounds_2.pdf

David Applegate and Jeffrey C. Lagarias, *Density bounds for the 3x+1
problem. II. Krasikov inequalities*, Math. Comp. 64 (1995) 427-438
(AMS open back issues, S0025-5718-1995-1270613-2; 12 pp.). Encodes
Krasikov's difference inequalities as a nonlinear program over
congruence classes mod 3^9 and certifies pi_a(x) >= x^0.81. The direct
ancestor of the held krasikov_lagarias_2003 x^0.84 bound, and consumed
at citation grade where
[[g2_divergence/b1/L149_kl_ladder_rung4/_index|L149's complete
Table-2 pin attributes the gamma_k values through k = 9 to
Applegate-Lagarias]]. The class-level formalization of the
difference-inequality machinery is
[[g2_divergence/c2/L15_congruence_counting_class/_index|L15's
congruence-counting class]], whose raise_the_certified_ladder door
extends certified rungs by Bellman-game certificates -- an ancestry
hook, prospective: neither that page nor its door names this paper.

Read status: unread — consumed at attribution grade only: L149's complete Table 2 pin credits the gamma_k values through k = 9 to Applegate-Lagarias, read from Krasikov-Lagarias 2003's Table 2 rather than from this paper; no statement of this paper (the nonlinear program mod 3^9, the x^0.81 certificate) has been read against the held text by any corpus page, and L564's four_move_supply_weld lead cites it at survey grade. Proofs not verified.

### krasikov_1989_how_many_numbers (reference only)

Ilia Krasikov, *How many numbers satisfy the 3x+1 conjecture?*,
Internat. J. Math. Math. Sci. 12 (1989) 791-796
(doi 10.1155/S0161171289000979). No file held: the journal is
nominally open access, but neither the Wiley-hosted copy nor the EMIS
mirror is openly fetchable and no author or repository scan could be
located. Source of the difference inequalities (theta(x) > c x^{3/7})
that Applegate-Lagarias II turns into certified exponents and
krasikov_lagarias_2003 sharpens to x^0.84. Hook prospective -- no
corpus page names this paper; its method reaches the corpus only
through the held descendants, consumed at
[[g2_divergence/b1/L83_asymptotic_size_floor/_index|L83's asymptotic
size floor]].

Read status: unread — no file held and no consumer; no corpus page names the paper, its difference inequalities (theta(x) > c x^{3/7}) are summarized from the descendants' citations, and its method reaches the corpus only through Krasikov-Lagarias 2003's Theorems 6.1 and 2.2 as consumed at L83. Proofs not verified.
