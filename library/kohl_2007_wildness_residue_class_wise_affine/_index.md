---
name: kohl_2007_wildness_residue_class_wise_affine
title: "Kohl (2007): wildness of iteration of certain residue-class-wise affine mappings"
desc: |
  Stefan Kohl (2007), Adv. in Appl. Math. 39, 322–328: a
  residue-class-wise affine (rcwa) mapping of Z is tame when the moduli
  of its powers stay bounded, wild otherwise (Definitions 1.2–1.3); a
  surjective, non-injective rcwa mapping is wild (Theorem 2.9, page
  326), the Collatz mapping T with Mod(T^(k)) = 2^k the example, and
  Table 1's examples show the other three combinations decide nothing;
  the paper L141's tame_wild_dichotomy lead cites. Publisher's PDF held;
  claims checked, no proof checked.
tags: []
sources: []
license: reserved
created: 2026-09-22T11:41:29Z
updated: 2026-10-07T19:33:04Z
---

# Kohl (2007): wildness of iteration of certain residue-class-wise affine mappings

[[_index|..]]

[[kohl_2007_wildness_residue_class_wise_affine/kohl_2007_wildness_residue_class_wise_affine.pdf|kohl_2007_wildness_residue_class_wise_affine.pdf]]: ...

***

## Source and access

