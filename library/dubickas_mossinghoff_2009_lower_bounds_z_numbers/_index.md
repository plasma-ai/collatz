---
name: dubickas_mossinghoff_2009_lower_bounds_z_numbers
title: "Dubickas–Mossinghoff (2009): Lower bounds for Z-numbers"
desc: |
  Dubickas–Mossinghoff (2009): search algorithms and computed lower bounds
  for Z_{p/q}-numbers, including that a Z_{3/2}-number, if one exists,
  exceeds 2^57, and their link to approximate-multiplication maps. Section 1
  poses the 4/3 termination problem and its generalization to ceiling maps
  on chosen residue classes.
tags:
- collatz_computation
sources: []
license: reserved
created: 2026-10-27T04:03:35Z
updated: 2026-12-04T03:28:21Z
---

# Dubickas–Mossinghoff (2009): Lower bounds for Z-numbers

[[_index|..]]

***

## Source

Artūras Dubickas and Michael J. Mossinghoff, *Lower bounds for Z-numbers*,
Math. Comp. 78 (2009), no. 267, 1837-1851,
[doi:10.1090/S0025-5718-09-02211-X](https://doi.org/10.1090/S0025-5718-09-02211-X).
The copy read is the publisher's PDF, from the article's page at the DOI
above: 15 PDF pages carrying the printed pages 1837-1851. The first printed
page carries "©2009 American Mathematical Society" and names no license. An
[author-hosted copy of the published PDF](https://mif.vu.lt/~dubickas/files/dvifai/1znumbers.pdf),
read on 2026-11-10, prints the same copyright line and the footer "License or
copyright restrictions may apply to redistribution; see
http://www.ams.org/journal-terms-of-use".

No file of this source is held: no license on record permits its
redistribution, and the card cites the edition it names above.

## Digest and reading status

For a rational noninteger p/q with p > q ≥ 2, a real λ > 0 is a
Z_{p/q}-number when {λ(p/q)^n} < 1/q for every integer n ≥ 0. Mahler's
Z-numbers are the case p/q = 3/2 (p. 1839). The paper develops several
algorithms that search for Z_{p/q}-numbers and uses them to bound such
numbers from below for several p and q. By the abstract, a Z_{3/2}-number,
if one exists, is greater than 2^57.

Section 1 (pp. 1837-1838) opens with the 4/3 problem. The map sends
x → 4x/3 for x ≡ 0 (mod 3) and x → (4x+1)/3 for x ≡ 2 (mod 3), and stops
for x ≡ 1 (mod 3); its termination for every positive start is open, and
the paper sets it beside the 3x+1 problem. More generally, for p/q > 1 and
a nonempty set S of residues mod q with |S| < q, map (1.1) sends x to
⌈px/q⌉ while x mod q lies in S, and stops otherwise. The paper states
(p. 1838) that termination of (1.1) for every p/q and every such S would
imply that Mahler's Z-numbers, and certain generalizations, do not exist;
the proof is its Proposition 3.1.

**Read status: claims checked; the problems are posed questions, so no proof
applies to them.** The statements the corpus consumes were read clause by
clause against the page images of the publisher's PDF: the 4/3 problem
(p. 1837), map (1.1) and its termination problem (p. 1838), the definitions
of Mahler's Z-numbers (p. 1839) and of Z_{p/q}-numbers (p. 1840), and the
statement of Proposition 3.1 (p. 1841). The abstract and Sections 1–3 were
read. The elementary two-digit mechanism for $q<p<2q$ is re-derived in the
linked native reductions. The proof of the general proposition, the
algorithms and the computed tables are not independently verified or
consumed as premises. Only the published problems and definitions supply
the connections below; no source termination theorem is used.

[[andrieu_eliahou_vivion_2026_rational_base_normality/_index|Andrieu, Eliahou and Vivion's preprint]]
(arXiv:2510.11723v2, posted 7 April 2026) still presents the 4/3 termination
question as unresolved (Question 3.12, p. 14), and its proposed rational-base
normality conjecture would imply termination (Proposition 3.13). That page
was read as text and image. This is a status check at one later source, not
an exhaustive later search.

## Corpus hook

[[../wiki/theory/models_computation/L13482_four_thirds_triple_equivalence/_index|L13482 shows that one explicit triple of class transpositions has only finite orbits exactly when the 4/3 map terminates on every positive integer]],
with its proof on
[[../wiki/research/models_computation/ct_finite_orbits/four_thirds|the 4/3 three-transposition page]].
It consumes the Section 1 formulation of the 4/3 problem exactly as printed
and proves an equivalence, not termination.

[[../wiki/theory/g2_divergence/L10297_bounded_run_block_z_reductions/_index|L10297 uses the generalized definition
and derives two native block implications directly]]. This is a
definition-level connection; neither the source's nonexistence expectations
nor a numerical lower bound is used as a proof premise.

[[../wiki/theory/g2_divergence/L10300_native_block_ceiling_maps/_index|L10300 uses the Section 1 definition
of map (1.1)]] and derives three native block equivalences, including the
243/128 map restricted to one invariant residue class. This consumes only
the printed definitions, not a source termination theorem.
Its clause that termination of the first two maps excludes Z_{9/8}- and
Z_{2187/2048}-numbers is the case S = {0, 7}, S = {0, 221} of
Proposition 3.1, re-derived there.

[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/source_classes/scope|The three literal source prices]] specialize the published termination problem
to three explicit rational multipliers and residue sets. Termination implies
the respective exclusions; no converse from one restricted source coset,
or classical three-halves implication for those exclusions, is asserted.

[[../wiki/theory/models_computation/source_elimination/L10054_binary_ceiling_survivors/_index|L10054 identifies its positive-integer survivor target with the parameter case p=243, q=128, S={18,87} of (1.1)]].
This uses the definition and an in-tree integer coordinate proof, not
Proposition 3.1 or a claimed transfer to Mahler's Z-number problem.

The same definition is used by
[[../wiki/theory/models_computation/source_elimination/L10059_short_block_survivors/_index|L10059 for p=9, q=8, S={0,7}]]
and
[[../wiki/theory/models_computation/source_elimination/L10060_long_block_survivors/_index|L10060 for p=2187, q=2048, S={0,221}]].
Each has an exact native positive-integer correspondence, while its whole
survivor exclusion remains open. Neither consumes an unexamined Z-number
bridge or asserts a converse to the general conjecture.

[[../wiki/research/models_computation/nonlinear_divisibility_reserves/inverse_history/root_reserves|The guarded-reserve construction also identifies its two added block exclusions with the cases (9,8,{0,6}) and (2187,2048,{0,1664}) of (1.1)]].
Its integer coordinate proofs use the same definition. The source's
termination question supplies none of the construction's stronger
quadratic stopping bounds; no additional source theorem is consumed.

The [[../wiki/theory/models_computation/L9570_negative_cycle_z_transfer/_index|negative-cycle transfer]]
gives self-contained conditional implications from positive shortcut
boundedness to absence of Z-numbers at bases $9/8$ and $2187/2048$.
It uses this source for the published problem and definition, not for a
stopping theorem. No implication to the original $3/2$ instance is claimed.

[[../wiki/theory/g2_divergence/L11548_nearest_integer_dictionary/_index|L11548 identifies its integer path, for $3\le q<p<2q$, with map (1.1) at $S=\{0,q-1\}$]],
so that an entire positive path is a non-terminating orbit of that map,
and the 4/3 problem is the case $p/q=4/3$. It compares its equivalence
with Proposition 3.1, which gives one direction only. The source is
cited for the problem; no source theorem is a premise.
