---
name: library/kohl_2007_wildness_residue_class_wise_affine
title: "Kohl (2007): wildness of iteration of certain residue-class-wise affine mappings"
desc: |
  Stefan Kohl (2007), Adv. in Appl. Math. 39, 322–328: a
  residue-class-wise affine (rcwa) mapping of Z is tame when the moduli
  of its powers stay bounded and wild otherwise (Definitions 1.2–1.3); a
  surjective, non-injective rcwa mapping is wild (Theorem 2.9, page
  326), the Collatz mapping T with Mod(T^(k)) = 2^k the example, and
  Table 1 shows the other three combinations decide nothing; the
  wildness paper L141's tame_wild_dichotomy lead cites. Publisher's
  open-archive PDF held; unread.
tags: []
sources: []
created: 2026-09-22T11:41:29Z
updated: 2026-09-22T11:41:29Z
---

# Kohl (2007): wildness of iteration of certain residue-class-wise affine mappings

[[library/_index|..]]

[[library/kohl_2007_wildness_residue_class_wise_affine/kohl_2007_wildness_residue_class_wise_affine.pdf|kohl_2007_wildness_residue_class_wise_affine.pdf]]: ...

***

## Source and access

Stefan Kohl, *Wildness of iteration of certain residue-class-wise affine
mappings*, Advances in Applied Mathematics **39** (2007), no. 3,
322–328. DOI
[10.1016/j.aam.2006.08.003](https://doi.org/10.1016/j.aam.2006.08.003).
The running head reads "Advances in Applied Mathematics 39 (2007)
322–328"; the first page gives the author's affiliation as the Institut
für Geometrie und Topologie, Universität Stuttgart, records "Received
15 February 2006; accepted 3 August 2006; Available online 17 October
2006", and carries the classification "MSC: 11B99; 54H99" and the
keywords "3n + 1 Conjecture; Residue-class-wise affine mapping;
Wildness criterion; Furstenberg topology". The held file is the
publisher's PDF, fetched 2026-09-22 from
`https://www.sciencedirect.com/science/article/pii/S0196885806001230/pdf`
(the article's open-archive PDF link on ScienceDirect, whose per-request
query string is not recorded), served without charge. It has 7 PDF
pages carrying the printed pages 322–328, the publisher's typeset file
with a reliable text layer; the first page prints "© 2006 Elsevier Inc.
All rights reserved." and no license notice. Held as
[kohl_2007_wildness_residue_class_wise_affine.pdf](kohl_2007_wildness_residue_class_wise_affine.pdf):
154,048 bytes, SHA-256
`c5c2972c56de70897e7725a96fb42280b5bb8cc3990a0881bd45518ad6ed63f6`.

Kohl's later papers carded at
[[library/kohl_2010_residue_class_simple_group/_index|Kohl (2010)]] and
[[library/kohl_2017_collatz_groups/_index|Kohl (2017)]] are separate
sources on the residue-class-wise affine groups whose definitions this
paper shares; the paper's reference [6] is the author's 2005 Stuttgart
dissertation *Restklassenweise affine Gruppen*, not held, and its
reference [5] the GAP package RCWA.

## Digest and reading status

The abstract, the introduction (Section 1, pages 322–324), the section
headings and the statements named below were read in the text layer
when the file was filed, to identify the paper and locate its results;
nothing else was read. The abstract: a mapping f : Z → Z is called
residue-class-wise affine if there is a positive integer m such that f
is affine on residue classes (mod m), the smallest such m being the
modulus of f; the article shows that if f is surjective but not
injective then the set of moduli of its powers is not bounded, and
shows by examples that the three other combinations of
(non-)surjectivity and (non-)injectivity permit no conclusion on
whether that set is bounded. Section 1 states the 3n + 1 Conjecture
(1.1) for the mapping T : n ↦ n/2 (n even), (3n + 1)/2 (n odd), and
gives Definition 1.2 (page 323): f is residue-class-wise affine when
for some m its restriction to every residue class r(m) is
n ↦ (a_{r(m)} n + b_{r(m)})/c_{r(m)} with integer coefficients,
gcd(a, b, c) = 1 and c > 0; the smallest such m is the modulus Mod(f),
and the least common multiples of the a_{r(m)} and of the c_{r(m)} are
the multiplier Mult(f) and the divisor Div(f). Definition 1.3 (page
323): f is tame if {Mod(f^(k)) : k ∈ N} is bounded, and wild otherwise.
Example 1.4 (page 323): Mod(T) = 2, Mult(T) = 3, Div(T) = 2, T is
surjective and not injective, Mod(T^(k)) = 2^k, so T is wild; the
mapping T_1 : n ↦ n/2 (n even), (n + 1)/2 (n odd) is another
surjective, non-injective example. The introduction (page 324) refers
to Levy's criteria for injectivity and surjectivity, to the author's
dissertation [6] for further tameness criteria, to Venturini's 1992
study of iterates with periodic rational coefficients and to the RCWA
package. Section 2, "Surjective and non-injective means wild": the
Furstenberg topology on Z with the residue classes as a basis
(Definition 2.1, page 324); the natural density μ(r(m)) = 1/m extended
to open and closed sets (Definition 2.2); Lemma 2.3 on the density of
images of open sets under affine maps and rcwa mappings,
μ(f(S)) ≤ μ(S) · Div(f); the image density μ_img(f) (Definition 2.4,
page 325) with 1/Mult(f) ≤ μ_img(f) ≤ Div(f) and
Mod(f) · Mult(f) · μ_img(f) ∈ N_0 (Lemma 2.5); Lemma 2.6 (injective
gives μ_img ≤ 1, surjective μ_img ≥ 1, bijective μ_img = 1); Lemmas
2.7–2.8 (pages 325–326) on non-injective mappings and the growth of
μ_img under composition; and Theorem 2.9 (page 326): if a
residue-class-wise affine mapping f is surjective but not injective,
then f is wild, proved by contradiction from the image density. Table
1 (page 327) gives, for the combinations not injective and not
surjective, injective and not surjective, and bijective, a tame and a
wild example each (the bijective wild example is Collatz's original
permutation 2n/3, (4n − 1)/3, (4n + 1)/3 on the classes mod 3), and
records that a tame not-injective, surjective mapping does not exist
by Theorem 2.9; the references (pages 327–328) include Furstenberg,
Keller, Lagarias (1985 and the annotated bibliography), Levy,
Venturini and Wirsching's 1996 Habilitationsschrift. These statements
were located and read at statement level, not checked clause by clause
against any consumer; no result page is extracted, and no proof was
read.

**Hooks.**
[[research/models_computation/threshold_boundary_resolved_l141/leads/tame_wild_dichotomy/_index|L141's tame_wild_dichotomy lead]]
cites the paper by DOI as the published tame/wild dichotomy for
residue-class-wise affine mappings and reads it as proving wildness
for classes of Collatz-like rcwa mappings, tier-0 context read from
outside the tree; its upgrade condition asks for the exact statements
of the wildness theorems to be verified against the held copy, a check
not made here (the criterion is Theorem 2.9, page 326, and the examples
Table 1, page 327). On the computation shelf the paper sits beside
[[library/kohl_2010_residue_class_simple_group/_index|Kohl (2010)]] and
[[library/kohl_2017_collatz_groups/_index|Kohl (2017)]]. Prospective:
no page consumes any statement of this paper.

**Read status: unread.** The abstract, the introduction and the section
and theorem headings were read to identify the file and locate its
results; no statement was checked clause by clause, no proof was read,
and this card extracts no result.
