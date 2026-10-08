---
name: openai_2026_quasi_isometric_recognition_virtually_polycyclic_groups
title: "OpenAI (2026): Quasi-isometric Recognition of Virtually Polycyclic Groups"
desc: |
  Theorem 1.1: a finitely generated group quasi-isometric to a finitely
  generated virtually polycyclic group is virtually polycyclic, resolving
  the Eskin-Fisher-Whyte lattice-recognition conjecture; Corollary 1.2
  restates it for lattices in simply connected solvable Lie groups, the
  ambient group allowed to change; Theorem 1.4 is the bounded-height
  estimate behind it. No Collatz content. Unrefereed release preprint;
  claims checked; Theorems 1.1 and 1.4 and Corollary 1.2 formally verified.
tags: []
sources: []
license: Apache-2.0
created: 2026-10-06T23:54:31Z
updated: 2026-10-07T19:39:13Z
---

# OpenAI (2026): Quasi-isometric Recognition of Virtually Polycyclic Groups

[[_index|..]]

[[openai_2026_quasi_isometric_recognition_virtually_polycyclic_groups/openai_2026_quasi_isometric_recognition_virtually_polycyclic_groups.pdf|openai_2026_quasi_isometric_recognition_virtually_polycyclic_groups.pdf]]: ...

***

OpenAI, *Quasi-isometric Recognition of Virtually Polycyclic Groups*, OpenAI
Math Release preprint, September 24, 2026. Released under the Apache License 2.0
at <https://github.com/openai/math> (revision adc7f1241), folder
`preprints/quasi-isometric-recognition-of-virtually-polycyclic-groups-September-24-2026`;
the held PDF, `paper.pdf` in the release, is retained as
[openai_2026_quasi_isometric_recognition_virtually_polycyclic_groups.pdf](openai_2026_quasi_isometric_recognition_virtually_polycyclic_groups.pdf),
and the release's TeX bundle sits beside it as the
`.tex/openai_2026_quasi_isometric_recognition_virtually_polycyclic_groups/`
sidecar. The term was read in the release's root LICENSE file (Apache License
2.0) on 2026-10-06; the PDF prints no license notice; the PDF and the TeX bundle
were copied from the release at that revision.

```bibtex
@misc{OAI:quasi-isometric-recognition-of-virtually-polycyclic-groups-September-24-2026,
  author = {{OpenAI}},
  title = {{Quasi-isometric Recognition of Virtually Polycyclic Groups}},
  howpublished = {OpenAI Math Release preprint
                  \href{https://github.com/openai/math/blob/main/preprints/quasi-isometric-recognition-of-virtually-polycyclic-groups-September-24-2026/paper.pdf}{OAI:quasi-isometric-recognition-of-virtually-polycyclic-groups-September-24-2026}},
  year = {2026}
}
```

**Read status: claims checked** for Theorem 1.1, Corollary 1.2,
Definition 1.3 and Theorem 1.4 (Section 1, pages 2–4; canonical lines
11–48), read clause by clause in the converter's reading copy, and for
Lemma 11.1 (page 65; line 1440) and Proposition 11.3 (page 67; line 1487).
Read as exposition, not verified: the outline in Section 1.3 (page 4;
lines 54–76) and Section 11 with its proofs, among them those of
Theorem 1.1 and Corollary 1.2 (pages 65–69; lines 1427–1534). Not read:
Sections 2–10 and the appendix on Lipschitz representatives (pages 6–64
and 70–71; lines 78–1426 and 1536–1553). The paper numbers its results by
section; the reading copy numbers them consecutively (Theorem 1, Corollary 2,
Definition 3, Theorem 4, Lemma 49, Proposition 51). The labels and statements
were read on the page images of the held PDF; locations give the
print's page and the reading copy's line. The paper's proofs are not checked
here; Theorems 1.1 and 1.4 and Corollary 1.2 are formally verified instead, as
recorded below.

## Contents

