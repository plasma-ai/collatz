---
name: library/banerji_1996_some_properties_3n1_function
title: "Banerji (1996): some properties of the 3n+1 function"
desc: |
  Ranan B. Banerji (1996), Cybernetics and Systems 27, 473–486: the 3n+1
  function read on binary and ternary representations; the odd-to-odd
  map g and its inverse g^{-1}(3k+1) = 4k+1 (k even), g^{-1}(3k+2) =
  2k+1 (page 480), Propositions 1–3 (page 479; Proposition 2 a stated
  conjecture), the ternary automaton for g^{-1} (Figure 3, page 482) and
  Theorem 1 on terminating ternary sequences (page 483); the published
  backward walk L564's walk leads cite. Publisher's PDF held; unread.
tags: []
sources: []
created: 2026-09-22T20:21:41Z
updated: 2026-09-22T20:21:41Z
---

# Banerji (1996): some properties of the 3n+1 function

[[library/_index|..]]

[[library/banerji_1996_some_properties_3n1_function/banerji_1996_some_properties_3n1_function.pdf|banerji_1996_some_properties_3n1_function.pdf]]: ...

***

## Source and access

Ranan B. Banerji, *Some properties of the 3n+1 function*, Cybernetics
and Systems: An International Journal **27** (1996), no. 5, 473–486. DOI
[10.1080/019697296126426](https://doi.org/10.1080/019697296126426). The
held file is the publisher's PDF, Taylor and Francis's per-article
download, sponsor-purchased 2026-09-22 through
`https://doi.org/10.1080/019697296126426` (the paper is not open access;
the file prints no license notice, and this card claims no
redistribution right). It has 15 PDF pages: a publisher's cover sheet
(the journal's name, ISSN 0196-9722 print and 1087-6553 online, the
title and author in capitals, the citation "Cybernetics & Systems, 27:5,
473-486", the DOI, "Published online: 15 Dec 2010" and a link to the
publisher's terms of access), then the printed pages 473–486, a 2002
digitization with a text layer that spaces the letters of words and
renders the mathematical symbols as substitute characters, so displays
must be read on the page images; no download stamp or license notice is
printed on the pages read. The first printed page (473) carries the
title, "RANAN B. BANERJI", the affiliation (Center for Machine Learning,
Department of Mathematics and Computer Science, Saint Joseph's
University, Philadelphia), the abstract, the definition of h, the open
question, a reference to Lagarias (1985), the correspondence address,
the footer "Cybernetics and Systems: An International Journal,
27:473–486, 1996", "Copyright © 1996 Taylor & Francis" and the journal's
article code. Held as
[banerji_1996_some_properties_3n1_function.pdf](banerji_1996_some_properties_3n1_function.pdf):
366,116 bytes, SHA-256
`8b02287a4036d9504917e36816d07165ef360d913404c89db9151b251bb55b70`.

## Digest and reading status

The abstract, the section headings and the statements named below were
read on the page images of pages 473–486 when the file was filed, to
identify the paper and locate its results; the proofs and the trees of
Figures 1, 2 and 4 were not read. The abstract: the 3n+1 function takes
odd integers n to 3n+1 and even integers to n/2, repeated applications
appear invariably to reach 1, no proof of this is known, and the paper
deals with properties of the function "especially with respect to the
way its behavior is reflected in binary and ternary representations of
integers". Page 473 defines h(n) = 3n+1 for odd n and n/2 for even n and
poses the open question whether every integer n has h^k(n) = 1 for some
k, citing Lagarias (1985); pages 474–476 ("Modifications of the
function", Figures 1 and 2) reduce the Collatz tree to odd integers with
three facts (for n = 4k+3, 3n+1 is divided by 2 once before an odd
number; for n = 4k+1 with k even, by 4; if n reduces to m then 4n+1
reduces to m) and observe that no number reduces to 3, 9, 15 or 21;
pages 476–478 ("Binary representation") read h and the modified function
f(n) = 3n+1 on binary strings; page 479 states Proposition 1 (for n =
x·2^{m+1} + 2^m − 1, h^{2m}(n) = f^m(x)), introduces the odd-to-odd
function g(n) = (3n+1)/2^k with k the integer leaving the quotient odd,
defines g^{-1}(n) as the unique integer t with g(t) = n that is not of
the form 8k+5, states the conjecture "Any odd integer reduces, after a
finite number of applications of g, to 1", Proposition 2 (every odd
integer is g^{-m_k} d^{l_k} ⋯ g^{-m_0} d^{l_0}(1) for some finite k with
m_i, l_i > 0, d the map n ↦ 4n+1; "really a conjecture") and Proposition
3 (for every integer k some n has g^k(n) = 1), with a sketched proof on
page 480; pages 480–482 ("Mostly ternary") record that g^{-1}(3k) is
undefined for all k, that g^{-1}(3k+1) = 4k+1 when k is even and
g^{-1}(3k+2) = 2k+1 whenever g^{-1} is defined, derive the eighteen
equations that give the ternary digits of g^{-1}(3n+1) and g^{-1}(3n+2)
from those of n, and mechanize them as the automaton of Figure 3 (page
482, "the automata-theoretic description of the inverse to the g
function, considered as a mapping on ternary strings into ternary
strings", citing Hopcroft and Ullman 1979); page 483 says that "many odd
numbers (and perhaps all, although at present that is only a conjecture)
reduce to a multiple of 3 after a finite number of applications of
g^{-1}", states Definition 1 (a ternary sequence x of n digits is
k-terminating if for every ternary sequence y the integer yx reduces to
a multiple of 3 after k applications of g^{-1} or has a k-terminating
prefix with k < n) and Theorem 1 (any ternary sequence x of n digits is
either (n−1)-terminating or there is a ternary digit d such that dx is
n-terminating), proved on pages 483–484; pages 484–486 treat the
"cousins" of the tree's nodes in binary (Cases A, B, AA, AB, BA and BB;
Figure 4), and the references (page 486) are Lagarias 1985 and
Hopcroft–Ullman 1979.

The consumers record the walk map from Lagarias's bibliography-1
annotation as g^{-1}(6n+1) = 8n+1 and g^{-1}(6n+5) = 4n+3, the
conjecture that every g^{-1}-chain reaches a multiple of 3, and a
finite-automaton computability assertion; the print writes the inverse
as g^{-1}(3k+1) = 4k+1 for k even and g^{-1}(3k+2) = 2k+1 (page 480),
states the death conjecture as the parenthetical on page 483 without a
proposition label, and gives the automaton as Figure 3 with Theorem 1.
The annotation's forms and the print's were not compared clause by
clause here. These statements were located and read at statement level;
no proof was read, and no result page is extracted.

**Hooks.**
[[research/wall/wallk/backward_walk_duality_certificates_l564/leads/walk_prior_art_docket/_index|L564's
walk_prior_art_docket lead]] records the paper as the one direct
prior-art hit for the backward walk W — the deterministic
minimal-exponent backward walk, its death conjecture and the
ternary-automaton computability, read from Lagarias's bibliography-1
annotation and carried at the annotation's hedge — and mints the
citation obligation that any filing touching the walk system cites
Banerji 1996;
[[research/wall/wallk/backward_walk_duality_certificates_l564/leads/walk_survival_reformulation/_index|L564's
walk_survival_reformulation lead]] records the same correction to its
prior-art record, with both branch formulas of the annotation checked
against W, and keeps the walk-death question as prior art as a question
while its survival-census identity and equivalence packaging remain
unfound in print.
[[library/lagarias_2003_annotated_bibliography_1/_index|Lagarias's
annotated bibliography (1963–1999)]] is the carrier both leads read
(entry 14); its card records this paper as unread at primary.
Prospective: no page consumes any statement of this paper; the leads'
use is conjecture priority.

**Read status: unread.** The first printed page, the section headings
and the statements named above were read on the page images to identify
the file and locate its results; no statement was checked clause by
clause against the annotation or the leads, no proof was read, and this
card extracts no result.
