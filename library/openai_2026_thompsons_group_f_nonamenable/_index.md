---
name: openai_2026_thompsons_group_f_nonamenable
title: "OpenAI (2026): Thompson's group F is nonamenable"
desc: |
  OpenAI (2026), unrefereed release preprint: Theorem 1.1, Thompson's
  group F is not amenable, argued by a uniform positive lower bound on the
  relative S-boundary of every nonempty finite subset for one fixed finite
  S (Proposition 2.3), built from affine transport of separated dyadic
  interval pairs and a Benyamini-Sternfeld displacement map; no free
  subgroup is used. Claims checked, proof not verified. Context for L526's
  amenability leads; no claim consumes it.
tags: []
sources: []
license: Apache-2.0
created: 2026-10-06T23:54:31Z
updated: 2026-10-07T19:40:17Z
---

# OpenAI (2026): Thompson's group F is nonamenable

[[_index|..]]

[[openai_2026_thompsons_group_f_nonamenable/openai_2026_thompsons_group_f_nonamenable.pdf|openai_2026_thompsons_group_f_nonamenable.pdf]]: ...

[[openai_2026_thompsons_group_f_nonamenable/theorem_1_1|theorem_1_1]]: Theorem 1.1 (page 1): Thompson's group F, the increasing piecewise linear
homeomorphisms of [0, 1] with finitely many pieces, dyadic breakpoints
and slopes in 2^Z, is not amenable; argued through Proposition 2.3's
uniform positive lower bound on the relative S-boundary of every
nonempty finite subset for one fixed finite S, using no free subgroup.
Unrefereed 2026 release preprint; claims checked, proof not verified.

***

OpenAI, *Thompson's group F is nonamenable*, OpenAI Math Release preprint,
September 23, 2026. Released under the Apache License 2.0 at
<https://github.com/openai/math> (revision adc7f1241), folder
`preprints/Thompsons-group-F-is-nonamenable-September-23-2026`; the held PDF,
`paper.pdf` in the release, is retained as
[openai_2026_thompsons_group_f_nonamenable.pdf](openai_2026_thompsons_group_f_nonamenable.pdf),
and the release's TeX bundle sits beside it as the
`.tex/openai_2026_thompsons_group_f_nonamenable/` sidecar. The term was read in
the release's root LICENSE file (Apache License 2.0) on 2026-10-06; the PDF
prints no license notice; the PDF and the TeX bundle were copied on 2026-10-06
from the release at that revision.

```bibtex
@misc{OAI:Thompsons-group-F-is-nonamenable-September-23-2026,
  author = {{OpenAI}},
  title = {{Thompson's group $F$ is nonamenable}},
  howpublished = {OpenAI Math Release preprint
                  \href{https://github.com/openai/math/blob/main/preprints/Thompsons-group-F-is-nonamenable-September-23-2026/paper.pdf}{OAI:Thompsons-group-F-is-nonamenable-September-23-2026}},
  year = {2026}
}
```

**Read status: claims checked** for the definition of F and the Følner
implication (page 1), Theorem 1.1 (page 1), Lemma 1.2 (page 2), Lemma 2.2
(page 4), the coloring recursion and the parameter choice (displays
(2.4)–(2.5), page 4), Proposition 2.3 (page 5), the proof of Theorem 1.1
(page 7), Corollaries 3.1 and 3.2 (pages 7–8) and Proposition A.1 (page
8): each was compared clause by clause with the page images of pages 1–8,
which fix the labels and page numbers used here (the canonical conversion
beside the PDF, a reading aid, renumbers results consecutively). The
proof of Proposition 2.3 (pages 5–7) was read for its architecture and is
not verified. Not read: the proofs of Lemmas A.2 and A.3 and of
Proposition A.1 (pages 9–11) and the references (pages 12–13). No proof
is verified here, and the companion manuscripts' theorems that Section 3
applies were not checked.

## Contents

Thompson's group F is the group of increasing piecewise linear
homeomorphisms of [0, 1] with finitely many pieces, dyadic rational
breakpoints and slopes in 2^Z, taken as a discrete group with the
multiplication hg = h ∘ g (Section 1, page 1). Amenability is defined by a
positive normalized left-invariant mean on the bounded real functions, and
the paper uses only the forward implication of the Følner criterion: if G
is amenable then for every finite S ⊂ G and every ε > 0 some nonempty
finite A ⊂ G has |hA △ A| < ε|A| for all h in S (display (1.1), page 1).
[[openai_2026_thompsons_group_f_nonamenable/theorem_1_1|Theorem 1.1]]
(page 1): Thompson's group F is not amenable. The paper presents this as
confirming Geoghegan's 1979 conjecture as Cannon–Floyd–Parry record it,
and recalls two classical facts it does not use as inputs: F has no
nonabelian free subgroup (Brin–Squier 1985, Theorem 3.1, as cited;
uncarded here), and F is not elementary amenable.