A release preprint, not refereed; the release's README warns that some
unformalized results could have issues. Everything below is
statement-grade: the statements were read, the proofs were not checked here,
the main results are formally verified as recorded below, and the paper mentions neither Collatz nor Conway's generalized maps
(checked by a text search of the canonical).

**Objects (Section 1, pages 2–4; canonical lines 11–13 and 37–44).** A group
is polycyclic when it has a finite subnormal series with cyclic factors, and
virtually polycyclic when a finite-index subgroup is polycyclic. A
(K, C)-quasi-isometry F : X → Y, with K ≥ 1 and C ≥ 0, distorts distances
by at most the factor K and the additive constant C in both directions and
has C-dense image; different finite generating sets give quasi-isometric
word metrics. For a connected simply connected real-triangulable Lie group
G (the adjoint representation of its Lie algebra has a simultaneous upper
triangular form over R), Definition 1.3 (pages 3–4; line 41) puts k equal to
the intersection of the kernels of the diagonal characters of that triangular
form, W = g/k, and calls the homomorphism π : G → (W, +) whose differential
is the quotient map the exponential height map.

**Results.** Theorem 1.1 (page 2; line 15): if P is a finitely generated
virtually polycyclic group and H is any finitely generated group
quasi-isometric to P, then H is virtually polycyclic; H carries no algebraic
hypothesis beyond finite generation (page 2; line 17). Corollary 1.2 (page 2;
line 21): a finitely generated group quasi-isometric to a lattice in a
connected simply connected solvable Lie group has a finite-index subgroup
that is a uniform lattice in some connected simply connected solvable Lie
group, where the ambient Lie group may change (page 3; line 23). The paper
presents Theorem 1.1 as the resolution of the lattice-recognition conjecture
of Eskin, Fisher and Whyte (their 2007 Conjecture 1.2 with its polycyclic
reformulation), after Gromov's polynomial-growth theorem for the virtually
nilpotent case and Shalom's infinite-abelianization theorem (page 3;
line 27). Theorem 1.4 (page 4; line 46, uniform bounded height): for G as
above and unimodular, with a fixed left invariant Riemannian metric and a
fixed norm on W, there is a finite subgroup A_G ≤ GL(W) such that for every
K ≥ 1 and C ≥ 0 there is a constant B = B(G, K, C) with the property that
every (K, C) self quasi-isometry F of G has some A_F ∈ A_G satisfying
‖π F(g) − π F(1) − A_F π(g)‖ ≤ B for all g ∈ G. The finite group depends on
G alone, the error bound also on the quasi-isometry constants; when W = 0
the statement is vacuous and G is nilpotent (page 4; line 48).

**Route (Sections 1.3 and 11, pages 4 and 65–69; lines 54–76 and
1427–1534).** Lemma 11.1 (page 65; line 1440) supplies, for H
quasi-isometric to P, a finite-index subgroup Γ ≤ P that is a uniform
lattice in a connected simply connected solvable Lie group S (Dekimpe's
realization theorem), a real-triangulable unimodular model G quasi-isometric
to S (Cornulier–Tessera), amenability of H by a metric Følner transfer, and
a finite classifying space with integral Poincaré duality for Γ.
Theorem 1.4, applied to the quasi-action transported from the left
translations of H, assigns each element a linear part in A_G; a finite-index
subgroup has trivial linear parts, amenability corrects the bounded defect
to a homomorphism into W, every finitely generated subgroup of its kernel
has polynomial growth and is virtually nilpotent by Gromov's theorem, and H
is elementary amenable (Proposition 11.3, page 67; line 1487). Li's coarse
invariance gives FP_∞ over Z, the elementary amenable finiteness theorem of
Kropholler, Martínez-Pérez and Nucinkis gives a finite-index subgroup of
type F, Li's duality transfer makes a solvable finite-index subgroup an
integral Poincaré duality group, and Bieri's theorem makes it polycyclic
(proof of Theorem 1.1, page 69; lines 1522–1530); the case W = 0 is handled
directly by Gromov's theorem (page 69; line 1524). Sections 2–10
(pages 6–64; lines 78–1426) carry the height argument: Cartan models,
weighted boxes and path packing, polynomial images and recurrent switches,
stationary height slopes, affine limits of chart profiles, agreement of
neighboring linear labels, offsets of neighboring sheets, uniform height
control, and the passage from a sublinear to a bounded height error through
quotient boundaries.

