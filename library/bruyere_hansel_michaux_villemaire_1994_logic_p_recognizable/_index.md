---
name: bruyere_hansel_michaux_villemaire_1994_logic_p_recognizable
title: "Bruyère–Hansel–Michaux–Villemaire (1994): Logic and p-recognizable sets of integers"
desc: |
  A survey, with proofs, of the sets of integers whose base-p expansions a
  finite automaton recognizes: Theorem 6.1 (page 207), a subset of N^m is
  p-recognizable iff it is first-order definable in ⟨N, +, V_p⟩, Corollary
  6.2's decidability of that theory, and Cobham–Semenov by Muchnik's proof.
  L274's decidability step consumes Theorem 6.1 at p = 2 and Corollary 6.2.
  EMIS edition read; claims checked, proofs not verified.
tags: []
sources: []
license: reserved
created: 2026-10-19T00:03:16Z
updated: 2026-10-26T14:40:13Z
---

# Bruyère–Hansel–Michaux–Villemaire (1994): Logic and p-recognizable sets of integers

[[_index|..]]

***

## Source and access

Véronique Bruyère, Georges Hansel, Christian Michaux and Roger Villemaire,
*Logic and p-recognizable sets of integers*, Bulletin of the Belgian
Mathematical Society – Simon Stevin **1** (1994), no. 2, 191–238. DOI
[10.36045/bbms/1103408547](https://doi.org/10.36045/bbms/1103408547). The
issue number and the DOI come from the Crossref record; the print gives
neither, its first page carrying the footer "Bull. Belg. Math. Soc. 1 (1994),
191–238", the line "Received by the editors November 1993, revised February
1994" and "Communicated by M. Boffa".

The file read is the journal's electronic edition in the Bulletin's directory
of EMIS, the European Mathematical Society's Electronic Library of
Mathematics, fetched from
`https://emis.dsd.sztaki.hu/journals/BBMS/Bulletin/bul942/BRU.PDF`. It has 48
PDF pages, the printed pages 191–238 typeset from TeX with a text layer and
with the figures embedded as images; it is not a scan, and it carries no cover
sheet and no download stamp.

The file prints no copyright or license notice. The publisher's page for the
Bulletin (https://bms.ulb.ac.be/bulletin, read 2026-10-19) says that the full
texts of issues older than five years are available through Project Euclid
and that putting the papers online there does not "entail a transfer of
copyright"; it names no license. EMIS's copyright page
(https://emis.dsd.sztaki.hu/copyright.html, read 2026-10-18) says that "the
copyright and intellectual property for the material of the Electronic Library
of the EMS (ELibEMS) lies with the respective publishers and/or authors" and
that "Permission to reproduce may be required." The DOI resolves to Project
Euclid's article page, which refused automated reads on 2026-10-19. No open
license is on record, and the term is `reserved`.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

Printed pages 191–238 are file pages 1–48 (file page n is printed page
190 + n); every page number below is a printed page. The paper is a survey,
grown from lectures the authors gave in 1992–93 (page 192), of the sets of
integers and of tuples of integers whose base-p expansions a finite automaton
recognizes. It is centred on Cobham's theorem and Semenov's extension of it to
N^m, and it proves several of the results it surveys.

Sections 2–3 (pages 193–197) recall automata, recognizable and rational sets,
first-order structures, definability and decidable theories; page 195 notes
that every natural number, the order and multiplication by a constant are
definable in ⟨N, +⟩. Section 4 (pages 197–204) treats subsets of N. Page 199
defines V_p(x) as the greatest power of p dividing x for x ≠ 0 and sets
V_p(0) = 1. A sequence s: N → A is p-definable when each set s^{-1}(a) is
defined by a first-order formula of ⟨N, +, V_p⟩, and p-recognizable when a
p-automaton, a complete deterministic finite automaton with output reading
the base-p expansion, computes it; reading from the most significant digit is
the paper's convention, a choice it calls arbitrary (page 199). Page 198
defines the powers of 2 by the formula V_2(x) = x. Theorem 4.1 (page 200)
states the equivalence of generation by p-substitution, p-recognizability,
p-definability and, for prime p, p-algebraicity. The bibliographic notes
(pages 201–203) credit the first proof of the equivalence of recognizability
and definability to Büchi (1960), record McNaughton's 1963 observation that
Büchi's form with the predicate "x is a power of 2" was not correctly proved,
and credit the form with V_p, suggested by Boffa, to Bruyère's 1985 memoir,
with later proofs by Michaux and Point (1986) and by Villemaire (1992);
Semenov's theorem that V_2 is not definable in ⟨N, +, P_2⟩ (page 202) shows
that the power-of-2 predicate alone gives a weaker structure.

Section 5 (pages 204–207) extends the four modes to N^m. A p-automaton for
m-tuples reads words over the alphabet {0, …, p − 1}^m whose components have
equal length, the shorter expansions padded with leading zeros (page 205 for
m = 2, Section 5.2 on page 207 in general), and Theorem 5.1 (page 207) is the
m-dimensional equivalence. Section 6 (pages 207–212) proves the equivalence of
recognizability and definability. Theorem 6.1 (page 207): for m ≥ 1, p ≥ 2 and
M ⊆ N^m, M is p-recognizable if and only if M is p-definable. The proof (pages
207–210) builds an automaton for each formula by induction on formulas, the
automata reading right to left, with the base automata for equality, addition
and V_2 drawn in Figures 8.1–8.2, and conversely writes the run of an automaton
as a formula through the digit relations ∈_{j,p} and the leading power λ_p.
Corollary 6.2 (page 211): Th(⟨N, +⟩) and Th(⟨N, +, V_p⟩) are decidable, the
proof deciding a sentence by the emptiness of the set its matrix defines.
Corollary 6.3 (page 211): the set of squares is not p-recognizable for any
p ≥ 2. Corollary 6.4 (page 212): an operation definable in ⟨N, +, V_p⟩ maps
p-recognizable sets to p-recognizable sets. Section 7 (pages 212–221) studies
the dependence on the base, with the characterizations of the sets definable
in ⟨N, +⟩ (Theorems 7.3 and 7.4, pages 214–216) and the theorem of
Cobham–Semenov (Theorem 7.7, page 218): a sequence on N^m that is recognizable
in two multiplicatively independent bases is definable in ⟨N, +⟩. Section 8
(pages 221–230) gives Muchnik's definability criterion (Theorem 8.1, page 221)
and his proof of Cobham–Semenov (Theorem 8.3, page 224); Section 9 (pages
230–232) surveys related work, and the references and an index fill pages
233–238.

**Consumers.**
[[../wiki/theory/models_computation/L274_per_r_buchi_definability/_index|L274's
per-r Büchi definability claim]] and
[[../wiki/theory/models_computation/L274_per_r_buchi_definability/_proof|its
proof (Section 3)]] define the realized register set Real_r^c ⊆ N^2 by an
existential formula of ⟨N, +, V_2⟩ and conclude, by "the
Buchi-Bruyere-Hansel-Michaux-Villemaire theorem", that every FO(N, +,
V_2)-definable relation is 2-automatic, recognized by a synchronized
two-track lsd-first automaton, and that every per-class floor question is
decidable. The consumption is current, not prospective: the claim's
decidability conclusion rests on Theorem 6.1 and Corollary 6.2. Its
statements against the print, clause by clause. The formula is a first-order
formula of ⟨N, +, V_2⟩: its constants, coefficients, order and fixed-modulus
congruences are definable in ⟨N, +⟩ (pages 195–196), and its atom
pow2(y) := V_2(y) = y is page 198's formula for the powers of 2, with
V_2(0) = 1 (page 199) keeping 0 out. "2-automatic" is the print's
2-recognizable, which Theorem 6.1 gives at m = 2 and p = 2. The print's
automata for pairs read equal-length padded words in step (page 205), which is
the synchronized two-track form, and the least-significant-digit-first
direction is the one the proof of Theorem 6.1 builds (page 208), the print's
other convention being a choice it calls arbitrary (page 199), with the
equivalence of the two reading directions recalled on page 193. For
decidability L274 cites the emptiness test for regular relations; with r, t
and B fixed, each per-class floor question is a sentence of ⟨N, +, V_2⟩,
which Corollary 6.2 (page 211) decides by the same emptiness test. The name
L274 gives the theorem fits the history the print records on page 202, Büchi's
statement corrected with V_p by Bruyère, and the print's own proof is that of
Section 6.

The
[[../wiki/research/models_computation/automatic_order_exploration/_index|automatic-order exploration]]
uses the same theorem for binary relations on positive integers and for
finite-automaton checks of strictness, transitivity, and edge inclusion.
These are definability tools, not an assertion of well-foundedness or of
the existence of an order orienting Collatz. Section 9, page 230,
distinguishes recognizability in the free monoid of paired letters from
recognizability in the product of free monoids; only the latter has the
stated finite-union-of-products restriction. The exploration's
[[../wiki/theory/models_computation/L5450_finite_rectangle_height/_index|L5450]]
re-derives that restriction and its bounded-height consequence directly,
and numerical order separates it from the synchronous class.

**Read status: claims checked.** The definitions of V_p, of p-definable and of
p-recognizable sets and sequences (pages 199, 205 and 207), the formula for the
powers of 2 (page 198), Theorems 4.1 (page 200), 5.1 and 6.1 (page 207) and
Corollary 6.2 (page 211) were read clause by clause on the page images of the
file, which were read for printed pages 191–200 and 205–212; the bibliographic
notes (pages 201–203) were read in the text layer. The proofs of Theorem 6.1
(pages 207–210) and of Corollary 6.2 were read as exposition and are not
verified. Sections 7–8 were not read beyond the statements of Theorems 7.3,
7.4, 7.7, 8.1 and 8.3 in the text layer. Section 9's paragraph distinguishing
the two monoids on page 230 was checked against the page image,
with the tuple convention and Theorem 6.1 on pages 205 and 207;
the remaining Section 9 material is not covered by that reading. This card
extracts no result page.
