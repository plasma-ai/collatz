---
name: evertse_1984_sums_of_s_units
title: "Evertse (1984): sums of S-units and linear recurrences"
desc: |
  Evertse (1984): only finitely many nondegenerate projective S-unit
  solutions of x_0 + ... + x_n = 0 over a number field (Theorem 1,
  Corollary 1) -- the qualitative import behind L580's bounded-bank
  exclusions, with the scaling pinned by the consumer.
tags: []
sources: []
license: reserved
created: 2026-09-09T15:11:17Z
updated: 2026-11-30T21:36:57Z
---

# Evertse (1984): sums of S-units and linear recurrences

[[_index|..]]

[[evertse_1984_sums_of_s_units/corollary_1|corollary_1]]: For c > 0, 0 <= d < 1, and a finite set S_0 of prime numbers, only finitely
many integer tuples have vanishing sum, no vanishing proper subsum, gcd 1,
and prod_k |x_k| prod_{p in S_0} |x_k|_p <= c ||x||^d; tuples composed of
the primes in S_0 are the case where that left side is 1.

[[evertse_1984_sums_of_s_units/theorem_1|theorem_1]]: Over a number field K with a finite place set S containing the infinite
places, and for c > 0, 0 <= d < 1, only finitely many (c, d, S)-admissible
projective points satisfy x_0 + ... + x_n = 0 with no proper nonempty
subsum vanishing; the S-unit case is c = 1, d = 0. Qualitative as printed (no
count, no height bound); ineffective by its proof method, Schlickewei's p-adic
Thue–Siegel–Roth–Schmidt theorem, which the paper names on page 225 without
any effectivity remark.

[[evertse_1984_sums_of_s_units/theorem_2|theorem_2]]: Over a number field K with a finite place set S containing the infinite
places: for every eps > 0 there is a constant C, depending only on eps,
S, K and n, such that every vector of n + 1 integers of K with no
vanishing nonempty subsum satisfies the lower bound (14) at every
nonempty subset T of S. The constant is asserted to exist and is not
computed.

***

## Source and access

Jan-Hendrik Evertse, *On sums of S-units and linear recurrences*, Compositio
Mathematica **53** (1984), no. 2, 225–244 (Martinus Nijhoff Publishers,
Dordrecht, per the header of page 225). No DOI is cited: a Crossref
bibliographic query returns no record for the article and the Numdam catalog
record carries none.

