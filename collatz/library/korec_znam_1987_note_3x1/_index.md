---
name: library/korec_znam_1987_note_3x1
title: "Korec–Znám (1987): sufficient residue classes"
desc: |
  Korec–Znám (1987): for an odd prime p with 2 a primitive root modulo p^2,
  every residue class a mod p^n with p not dividing a and n >= 1 is a
  sufficient set (every orbit meets an orbit from the class), of density
  p^{-n}; the closing remark announces 1 mod 4 and a density-zero set
  without proof. JSTOR's PDF held, claims checked; Chamberland's "a a
  primitive root" and Lagarias's "modulo p" differ from the print.
tags: []
sources: []
license: unstated
created: 2026-09-09T14:08:18Z
updated: 2026-09-22T21:30:44Z
---

# Korec–Znám (1987): sufficient residue classes

[[library/_index|..]]

[[library/korec_znam_1987_note_3x1/korec_znam_1987_note_3x1.pdf|korec_znam_1987_note_3x1.pdf]]: ...

***

## Source and access

Ivan Korec and Štefan Znám, *A Note on the 3x + 1 Problem*, The American
Mathematical Monthly **94** (1987), no. 8, 771–772. DOI:
[10.1080/00029890.1987.12000716](https://doi.org/10.1080/00029890.1987.12000716);
JSTOR stable id 2323419. The print's byline is "I. Korec and Š. Znám" with
the affiliation MFF University of Komensky, Bratislava (page 771); the
running heads print the year and the page numbers, and page 772's the
authors' names. JSTOR's cover sheet dates the issue October 1987; the DOI
is printed nowhere in the file.

The held file is JSTOR's download, fetched 2026-09-22 from
`https://www.jstor.org/stable/2323419` (the paper is not open access; the
cover sheet prints JSTOR's terms notice, and this card claims no
redistribution right). It has 3 PDF pages: JSTOR's cover sheet (the
citation, the publisher line "Taylor & Francis on behalf of the
Mathematical Association of America", the stable URL, the access date and
the terms notice), then the printed pages 771–772 as bilevel 600 dpi scans
with an OCR text layer that garbles the relation sign, the divisibility
signs and the displays, so the note was read on the page images; every
page carries JSTOR's download footer with the access date and the terms
URL. Page 771 opens with the end of the preceding note (a Corollary on
primes in a residue class and six references) and, below a rule, this
note's title, byline and definitions; page 772 carries the Theorem, its
proof, the Remark and the two references. Held as
[korec_znam_1987_note_3x1.pdf](korec_znam_1987_note_3x1.pdf): 277,149
bytes, SHA-256
`70abade3dddfd99522687ccee646fa800e88a0a7d90619d2a2f39de9bbfcf73e`. The
article pages print no notice (the cover sheet's terms are JSTOR's platform
terms), the Crossref record carries no license field, and the publisher's
page could not be read on 2026-10-02 (DOI 10.1080/00029890.1987.12000716);
the term is unstated.

## Digest and reading status

The note works on the positive integers N⁺ with the map f(x) = 3x + 1 for
odd x and f(x) = x/2 for even x, the unshortened Collatz map (no halving
folded into the odd step), and states the conjecture as: every positive
integer x has an iterate f^i(x) = 1. For sets X, Y of positive integers it
writes X < Y when every x in X has an iterate equal to an iterate of some
y in Y (page 771); N⁺ < Y is what this corpus, after Monks, calls Y a
sufficient set, and the conjecture reads N⁺ < {1}. The class a (mod m) is
the set of positive integers congruent to a modulo m.

The Theorem (page 772): for an odd prime p such that 2 is a primitive root
modulo p², and for every positive integer a not divisible by p and every
positive integer n, N⁺ < a (mod pⁿ). The hypothesis is printed as "Let p
be an odd prime such that 2 is a primitive root modulo p²" (page 772): the
condition constrains 2, not a, and a is only required to be prime to p.
The page adds that checking the conjecture on such a class settles it for
all positive integers, that the class has arbitrarily small asymptotic
density (the print gives no value; a class modulo pⁿ has natural density
p^{-n}), and that p = 3, 5, 11, 13, 19, 29 are examples of primes meeting
the hypothesis. The proof (page 772) fixes x, takes an iterate u = f^j(x) not
divisible by p (j = 0 when p does not divide x; otherwise x = (2b − 1) p
2^{m−1} and u = f^m(x) = 6bp − 3p + 1, the print reusing the letter n for
this exponent), and solves a ≡ 2^i u (mod pⁿ) with 2^i u ≥ a, which the
hypothesis allows because 2 is then a primitive root modulo pⁿ (the print
cites Vinogradov's *Elements of Number Theory*, Chapter 6, §2.e); then
a + zpⁿ = 2^i u with z ≥ 0, and f^i halves it down to u. The Remark
(page 772) says that a larger family of classes has the same property,
that N⁺ < 1 (mod 4) with every orbit entering 1 (mod 4), and that a set
of asymptotic density 0 with the same property has been constructed; the
note gives none of these three a proof, so this card records them as
announcements.

The two held secondary sources report the Theorem in forms that each
differ from the print in one clause (read in the held copies' text
layers): the
[[library/lagarias_2003_annotated_bibliography_1/_index|Lagarias
annotated bibliography]] (entry 104, page 41) puts the primitive-root
condition on 2 modulo p, not p², with (a, p) = 1 and density p^{-n}; the
[[library/chamberland_2003_update_survey/_index|Chamberland (2003)
survey]] (page 14) puts it on a modulo p², with p not dividing a, and
records the density-zero set as claimed without details. The print's
form is the one adopted here. The note is a different paper from the held
[[library/korec_1994_density_estimate/_index|Korec (1994) density
estimate]] card, by the same Ivan Korec.

The corpus uses the statement only as the published sufficiency frontier
before [[library/monks_2006_ap_sufficiency/_index|Monks (2006)]], which
subsumes it: the sufficiency leads
[[research/spine_potential/reaching_one_iff_kills_l315/leads/anchor_coordinate_sufficiency/_index|anchor_coordinate_sufficiency]],
[[research/spine_potential/reaching_one_iff_kills_l315/leads/integrality_floor_sufficiency/_index|integrality_floor_sufficiency]]
and
[[research/spine_potential/reaching_one_iff_kills_l315/leads/coset_minimum_descent_sufficiency/_index|coset_minimum_descent_sufficiency]]
contrast their residue and digit conditions with this orbit-merging
premise, and the [[research/frontiers|frontier map]] names the note in
its earlier record of sufficient sets. No claim consumes it.

The consumers' transcriptions against the print: the anchor lead (its
Section 8) and the integrality lead (its Section 10, item 1) each state
the result for classes a (mod pⁿ) with 2 a primitive root modulo p² and p
not dividing a, the print's form. The integrality lead's sentence that a
later survey records an announced density-zero set without details agrees
with the print's Remark and with Chamberland's report of it; the anchor
lead's "arbitrarily small positive density" and the integrality lead's
density p^{-n} agree with page 772's density sentence, p^{-n} being the
class's density rather than a printed figure. The coset lead (its Section 8)
transcribes no hypothesis: it names the residue results as subsumed by
Monks (2006), Theorem 1.1, and lists the note among the sources of its
comparison. The frontier map transcribes nothing.

**Read status: claims checked.** The whole note (pages 771–772) was read
on the page images of the held file; the definitions of f, of X < Y and
of a (mod m) (page 771) and the Theorem with its density sentence and
its list of primes (page 772) were read clause by clause. The proof
(page 772) was read and is not verified here; the Remark's three
statements carry no proof in the note.
