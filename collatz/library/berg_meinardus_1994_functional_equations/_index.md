---
name: library/berg_meinardus_1994_functional_equations
title: "Berg–Meinardus (1994): functional equations for Collatz"
desc: |
  Berg–Meinardus (1994): forward-orbit generating functions and the linear
  functional equations equivalent to the Collatz conjecture. Publisher's
  PDF held; unread.
tags: []
sources: []
created: 2026-09-09T14:08:18Z
updated: 2026-09-22T19:22:22Z
---

# Berg–Meinardus (1994): functional equations for Collatz

[[library/_index|..]]

[[library/berg_meinardus_1994_functional_equations/berg_meinardus_1994_functional_equations.pdf|berg_meinardus_1994_functional_equations.pdf]]: ...

***

## Source and access

Lothar Berg and Günter Meinardus, *Functional equations connected with the
Collatz problem*, Results in Mathematics **25** (1994), 1–12. DOI:
[10.1007/BF03323136](https://doi.org/10.1007/BF03323136). Follow-up: Berg
and Meinardus, *The 3n+1 Collatz problem and functional equations*,
Rostocker Mathematisches Kolloquium **48** (1995), 11–18, not held. The
first page prints the running head "Results in Mathematics Vol. 25
(1994)", the journal's article code, "(c) 1994 Birkhäuser Verlag,
Basel", the title, the authors, the abstract, "Math.
Subject Classification: 11B37, 39B32" and the keywords "3n + 1 problem,
Collatz Conjecture, generating functions"; the last page prints the
authors' addresses (Fachbereich Mathematik, Universität Rostock; Fakultät
für Mathematik und Informatik, Universität Mannheim) and "Eingegangen am
1. Juni 1993". The held file is the publisher's PDF, Springer's
per-article download, sponsor-purchased 2026-09-22 through
`https://doi.org/10.1007/BF03323136` (the paper is not open access; the
file prints no license notice, and this card claims no redistribution
right). It has 12 PDF pages
carrying the printed pages 1–12, a 2013 Acrobat Paper Capture scan with an
OCR text layer that garbles the displays, so statements must be read on
the page images; no download stamp or license notice is printed. Held as
[berg_meinardus_1994_functional_equations.pdf](berg_meinardus_1994_functional_equations.pdf):
910,631 bytes, SHA-256
`90eb5af430b8c2257530351ffc30efbe989a38c66ca5c2d34a3726e190b0d592`.

## Digest and reading status

The paper introduces the forward-orbit generating functions of the
shortcut map, the generating functions of its iterates, a bivariate series
in two variables, and linear functional equations for them, and states
that the conjecture is equivalent to solution properties of those
equations. The corpus attributes its objects to this paper without adding
to them: [[theory/g2_divergence/gf/L172_rational_genfun_periodicity/_index|L172's
attribution ledger]] records that its series F_n is the Berg–Meinardus
series h_n and that the radius statement for divergent orbits quoted from
Bell–Lagarias is theirs; the
[[theory/g2_divergence/_index|g2_divergence chapter]] adds the
convention-sensitive remark that the paper's Theorem 4 packaging holds for
the shortcut map and fails as classically stated for the charter norm,
with a witness recorded there at the chapter's own standing.
[[theory/g1_tower/L699_mahler_genre_no_escape_strip/_index|L699]] names it
as the nearest published art applying Mahler operators to Collatz, where
the unknown is a generating function and no p-adic value statement
appears;
[[research/g2_divergence/zeta/realized_zeta_atomicity_l269/leads/neklyudov_index_twin_audit/_index|L269's
Neklyudov audit lead]] lists it beside Neklyudov as unaudited quantitative
prior art; and
[[research/spine_potential/reaching_one_iff_kills_l315/leads/integrality_floor_sufficiency/_index|integrality_floor_sufficiency]]
separates its exact analytic equivalents from an arithmetic sufficient
premise.

As located in the text layer and on the page images when the file was
filed, to identify the paper and find its results, and read at statement
level only: Section 1, "Preliminaries" (page 1), defines the modified
mapping t(n) = n/2 for even n and (3n + 1)/2 for odd n on Z, its iterates
t_m (3), and Conjecture 1 (for every n in N some m has t_m(n) = 1);
Section 2, "Elementary properties" (pages 2–3), states Lemmas 1–5, Lemma 5
(page 3) the bound (12) t_m(n) ≤ (3/2)^m (n + 1) − 1; Section 3,
"Generating functions" (pages 4–6), introduces f_m(z) = Σ_n t_m(n) z^n
(13) and g_n(w) = Σ_m t_m(n) w^m (14), remarks that by Lemma 5 the first
converges for |z| < 1 and the second for |w| < 2/3, and states Theorem 2
(page 4; f_m is rational with numerator P_m of degree 2^{m+1} − 1),
Corollary 1, Conjecture 2 (page 5; g_n is rational of the form
q_n(w)/(1 − w²) with q_n a polynomial with integer coefficients), Theorem
3 (page 5; Conjectures 1 and 2 are equivalent) and the bivariate
F(z, w) = Σ_{m,n} t_m(n) z^n w^m (20) (page 6); Section 4, "Functional
equations" (pages 6–9), defines the Hecke operator H_3 and states Theorem
4 (page 6): the generating functions (13), (14) and (20) satisfy the
linear functional equations (24) for the f_m, (25) g_{2n}(w) = 2n +
w g_n(w), (26) g_{2n−1}(w) = 2n − 1 + w g_{3n−1}(w) and (27) for F; then
Corollary 2 (page 7; (27) determines F uniquely), the functional equation
(29), Lemma 6 (page 8), Conjecture 3 (page 9; besides (39) no solution of
(29) holomorphic for |z| < 1) and Theorem 5 (page 9; Conjectures 1 and 3
are equivalent); Section 5, "The polynomials P_m(z)" (pages 9–11), states
Theorem 6 (page 10), Corollary 3 and Remarks (page 11); the references
(page 12) are eleven items, Lagarias 1985 and Terras 1976 among them. Two
facts about the records: the print writes the forward-orbit generating
function as g_n(w) (14), where the corpus, following Bell–Lagarias's
(7.2), writes h_{k,n} and h_n — the print's h_n (pages 8–9) are the
coefficients of a solution h(z) of the functional equation (29); and the
radius 2/3 for the forward-orbit series is the print's remark after (14),
drawn from Lemma 5, not a numbered statement. These statements were
located and read at statement level, not checked clause by clause against
any consumer; no proof was read, and no result page is extracted.

**Read status: unread.** The description above is assembled from the
consumers' records and from the statements located on the print when the
file was filed; no statement has been checked clause by clause against
the primary text, and no proof was read. In particular the Theorem 4
remark and the radius attribution are the consumers' readings at their
own standing, and the card asserts nothing about the paper's proofs.