The inspected copy is the Numdam digitization (21 PDF pages: the repository
cover and journal pages 225–244), reached from the
[catalog record](https://www.numdam.org/item/CM_1984__53_2_225_0/) through its
PDF link (`https://www.numdam.org/item/CM_1984__53_2_225_0.pdf`). The copy read
was `evertse_1984_sums_of_s_units.pdf` (1,228,674 bytes). It is the copy L580's
evertse_primary_pass lead read. Its cover carries this notice, quoted verbatim:
"© Foundation Compositio Mathematica, 1984, tous droits réservés. L’accès aux
archives de la revue « Compositio Mathematica »
(http://http://www.compositio.nl/) implique l’accord avec les conditions
générales d’utilisation (http://www.numdam.org/conditions). Toute utilisation
commerciale ou impression systématique est constitutive d’une infraction pénale.
Toute copie ou impression de ce fichier doit contenir la présente mention de
copyright." (© Foundation Compositio Mathematica, 1984, all rights reserved.
Access to the archives of the journal "Compositio Mathematica" implies agreement
with the general conditions of use. Any commercial use or systematic printing
constitutes a criminal offence. Every copy or printout of this file must carry
this copyright notice.) The card records the notice as printed and infers no
license from it. The embedded text layer drops every display, so the statements
below were read on the page images.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

The paper works over an algebraic number field K of degree D with a finite set
S of primes (places) of K containing the infinite ones. An S-unit is an
element with ‖α‖_v = 1 at every place outside S and an S-integer one with
‖α‖_v ≤ 1 there; page 226 prints "v ∈ S" in both clauses, a slip against the
admissibility condition (6) and the "Clearly" sentence on page 227, and every
later use, which run the standard convention. The height ‖x‖ of a coordinate
vector is the largest conjugate of a coordinate (display (2)) and H(X) the
product over all places of the coordinate maxima (display (3)); for K = Q,
‖x‖ = H(X) exactly when the integer coordinates have gcd 1 (display (5)). A
projective point is (c, d, S)-admissible when its coordinates can be chosen
S-integral with ∏_{v∈S} ∏_k ‖x_k‖_v ≤ c·H(X)^d (display (6)); the
coordinates of a (1, 0, S)-admissible point can be chosen to be all S-units
(page 227), and the converse, that a point with S-unit coordinates is
(1, 0, S)-admissible, is a one-line consequence of the product formula, not a
printed clause.
[[evertse_1984_sums_of_s_units/theorem_1|Theorem 1]] (page 227):
for c > 0 and 0 ≤ d < 1, only finitely many (c, d, S)-admissible projective
points satisfy x_0 + ... + x_n = 0 with no proper nonempty subsum vanishing.
[[evertse_1984_sums_of_s_units/corollary_1|Corollary 1]] (page 227)
is the K = Q form: finitely many integer tuples with vanishing sum, no
vanishing proper subsum, gcd 1, and the weighted size condition (12) over a
finite set S_0 of prime numbers. Theorem 2 (page 228) is the engine, a
Roth-strength lower bound (14) on the size, at the places of a subset T of
S, of a sum with no vanishing subsum, with a constant asserted to exist,
depending only on ε, S, K and n; §2 (pages 230–234) derives it from
Schlickewei's p-adic Thue–Siegel–Roth–Schmidt theorem (Theorem 4, page 231)
and §3 (pages 234–235) derives Theorem 1 from it. Theorem 3 (page 229)
applies Theorem 1 to a nondegenerate linear recurrence with at least two
characteristic roots: the greatest prime-ideal norm P_K(u_r/u_s) tends to
infinity with r for r > s and u_s ≠ 0, without an explicit lower bound.
Corollaries 3–4 (page 230) recover van der Poorten's results (P_K(u_r)
tends to infinity; finitely many pairs r ≠ s with u_r = u_s); §4 proves
Theorem 3. No statement bounds the size or the number of solutions, and the
proof of Theorem 1 ends in H(X)^{(1−d)/2} ≤ c_14/c_18 (page 235), whose
constant inherits Theorem 2's asserted one, so no explicit bound is
printed: every finiteness statement is qualitative, and ineffective by the
method, though the paper prints no effectivity remark. Part of the results
were obtained independently by van der Poorten and Schlickewei (page 225).

The corpus consumes Theorem 1 in its S-unit case, as published and never
re-proved.
[[../wiki/theory/g1_tower/L580_bounded_bank_sunit_exclusion/_index|L580's bounded-bank S-unit exclusions]] name it as their conditionality: finitely
many projective S-unit solutions of x_0 + ... + x_n = 0 with no vanishing
proper subsum, applied to THEOREM U's four-term hop sum and to the
endpoint-only bridge sum, with Corollary 1 co-cited by locator only and the
ineffectivity fence stated;
[[../wiki/theory/g1_tower/L580_bounded_bank_sunit_exclusion/_proof|L580's proof page]]
carries the quotation and the hypothesis audit and pins the projective
scaling by the constant coordinate −1. Two rows position against the
import without consuming it:
[[../wiki/theory/g1_tower/L610_two_run_hop_ceiling/_index|L610]] names L580(a)
as qualitative and ineffective by this import, and
[[../wiki/theory/g1_tower/L612_low_low_hop_census/_index|L612]] records that the
paper gives neither a cardinality nor a height bound. On the research side,
[[../wiki/research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/evertse_primary_pass/_index|the
evertse_primary_pass lead]] is the verbatim transcription and five-seam import
audit this card corroborates, and the page that licenses Corollary 1 as a
bypass of the scaling seam for the gcd-1 hop tuples;
[[../wiki/research/g1_tower/shared_break_ledger_l428/routes/sunit_lattice_bank_exclusion/_index|the
S-unit-lattice bank route]] proposes Corollary 1 at a fixed place set for
mantissas of any size in a finitely generated lattice;
[[../wiki/research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/smooth_support_exclusion/_index|the
smooth-support lead]] consumes the import through L580;
[[../wiki/research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/cycle_lineage_prior_pass/_index|the
cycle-lineage prior pass]] and
[[../wiki/research/g1_tower/shared_break_ledger_l428/routes/coset_minimum_duality/_index|the
coset-minimum duality route]] sweep its reverse citation graph; and
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/reset_toll_ceiling/_index|the
reset-toll ceiling lead]] names it as an external input it has not checked.
Theorem 2 is also consumed by
[[../wiki/theory/g2_divergence/L925_large_power_bridge_separation/_index|L925]]
using its display (14) (page 228) at this card's standing, claims checked
and proof unverified, at its published qualitative strength with ineffective
constants and onset, and its page discloses that the underlying proof of
Schlickewei's theorem is unread.
The coefficient-uniform count successors have their own cards,
[[evertse_gyory_1988_weighted_unit_equations/_index|Evertse–Győry
1988]] and
[[evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/_index|Evertse–Schlickewei–Schmidt
2002]].

Against the print, L580's paraphrase departs in two harmless places. It
states the import for "a finite set of places S", where Theorem 1 requires S
to contain the infinite places: leg (a) lists ∞ in its place set
{∞, 2, 3} ∪ {p : p | m·m'}, while leg (b) names its place set by the finite
primes generated by {2, 3, m_0, m_W} only, and adjoining ∞ changes nothing.
And its "projective S-unit solutions" is the (1, 0, S)-admissible case of a
theorem printed for all (c, d, S)-admissible points with d < 1. The subsum
convention, the projective scaling, the fixed term count, and the qualitative
scope are as printed; the ineffectivity L580 attributes to the Subspace lineage
matches the method the paper declares on page 225 and the existential constant
of Theorem 2, though the paper prints no effectivity remark.

**Read status: claims checked.** The definitions on page 226, Theorem 1 and
Corollary 1 on page 227, and Theorem 2 on page 228 were read clause by clause
on the page images of the Numdam copy, and Theorem 3 and Corollaries 3–4 on
pages 229–230. The proofs (§§2–4), Theorem 4, Corollary 2, and the lemmas of
§4 are not verified; the recurrence results have no corpus consumer, and the
evertse_primary_pass lead records that they do not transfer to the anchor
recursion.

## Extracted results

- [[evertse_1984_sums_of_s_units/theorem_1|Theorem 1: finitely many nondegenerate admissible solutions]].
- [[evertse_1984_sums_of_s_units/corollary_1|Corollary 1: the integer form over Q]].
- [[evertse_1984_sums_of_s_units/theorem_2|Theorem 2: a lower bound for a sum with no vanishing subsum]].

[[../wiki/theory/g1_tower/L3580_priced_resonance_resource/_index|L3580 consumes Theorem 2 at fixed dimension]] to prove finiteness of priced
positive-offset records and rational-pole asymptotics. Its specialization
retains every coordinate's factor outside 2 and 3 and makes no dimension-uniform
constant claim. [[../wiki/theory/g1_tower/L3582_binary_cost_lookahead_barrier/_index|L3582 consumes Theorem 1's projective finiteness]] for a minimal vanishing
subsum of a fixed-length S-unit relation, reading the multiplier exponent
from a projective ratio. The digit-count threshold is ineffective, separately
for each fixed number of binary blocks; neither a solution count nor an
effective onset is inferred. Both deductions retain author standing.

[[../wiki/theory/g1_tower/L3835_bank_elimination_price/_index|L3835 consumes Theorem 2 for a three-coordinate bank comparison]]
and [[../wiki/theory/g1_tower/L3838_joint_common_phase_price/_index|L3838 consumes it for three- and four-coordinate signed comparisons]].
Both use K=Q and S=T={infinity,2,q}, q in {3,5}, with all primitive
outside factors retained and no proper vanishing subsum. They derive
Phi<=epsilon log H+C at each fixed dimension; neither supplies a
constant uniform in growing support or an independent review of the
source theorem. The source read status is unchanged.

[[../wiki/theory/g1_tower/L3792_fixed_horizon_arithmetic_profiles/_index|L3792 consumes Theorem 2 for finite arithmetic horizons]]
over Q with S={infinity,2,3}, using T={2} for binary spans and T=S for
primitive height prices. It omits one coordinate of each minimal vanishing
component before applying the theorem, and keeps every outside part.
[[../wiki/theory/g1_tower/L3793_continuous_horizon_blend_obstruction/_index|L3793 consumes those profiles through L3792]]
to exclude continuous finite blends. Both have author standing only;
neither uses a constant uniform in the horizon or the polynomial degree.
For this application the statement on printed page 228, displays (13)-(14),
was checked against the page image, and the induction through displays
(22)-(23) was read. The underlying Subspace Theorem remains an external
published premise; this reading does not independently verify the source proof.

[[../wiki/theory/g1_tower/L3811_phase_funded_fixed_bank_windows/_index|L3811 specializes Theorem 2, display (14), to each fixed positive reset window and separately to arrivals and departures]]. Its constants retain their dependence on the number of summands; the application does not provide a growing-window bound or change this source's read status.

[[../wiki/theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452 consumes Theorem 2, display (14), for its fixed-term depth budgets]]
over Q with S={infinity,2,3} and T={2}, at each fixed number of summands.
It keeps every coordinate's factor outside 2 and 3 and charges the heights
of those factors. Its constants depend on that number, and no bound uniform
as the number of summands grows is inferred. L1452 has author standing only,
and the source read status is unchanged.

[[../wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499 consumes Theorem 2, display (14), for the total depth of a fixed number of consecutive odd runs]],
over Q with S={infinity,2,3} and T={2}, at each fixed number r of runs,
and derives that only finitely many positive cycles have fewer than
c ln K circuits, K counting odd steps. Its constants depend on r and are
not computed, so its proof is ineffective. It reads the theorem with the
constant positive, which the print does not state. L13499 stands at tier 1
as a theorem conditional on Theorem 2 so read, and the source read status
is unchanged.

[[../wiki/theory/g1_tower/L3817_source_path_height_account/_index|L3817 applies Theorem 2 to the two primitive children of each positive packet merge with binary excess]]. It uses K=Q, n=1, S={infinity,2,3}, T={2}, and the same fixed constant at every such merge. The sum of these point heights is bounded separately by an exact positive source-path identity, so no constant uniform in growing support is inferred. The statement on printed page 228, displays (13)-(14), was checked against the page image for this application. Its proof re-derives the specialization only; the published theorem and its underlying Subspace Theorem remain external premises, with this source's read status unchanged.

[[../wiki/theory/g1_tower/L11803_primitive_chain_full_content/_index|L11803 applies Theorem 2 to a primitive center-chain relation after omitting one coordinate]].
It uses K=Q and S=T={infinity,2,3}, retains every outside factor and proves
the actual point-height bound separately. Nondegeneracy is explicit and
the constant depends on the fixed number of links. The specialization was
rederived from the statement in the transcription; no additional page-image
or independent source-proof verification is claimed, and the source read
status is unchanged.

The [[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/_index|source-divisor exchange sketch]]
consumes Corollary 1 for primitive three-term comparison tuples with
S_0={2,3}. Polynomial leading bounds and a fixed power saving in the complete
price imply its weighted size hypothesis. This is a conditional contradiction
consumer with no effective cutoff; the H2-conditioned schedule supplier
remains open.

[[../wiki/theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/_index|L13511 consumes Corollary 1 as a lower bound for the product of the parts prime to S_0]],
at each number of coordinates from 2 to R + 2, for the unfolded relation
of a chain q x' = m x + d with at most R non-zero d. It derives the bound
from the printed finiteness at c = 1, keeps every outside factor, and
proves the absence of vanishing subsums on its own page. Its constants
depend on R and are not computed.
[[../wiki/theory/g2_divergence/L13512_uniform_seed_even_step_floor/_index|L13512 consumes it through L13511]]
for a floor on the even steps of an orbit that is uniform in the seed.
Both have author standing only, and the source read status is unchanged.
