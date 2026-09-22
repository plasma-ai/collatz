---
name: library/banerji_1996_some_properties_3n1_function
title: "Banerji (1996): some properties of the 3n+1 function"
desc: |
  Ranan B. Banerji (1996), Cybernetics and Systems 27, 473–486: the 3n+1
  function on binary and ternary representations; the odd-to-odd map g
  and its inverse g^{-1}(3k+1) = 4k+1 (k even), g^{-1}(3k+2) = 2k+1 (k
  odd; page 480), Propositions 1–3 (page 479; 1 misprinted, 2 a
  conjecture), the ternary automaton for g^{-1} (Figure 3), the
  conjecture that g^{-1}-chains end in a multiple of 3, and Theorem 1
  (page 483); the backward walk L564's leads cite. PDF held; claims
  checked, proofs not verified.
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

Printed pages 473–486 are file pages 2–15 (file page 1 is the
publisher's cover sheet); every page number below is a printed page. The
abstract says that iterating the map appears always to reach 1, that no
proof is known, and that the paper studies how the map acts on the binary
and ternary representations of integers. The paper is an elementary study
of that map. Its proved content is Proposition 3, the eighteen digit
identities behind the ternary transducer of Figure 3, and Theorem 1 on
terminating ternary strings; Proposition 1 is stated as a corollary of
the page-478 displays with no separate proof, and its printed formula is
off by a factor of 2 (recorded below); its two conjectures are the 3n+1
conjecture restated for the odd-to-odd map g (page 479, with an
equivalent form as Proposition 2) and the statement that iterating the
inverse g^{-1} from an odd number ends in a multiple of 3 (page 483). All
fourteen printed pages were read on the page images for this digest; the
statements named below were read clause by clause, and the proofs of
Proposition 3 and Theorem 1 were read as exposition only and are not
checked.

**Map and conventions (pages 473–479).** Page 473 defines h(n) = 3n + 1
for odd n and n/2 for even n, on the integers, and poses the 3n+1
conjecture as the question whether every n has some k with h^k(n) = 1;
the survey it cites is Lagarias (1985). Pages 474–476 ("Modifications of
the function", Figures 1 and 2) reduce the Collatz tree to odd numbers:
for n = 4k + 3, 3n + 1 is halved once and the odd number reached exceeds
n; for n = 4k + 1 with k even, 3n + 1 is divided by 4 and the odd number
reached is below n unless k = 0; and whatever odd m the number n reduces
to, 4n + 1 reduces to the same m, because 3(4n + 1) + 1 = 4(3n + 1).
Page 476 also records that no number reduces to 3, 9, 15 or 21, since no
3n + 1 halves down to a multiple of 3. Pages 476–478 ("Binary
representation") read h, and then the everywhere-defined f(n) = 3n + 1,
as operations on binary strings; page 478 displays
f(x·2^{k+1} + 2^k − 1) = f(x)·2^{k+1} + 2(2^{k−1} − 1) and
f(x·2^{k+1} + 2^k) = f(x)·2^{k+1} + 2^k + 1 (both hold), introduces a
corollary of them, and Proposition 1 (page 479) states it with no
separate proof: when n = x·2^{m+1} + 2^m − 1, the 2m-th iterate of h at n
equals the m-th iterate of f at x. As printed the formula is false, and
fails already at m = 1: h^2(4x + 1) = 6x + 2 while f(x) = 3x + 1. What
the first display gives is that two steps of h (f, then one halving)
take x·2^{m+1} + 2^m − 1 to f(x)·2^m + 2^{m−1} − 1, the same form with
m − 1 in place of m, so h^{2m}(n) = 2 f^m(x), equivalently
h^{2m+1}(n) = f^m(x) (x = 0 gives h^{2m}(2^m − 1) = 3^m − 1); checked
for m = 1, ..., 4 and x = 0, ..., 7. The corpus consumes nothing from
Proposition 1. Page 479 then defines the odd-to-odd map
g(n) = (3n + 1)/2^k, k being the exponent that leaves the quotient odd,
notes that g is many-to-one with g(4n + 1) = g(n), and fixes g^{-1}(n) as
the one preimage t of n under g that is not congruent to 5 modulo 8. The
corpus's gloss: the other preimages are 4t + 1, 16t + 5, ..., each 5
modulo 8, so the chosen t is the least preimage, the one whose g-step
divides by the smallest power of 2; this is what the consumers mean by
the minimal-exponent backward walk. The 3n+1 conjecture is restated on
page 479 as posed: "Any odd integer reduces, after a finite number of
applications of g, to 1" (page 479). With d the map n ↦ 4n + 1,
Proposition 2 gives an equivalent form: every odd integer is
g^{-m_k} d^{l_k} ⋯ g^{-m_1} d^{l_1}(1) for some finite k, with m_i ≥ 0 and
l_i ≥ 0 for 1 ≤ i ≤ k (the print's inequalities are non-strict and its
indices run from 1), which the author calls "really a conjecture" (page
479). Proposition 3 (page 479) is proved: for every integer k some n has
g^k(n) = 1; the page-480 sketch climbs the tree from 5 along g^{-1} and
moves to the branch 4t + 1 whenever g^{-1} is undefined at the current t.

**The inverse in residue form (page 480).** The section "Mostly ternary"
opens by recording that g^{-1}(3k) is undefined for every k, and derives
from g's two cases that g^{-1}(3k + 1) = 4k + 1 exactly when k is even
(for odd k the argument 3k + 1 is even and has no g-preimage) and
g^{-1}(3k + 2) = 2k + 1 exactly when k is odd (for even k the argument is
even). Two letters slip in the print's derivation: the second case is
introduced as "when k is of the form 4k + 3" and its g-value is written
g(3k + 2) = 6k + 5, where the number in hand is n = 4k + 3 (3(4k + 3) + 1
= 12k + 10, halved once); the displayed conclusion does not depend on the
slip. Writing k = 2n and k = 2n + 1, the print's inverse is the partial
map on odd integers 6n + 1 ↦ 8n + 1, 6n + 5 ↦ 4n + 3, undefined on odd
multiples of 3 and on every even integer. Page 480 also records that
g(n) = h^3(n) for n = 4k + 1 with k even and g(n) = h^2(n) for
n = 4k + 3.

**The ternary transducer (pages 480–483).** Pages 480–482 display
eighteen one-line identities giving the ternary digits of 4k + 1 and
2k + 1 (and of the auxiliary functions 4k, 4k + 2, 4k + 3 and 2k) from
the ternary digits of k, twelve for g^{-1}(3n + 1) and six for
g^{-1}(3n + 2), and page 482 says the process "can be looked upon as
mechanized by" (page 482) the automaton of Figure 3, citing Hopcroft and
Ullman (1979). The figure, read on the page image, is a transducer with
an initial state λ and six working states labelled 4n, 4n + 1, 4n + 2,
4n + 3, 2n and 2n + 1, each label naming the affine function applied to
the quotient formed by the more significant digits; it reads the ternary
string from its least significant digit, which is 1 or 2 (the initial
state has no transition for 0, matching g^{-1}(3k) undefined), outputs
nothing for that digit, and enters the 4n + 1 or the 2n + 1 branch; every
other transition is labelled input digit/output digit. No theorem states
that the automaton computes g^{-1}; the claim rests on the displayed
identities, and the two worked examples on page 483 (13 ↦ 17 and
17 ↦ 11, written in ternary) agree with the residue formulas above.

**The death conjecture, Definition 1 and Theorem 1 (pages 483–484).**
Page 483 states, without a proposition label, that many odd numbers reach
a multiple of 3 after finitely many applications of g^{-1}, after which
g^{-1} cannot be applied, and hedges the universal form in a parenthesis:
"perhaps all, although at present that is only a conjecture" (page 483).
Read literally the "all" includes 1, which the page-480 formula fixes
(g^{-1}(1) = 4·0 + 1 = 1), so the conjecture has to set the fixed point 1
aside; the print does not say so. Definition 1, as printed, calls a
ternary string x k-terminating when for every ternary string y the
integer n with ternary digits yx reaches a multiple of 3 after k
applications of g^{-1} "or has a k-terminating prefix with k < n" (page
483). The definition is muddled at that second clause: its grammatical
subject is the integer n, and its side condition compares k with that
integer, while the proof of Theorem 1 treats k-termination as a property
of the string x and uses n for the number of its digits. The corpus does
not settle the reading and consumes nothing from the definition. Theorem
1: every ternary string x with n digits is (n − 1)-terminating, or some
ternary digit d makes dx n-terminating. Its proof (pages 483–484) is an
induction on n that uses the one-to-one input–output relation at each
state of Figure 3; it was read as exposition and is not checked here.
Theorem 1 is a statement about strings and their one-digit extensions —
the precise form of "many" — and does not decide the universal
conjecture, which the print itself leaves open.

**Cousins and references (pages 484–486).** Pages 484–486 relate the
nodes of Figure 2's branches in binary: the "brother" of n is 4n + 1; for
n ≡ 1 (mod 3) the first cousin is 2n + 1 (Case A); for n ≡ 2 (mod 3) the
brother is a multiple of 3 and the next branch gives 32 g^{-1}(n) + 17
(Case B); Cases AA, AB, BA and BB and the third cousins 16(n + 1) + 11
and 64(n + 1) + 1 of BAA and BAB follow, and the print stops there;
Figure 4 (page 486) is Figure 2 with binary labels. The references (page
486) are Lagarias 1985 and Hopcroft–Ullman 1979 only; Mahler's Z-numbers
are not mentioned in the print.

**How the consumers use it.** Both L564 leads read the paper through
entry 14 of Lagarias's first annotated bibliography and record the walk
map as g^{-1}(6n + 1) = 8n + 1, g^{-1}(6n + 5) = 4n + 3. Those are the
print's page-480 formulas with k = 2n and k = 2n + 1 substituted; the two
records agree. The leads' walk W(z) = (2^{e(z)} z − 1)/3, with e = 2 for
z ≡ 1 and e = 1 for z ≡ 2 (mod 3), gives W(6n + 1) = 8n + 1 and
W(6n + 5) = 4n + 3, so W and the print's g^{-1} coincide on odd inputs, as
the leads say; W is also defined on even non-multiples of 3, where g^{-1}
is not, which is why the leads' qualifier "on odd inputs" is the right
one. The leads' statement that every walk dies is the page-483
parenthetical; its literal form, and the annotation's (for every odd n
some iterate of g^{-1} is 0 mod 3), both include the fixed point 1, which
the survival lead's own arithmetic (W(1) = 1, the two stems) already sets
aside — a fact about the records, and no consumer is changed. The leads
carry the ternary-automaton computability at the annotation's hedge; the
print goes further than a bare assertion, displaying the identities and
the automaton, but states no theorem for it, so the hedge stands. The
Mahler Z-number analogy the leads cite is Lagarias's gloss, as they say;
the print does not cite Mahler. The annotation's remaining clauses — g's
definition, the 5 (mod 8) exclusion and d(n) = 4n + 1 — match page 479.
The
[[library/lagarias_2003_annotated_bibliography_1/_index|Lagarias
bibliography card]]'s read-status sentence and the
[[library/collatz_computation|computation shelf]]'s hook still describe
this paper as unread at primary; both were written before this digest and
neither is edited here.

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
(entry 14); its card's read-status sentence, written before this digest,
still records this paper as unread at primary. Prospective: no page
consumes any statement of this paper; the leads' use is conjecture
priority, and this digest confirms the annotation's transcription of the
walk map and of the death conjecture against the print.

**Read status: claims checked** — the definition of h (page 473); the
three reduction facts (page 475); the definitions of g, of g^{-1} by the
5 (mod 8) exclusion and of d, the restated 3n+1 conjecture and
Propositions 1 (whose printed formula is false, as recorded above), 2
and 3 (page 479); the two page-478 displays behind Proposition 1
(checked as algebra); the residue formulas
g^{-1}(3k + 1) = 4k + 1 for even k and g^{-1}(3k + 2) = 2k + 1 for odd k
with g^{-1}(3k) undefined (page 480); the eighteen digit identities and
Figure 3 (pages 480–482); the death conjecture as the page-483
parenthetical, Definition 1 and the statement of Theorem 1 (page 483),
all read clause by clause on the page images of the held file and
compared with the annotation's and the leads' transcriptions as recorded
above. Unread at that grade: the binary-string manipulations of pages
476–478 other than those two displays, the cousin cases of pages
484–486, and the trees of Figures 1, 2 and 4, which were looked at but
not checked node by node. No proof is verified: the sketch for
Proposition 3 (page 480) and
the proof of Theorem 1 (pages 483–484) were read as exposition, and this
card extracts no result page.