**What the paper does not claim.** It gives no description of the
quasi-isometries beyond the height bound of Theorem 1.4, and it prescribes
no ambient Lie group for the comparison group in Corollary 1.2 (pages 3
and 69; lines 23 and 1534). Its only use here is as a fence on machine
shapes, below.

**Formal verification.** Theorems 1.1 and 1.4 and Corollary 1.2 are formally
verified. This corpus's verification built
`OAI.PolycyclicRecognition.group_recognition`,
`OAI.PolycyclicRecognition.lattice_recognition` and
`OAI.PolycyclicRecognition.main_uniform_bounded_height` from the release's
Lean development at revision adc7f1241 with toolchain
`leanprover/lean4:v4.34.1` on 2026-10-08 and checked their axioms, which are
exactly `propext`, `Classical.choice` and `Quot.sound`; the release's
comparator challenge `lean/ComparatorChallenges/PolycyclicRecognition.lean`
pins the declarations, and their fingerprints were found identical to the
challenge. An audit of each Lean statement clause by clause against the paper
found that the first states Theorem 1.1 in full, with the stronger conclusion
that the second group has a finite-index subgroup isomorphic to a uniform
lattice in a connected, simply connected, solvable real Lie group; the second
states Corollary 1.2 in full, the ambient group allowed to change; and the
third states Theorem 1.4 in full, for any proper, left-invariant,
large-scale-geodesic metric compatible with the topology, a left-invariant
Riemannian metric being one.

## Bears on

**Bears on.** One consumer, at research standing:
[[../wiki/research/g2_divergence/carry_four_gap_reduction_l566/leads/efw_archimedean_seat_fence/_index|L566's archimedean-seat fence, which kills vertex-transitive purely 2-3-symbolic machine shapes through a different Eskin-Fisher-Whyte theorem (the Diestel-Leader graphs DL(m, n) with m ≠ n are quasi-isometric to no finitely generated group) and records this paper as a possible complementary clause for the archimedean side]];
its superseded sibling
[[../wiki/research/g2_divergence/carry_four_gap_reduction_l417/leads/efw_archimedean_seat_fence/_index|L417's copy of the fence]]
defers to the L566 copy and does not name this paper. The hook is
prospective, and the fence's own pending citation-grade check of the 2012
theorem is untouched by this paper. The complementary fact reads as
follows, in the corpus's words and not the paper's: the affine shadow
Z[1/6] ⋊ Z^2 that
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/ambient_class_transposition_sandwich/_index|L526's class-transposition sandwich lead]]
names as its amenable pole (named there, not consumed there) is finitely
generated but not virtually polycyclic, since no finite-index subgroup of
Z[1/6] is finitely generated while every subgroup of a polycyclic group is;
so under Theorem 1.1 it is quasi-isometric to no virtually polycyclic group,
and a group-like machine built on a lattice in a solvable Lie group cannot
model it. The step from a machine shape to a group-like model is the
fence's informal bridge and stays informal here. The compass
[[../wiki/research/g2_divergence/carry_four_gap_reduction_l566/leads/complexity_transfer_ledger/_index|L566's complexity-transfer ledger]]
carries the same fence as its exclusion row and names this card as the
row's archimedean-side source, as does its
[[../wiki/research/g2_divergence/carry_four_gap_reduction_l417/leads/complexity_transfer_ledger/_index|L417 short copy]].
No claim card consumes the paper, and no result page is extracted.