Stefan Kohl, *Wildness of iteration of certain residue-class-wise affine
mappings*, Advances in Applied Mathematics **39** (2007), no. 3,
322–328. DOI
[10.1016/j.aam.2006.08.003](https://doi.org/10.1016/j.aam.2006.08.003).
The running head reads "Advances in Applied Mathematics 39 (2007)
322–328"; the first page gives the author's affiliation as the Institut
für Geometrie und Topologie, Universität Stuttgart, records "Received
15 February 2006; accepted 3 August 2006" and "Available online 17
October 2006", and carries the classification "MSC: 11B99; 54H99" and the
keywords "3n + 1 Conjecture; Residue-class-wise affine mapping;
Wildness criterion; Furstenberg topology". The held file is the
publisher's PDF, fetched 2026-09-22 from
`https://www.sciencedirect.com/science/article/pii/S0196885806001230/pdf`
(the article's open-archive PDF link on ScienceDirect, whose per-request
query string is not recorded). It has 7 PDF
pages carrying the printed pages 322–328, the publisher's typeset file
with a reliable text layer; the first page prints "© 2006 Elsevier Inc.
All rights reserved." and no license notice. Held as
[kohl_2007_wildness_residue_class_wise_affine.pdf](kohl_2007_wildness_residue_class_wise_affine.pdf):
154,048 bytes.

Kohl's later papers carded at
[[kohl_2010_residue_class_simple_group/_index|Kohl (2010)]] and
[[kohl_2017_collatz_groups/_index|Kohl (2017)]] are separate
sources on the residue-class-wise affine groups whose definitions this
paper shares; the paper's reference [6] is the author's 2005 Stuttgart
dissertation *Restklassenweise affine Gruppen*, not held, and its
reference [5] the GAP package RCWA.

## Digest and reading status

The paper is a seven-page note; its printed pages 322–328 are the file's
pages 1–7 (file page = printed page − 321). Its object is a mapping f of
Z into Z that is affine on every residue class of one fixed modulus.
Definition 1.2 (printed page 323, file page 2) makes this precise: on
the class r(m) = {r + km : k ∈ Z} the mapping acts as n ↦ (a n + b)/c
with integers a, b, c depending on the class, normalized by c > 0 and
gcd(a, b, c) = 1; the least m that works is the modulus Mod(f); the
least common multiple of the a's is the multiplier Mult(f) and that of
the c's the divisor Div(f). Constant partial mappings (a = 0) are
admitted. Definition 1.3 (page 323): f is tame when the moduli of all
its positive powers f^(k), k ∈ N, form a bounded set, and wild when they
do not. The definition presupposes that a power of an rcwa mapping is
again rcwa; the paper states no lemma to that effect and points to the
author's dissertation [6] for the background. The domain is all of Z,
never N alone; N is the positive integers and N_0 admits 0; the notation
n ∈ 0(2) means n even; T^(k) is the k-th iterate. Conjecture 1.1
(pages 322–323) states the 3n + 1 problem for the shortcut mapping T
(halve an even n, send an odd n to (3n + 1)/2), so the Collatz mapping
of this paper is the corpus's T. Example 1.4 (page 323): Mod(T) = 2,
Mult(T) = 3, Div(T) = 2; T is surjective and not injective, an n ≡ 2
(mod 3) having the two preimages 2n and (2n − 1)/3; the modulus of T^(k)
is 2^k for every k ∈ N, so T is wild. The example adds T_1 (halve an
even n, send an odd n to (n + 1)/2), surjective, not injective, with
Mod(T_1) = Div(T_1) = 2 and Mult(T_1) = 1. The rest of the introduction
(page 324) records that injectivity and surjectivity of an rcwa mapping
are easy to compute: Levy [9] is cited for necessary and sufficient
conditions, and the paper's own remark reduces the tests to how affine
maps carry residue classes, whether finitely many classes cover Z and
whether two classes meet (Chinese remainder theorem). It records that
the dissertation [6] derives further tame/wild criteria and points to
Venturini [11] and to the GAP package RCWA [5]; the paper itself
supplies no tameness criterion.

The single theorem is Theorem 2.9 (printed page 326, file page 5): every
residue-class-wise affine mapping of Z that is surjective and not
injective is wild. Its hypothesis is exactly those two properties;
nothing is assumed about the multiplier, the divisor, or the presence of
constant partial mappings, and no resemblance to T enters. The proof
(pages 326–327) assumes tameness, takes the least common multiple m of
the power moduli and argues by contradiction in two cases: when f has a
constant partial mapping, surjectivity gives infinitely many pairwise
distinct residue classes mod m on each of which some power is constant,
against the finitely many classes mod m; when it has none, the argument
runs through the image density of Section 2 (Lemmas 2.3, 2.5 and 2.8).
Neither case was checked here. Section 2, headed "Surjective and
non-injective means wild" (page 324), builds the apparatus: the
Furstenberg topology on Z with the residue classes as a basis
(Definition 2.1, page 324); a natural density with μ(r(m)) = 1/m,
extended by complements and inclusion–exclusion (Definition 2.2, page
324); Lemma 2.3 (page 324): an affine map n ↦ (an + b)/c carrying an
open set S into Z multiplies its density by |c/a|, and an rcwa mapping f
multiplies it by at most Div(f); the image density μ_img(f) (Definition
2.4, page 325), the sum over the classes mod Mod(f) of the densities of
their images; Lemma 2.5 (page 325): for Mult(f) ≠ 0, the product of
Mod(f), Mult(f) and μ_img(f) is a non-negative integer, and μ_img(f)
lies between 1/Mult(f) and Div(f); Lemma 2.6 (page 325): injective
forces μ_img(f) ≤ 1, surjective μ_img(f) ≥ 1, bijective μ_img(f) = 1,
with equality in the first two, for a mapping without constant pieces,
exactly in the bijective case; Lemma 2.7 (page 325): a non-injective
rcwa mapping with no constant piece sends two disjoint residue classes
onto one and the same residue class; Lemma 2.8 (page 326): for
surjective f and g without constant pieces, f not injective, the image
density of the product f · g exceeds that of g. The product f · g is f
followed by g, as the inequality in the proof of Lemma 2.8 reads it.

Table 1 (printed page 327, file page 6) crosses the four combinations of
(non-)injectivity and (non-)surjectivity with tame and wild and places a
mapping in seven of the eight cells: not injective and not surjective,
tame n ↦ 2n on 0(2), 2n + 2 on 1(2), wild n ↦ 3n/2 on 0(2), 2n + 2 on
1(2); injective and not surjective, tame n ↦ 2n, wild n ↦ 3n/2 on 0(2),
3n + 2 on 1(2); not injective and surjective, no tame example (the cell
records that none exists by Theorem 2.9), wild the Collatz mapping T;
bijective, tame n ↦ n + 1, wild the permutation n ↦ 2n/3 on 0(3),
(4n − 1)/3 on 1(3), (4n + 1)/3 on 2(3), which the print names only by
the references Keller [3], Lagarias [7] and Wirsching [12] and the
corpus identifies as Collatz's original permutation. The six examples
outside the theorem's row are classified in the print without proof; T's
wildness follows from Theorem 2.9 once Example 1.4 shows T surjective
and not injective; the example also asserts it directly through the
unproved Mod(T^(k)) = 2^k. The closing sentence (page 327) and the
abstract (page 322) draw the conclusion that the three other
combinations "do not permit a conclusion" (page 322) on boundedness of
the power moduli: the table is a table of examples, not a second
theorem. The references (pages 327–328) include Furstenberg, Keller,
Lagarias (1985 and the annotated bibliography), Levy, Venturini and
Wirsching's 1996 Habilitationsschrift.

**Hooks.**
[[../wiki/research/models_computation/threshold_boundary_resolved_l141/leads/tame_wild_dichotomy/_index|L141's
tame_wild_dichotomy lead]] and the shelf line on
[[collatz_computation|the computation shelf]] are the paper's
two consumers. The lead reads it as tier-0 context from outside the tree
and transcribes the object (affine on each residue class of some fixed
modulus), the dichotomy (tame when the power moduli stay bounded, wild
otherwise) and the locations Theorem 2.9, page 326, and Table 1, page
327; all three agree with the print. Three points of the lead's reading
are recorded here as facts about two records. (1) The lead says the
paper proves wildness for every surjective, non-injective rcwa mapping,
the Collatz mapping among them; Theorem 2.9's hypothesis is
surjectivity plus non-injectivity alone, the phrase "similar to T" being
the introduction's motivation (page 323) and no part of the theorem, so
the print covers every such mapping whether or not it resembles T. (2)
The lead's upgrade condition names the wildness theorem (Theorem 2.9,
page 326) and the table of examples (Table 1, page 327); the print has
one theorem, and Table 1 is a table of examples whose classifications it
states without proof. (3) The
lead states that powers of an rcwa mapping are again rcwa; the print
presupposes this in Definition 1.3 and neither states nor proves it. One
clarification: the tameness criteria the lead attributes to the
surrounding RCWA theory are not in this paper, which supplies none and
defers to the dissertation [6] (page 324). The lead's phrase "grow
without bound" for wild is the abstract's "the set of moduli of its
powers is not bounded" (page 322) read loosely, no monotone growth being
asserted. The lead's release intake note cites the card a second time,
for a wildness remark it derives from a characterization of tameness of a
bijection (a finite partition of Z into residue classes that it permutes)
which, as the note says, this card does not pin: the paper states no such
characterization. The shelf line restates Definition 1.3, Theorem 2.9 and
Table 1 in agreement with the print. The lead and the shelf line carry
this card's read status. The
[[kohl_2010_residue_class_simple_group/_index|Kohl (2010)]] card
names the paper bibliographically and consumes no statement of it; no
other library card cites it. No theory claim cites the paper; no result
page is extracted.

**Read status: claims checked.** Conjecture 1.1 (pages 322–323),
Definitions 1.2–1.3 and Example 1.4 (page 323), Theorem 2.9 (page 326)
and Table 1 (page 327), the statements the lead and the shelf line
consume, were read clause by clause on the page images of file pages 1,
2, 5 and 6 and compared with both consumers as recorded above;
Definitions 2.1–2.2 and 2.4 and Lemmas 2.3 and 2.5–2.8 (pages 324–326)
were read clause by clause on the page images of file pages 3–5 as the
frame of Theorem 2.9 and are consumed by no page; the references were
read in the text layer (page 328 only there). No proof is checked: the
proofs of Lemmas 2.3 and 2.6–2.8 and of Theorem 2.9, and the six
unproved Table 1 classifications and Example 1.4's Mod(T^(k)) = 2^k,
stand as the author states them. Nothing of the seven pages remains
unread.
