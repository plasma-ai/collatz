---
name: openai_2026_thompsons_group_f_nonamenable/theorem_1_1
title: "Theorem 1.1: Thompson's group F is not amenable"
desc: |
  Theorem 1.1 (page 1): Thompson's group F, the increasing piecewise linear
  homeomorphisms of [0, 1] with finitely many pieces, dyadic breakpoints
  and slopes in 2^Z, is not amenable; argued through Proposition 2.3's
  uniform positive lower bound on the relative S-boundary of every
  nonempty finite subset for one fixed finite S, using no free subgroup.
  Unrefereed 2026 release preprint; claims checked, proof not verified.
tags: []
sources: []
created: 2026-10-06T00:00:00Z
updated: 2026-10-07T19:40:17Z
---

# Theorem 1.1: Thompson's group F is not amenable

[[openai_2026_thompsons_group_f_nonamenable/_index|Source digest]]

***

## Conventions and statement

Thompson's group F is the group of increasing piecewise linear
homeomorphisms g of [0, 1] with finitely many linear pieces, breakpoints
at dyadic rationals and every slope a power of two, with the product
hg = h ∘ g, regarded as a discrete group (Section 1, page 1). A discrete
group G is amenable when there is a linear functional M on the bounded
real functions on G with M(1) = 1, M(φ) ≥ 0 for φ ≥ 0, and
M(g ↦ φ(hg)) = M(φ) for every h in G. The paper uses the Følner criterion
in one direction only: if G is amenable, then for every finite S ⊂ G and
every ε > 0 there is a nonempty finite A ⊂ G with |hA △ A| < ε|A| for
every h in S (display (1.1), page 1).

Theorem 1.1 (page 1): Thompson's group F is not amenable.

The quantitative form is Proposition 2.3 (page 5). Fix a real Hilbert
space with closed unit ball B, a Lipschitz map f: B → B with constant L
and a δ > 0 with ||f(x) − x|| ≥ δ on B (such a map exists by Lemma 1.2,
page 2, after Benyamini–Sternfeld; Proposition A.1, page 8, gives one with
δ = 1/2), and an integer D ≥ 2 with D > 4L²/δ² (display (2.4), page 4).
Fix D basic dyadic intervals I_1 < ... < I_D with endpoints in (0, 1) and
positive gaps, and for every ordered separated pair (I, J) among the I_i
and the images I_i · I_j of the I_j inside the I_i, fix an element
h_{I,J} of F carrying I onto I_1 and J onto I_2 affinely (Lemma 2.2, page
4); S is the finite set of these elements. Then for every nonempty finite
A ⊂ F, the maximum over h in S of |hA △ A|/|A| is at least
(δ²/L² − 4/D)/(4(1 − 1/D)), a positive number that does not depend on A.
Theorem 1.1 follows because display (1.1) with this S and an ε below that
number has no solution A (proof of Theorem 1.1, page 7).

The hypotheses to carry: S is a fixed finite set of transports of
separated dyadic interval pairs, chosen before A; only the common dyadic
partition level, chosen fine enough for A ∪ SA, depends on A (Lemma 2.1,
page 3). The argument uses finite dyadic partitions and scalar
correlations of Hilbert-valued colors and nowhere a free subgroup; F has
no nonabelian free subgroup (Brin–Squier 1985, Theorem 3.1, as the paper cites;
uncarded here).

## Proof and role

**Read status: claims checked; proof not verified.** Theorem 1.1, the
definitions and display (1.1) (page 1), Lemma 1.2 (page 2), Lemma 2.1
(page 3), Lemma 2.2 and displays (2.4)–(2.5) (page 4), Proposition 2.3
(page 5), the proof of Theorem 1.1 (page 7) and Proposition A.1 (page 8)
were compared clause by clause with the page images, which fix the labels
and page numbers used here; the canonical conversion beside the PDF, a
reading aid, numbers them Theorem 1, Lemma 2, Lemma 3, Lemma 4,
Proposition 5, the proof of Theorem 1 and Proposition 8 (its lines 21, 35,
67, 75, 131, 205 and 229).
The proof of Proposition 2.3 (Section 2.3, pages 5–7: the correlation
comparison through exact covariance, the variance estimate and the
averaged displacement bound) was read for its structure and is not
verified; the construction of the displacement map in Appendix A (pages
8–11) was not read beyond the statement of Proposition A.1. The source is
an unrefereed release preprint dated September 23, 2026.

The result the corpus records is the bare conclusion and the shape of its
certificate. Its consumer is
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/gt_tarski_side/_index|L526's gt_tarski_side lead, which asks on which side of the Tarski line Kohl's three-involution group G_T sits]],
as context at the claims-checked grade: if Theorem 1.1 holds, an
embedding of F into G_T certifies that G_T is not amenable, because
amenability passes to subgroups, and a paradoxical-side certificate for
G_T need not be a free subgroup. Neither fact locates G_T. The transport
input of the proof -- F moves any separated pair of internal basic dyadic
intervals affinely onto any other such pair -- has no stated analogue for
the generators a, b, c of G_T, whose class transpositions need not carry
pairs of residue classes onto arbitrary pairs; the residue-class analogue
is that lead's proposal and is unchecked. The
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/ambient_class_transposition_sandwich/_index|ambient class-transposition sandwich]]
reads the theorem through F ≤ T ≤ V = CT_2(Z) ≤ CT_{2,3}(Z) (the first two
inclusions standard and uncarded, the identification
[[kohl_2017_collatz_groups/remark_1_4|Kohl's Remark 1.4]]); that chain is
the sandwich's, not this paper's. No claim consumes this page.