The proof (Section 2, pages 3–7) violates the Følner criterion directly,
with no free subgroup and no ping-pong. Lemma 1.2 (page 2) supplies, on
the closed unit ball B of a real Hilbert space, a Lipschitz map f: B → B
and a δ > 0 with ||f(x) − x|| ≥ δ for all x in B (Benyamini–Sternfeld
1983; Appendix A, pages 8–11, constructs such a map on L²([0, 1]; R²) with
δ = 1/2, Proposition A.1, page 8). Lemma 2.2 (page 4) is the transport
fact: for pairs I < J and I' < J' of basic dyadic intervals with endpoints
in (0, 1), where I < J requires a positive gap, some h in F carries I onto
I' and J onto J' affinely. With a Lipschitz constant L for f and an
integer D ≥ 2 with D > 4L²/δ² (display (2.4), page 4), each basic dyadic
partition T receives a color p(T) in B by recursion on its number of
cells: f applied to the mean of the colors of the normalized restrictions
of T to D fixed separated internal intervals I_1 < ... < I_D, and 0 when
T does not respect every I_j (display (2.5), page 4). Proposition 2.3 (page 5):
for one finite set S ⊂ F of transports, fixed before any test set, every
nonempty finite A ⊂ F satisfies max over h in S of |hA △ A|/|A| at least
(δ²/L² − 4/D)/(4(1 − 1/D)), which is positive and independent of A. The
argument (pages 5–7) averages over A: exact covariance of normalized
restrictions under transport makes every averaged correlation of colors
of strictly separated intervals agree with one common value up to the
boundary defect η, the recursion identity X_{I_i} = f(z_i) with convexity
and the Lipschitz bound gives δ² ≤ L²(4/D + 4(1 − 1/D)η), and rearranging
bounds η below. The proof of Theorem 1.1 (page 7) sets this uniform bound
against display (1.1).

Section 3 (pages 7–8) records two consequences through companion release
manuscripts, neither used in the proof: Corollary 3.1 (page 7), for every
ε > 0 a representation of F on a separable complex Hilbert space with
norms at most 1 + ε that no bounded invertible operator makes unitary,
through the release's unitarizability manuscript (not held here); and
Corollary 3.2 (page 8), for every finite symmetric generating set
S ⊂ F \ {id} the simple undirected Cayley graph G_S has a bounded
connection operator at p_c, p_c < p_{2→2} ≤ p_u, almost surely infinitely
many infinite open clusters at every fixed p in (p_c, p_u), and, for
deterministic p_c < p_1 < p_2 < 1 depending on S, almost surely infinitely
many infinite open clusters simultaneously for every p in [p_1, p_2] in
the standard coupling by uniform edge labels, through Corollary 1.2 of
[[openai_2026_nonuniqueness_percolation_nonamenable_quasi_transitive_graphs/_index|the release's percolation manuscript]].
The paper claims nothing about Thompson's groups T or V or about any
group other than F. It is an unrefereed release preprint, and the
release's README warns that its unformalized results may have issues. The
release's Lean catalogue lists a comparator declaration for this paper
(`OAI.ThompsonNonamenability.thompson_F_nonamenable_composition` in
`OAI/GroupTheory/Thompson/Main.lean`, read in the release on
2026-10-06); no Lean was executed or audited here, and the read status
above does not rest on it.

## Bears on

**Bears on.** No claim consumes an amenability statement; this card is
literature context for L526's amenability leads, and it changes no
verdict, tier or lead state.
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/gt_tarski_side/_index|L526's gt_tarski_side lead, which asks whether Kohl's three-involution group G_T is amenable or paradoxical and names ping-pong over residue classes as its paradoxical-side certificate instrument]]
records two certificate facts conditional on Theorem 1.1: an
embedding of F into G_T would certify nonamenability, since amenability
passes to subgroups, and the proof is a certificate shape that needs no
free subgroup; its residue-class analogue is that lead's proposal and is
unchecked.
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/ambient_class_transposition_sandwich/_index|The ambient class-transposition sandwich, whose paradoxical pole CT_{2,3}(Z) was pinned by an F_2 inside CT_2(Z) = V]]
records that, since F ≤ T ≤ V is standard (Cannon–Floyd–Parry 1996,
uncarded; not a statement of this paper) and CT_2(Z) = V is
[[kohl_2017_collatz_groups/remark_1_4|Kohl's Remark 1.4]], that pole
contains, if Theorem 1.1 holds, a nonamenable subgroup with no nonabelian
free subgroup beside
[[bleak_salazar_diaz_2013_free_products_thompson_v/theorem_1_1|the F_2 of Bleak–Salazar-Díaz]].
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/odometer_full_group_boundary/_index|The odometer full-group boundary]]
is consistent with it: no nontrivial element of F is a piecewise
translation, so the claimed paradox sits on the expansion side of that
boundary.
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/tight_groupoid_localization/_index|The tight groupoid localization lead]]
cites the pseudogroup Følner/Tarski frame of
[[ceccherini_grigorchuk_delaharpe_1999_amenability/_index|Ceccherini-Silberstein–Grigorchuk–de la Harpe (1999)]],
whose held copy records F's amenability as unknown on its page 13 and
carries a dated note pointing here; Proposition 2.3 is the negation of a
Følner condition for one fixed finite set, the shape a verdict at
pseudogroup grade would take.
