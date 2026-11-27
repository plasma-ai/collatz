---
name: margenstern_matiyasevich_1999_binomial_representation_3x1
title: "Margenstern–Matiyasevich (1999): a binomial representation of the 3x+1 problem"
desc: |
  Margenstern and Matiyasevich, Acta Arith. 91 (1999) 367–378, read in the
  authors' copy: reachability Syr(2a, b) under the 3x+1 map as the oddness
  of a product of seven binomial coefficients in five existential variables
  (Theorem 1), and the conjecture as a for-all-exists binomial-parity
  sentence (Corollaries 1–3). The copy prints
  3((4w+4)t+a) + 2(4w+4)r + (4w+4)s where (18) gives
  (4w+4)(s+3t+2r) + a, which makes Theorem 1 false as printed; the Acta print was not read. Claims checked; proofs not
  verified.
tags: []
sources: []
license: unstated
created: 2026-11-25T05:23:46Z
updated: 2026-11-25T08:44:34Z
---

# Margenstern–Matiyasevich (1999): a binomial representation of the 3x+1 problem

[[_index|..]]

***

## Source and access

Maurice Margenstern and Yuri Matiyasevich, *A binomial representation of the
3x + 1 problem*, Acta Arithmetica 91 (1999), no. 4, 367–378, DOI
[10.4064/aa-91-4-367-378](https://doi.org/10.4064/aa-91-4-367-378). The
publisher's article page, read on 2026-11-25, states "Free download under CC-BY
license" for the journal print; the Acta print was not read. The copy read is
the authors' copy on the second author's site,
<https://logic.pdmi.ras.ru/~yumat/Journal/3x1/3x1.pdf>, fetched on 2026-11-25:
13 pages with their own page numbers, no journal pagination, and a file
creation date of December 1998 in its metadata. It prints no license notice; the
term is unstated. Page numbers below are the authors' copy's.

No file of this source is held: no license on record permits redistribution of
the copy read, and the card cites the edition it names above.

## Digest and reading status

The map is the paper's f, x/2 on even x and (3x + 1)/2 on odd x (the corpus's
T), with g(a, k) its k-th iterate and Syr(a, b) meaning that g(a, m) = b for
some m (pages 1–2); natural numbers include 0 (page 3). Lemma 1 (page 4) reads
"b masks a", every binary digit of a at most the matching digit of b, as the
oddness of the binomial coefficient C(b, a), by Kummer's theorem, proved in an
appendix (pages 10–11); Lemmas 2–4 express orthogonality of binary digits,
being a power of 2, and the block shape of Σ (4w + 4)^i by masking. Section
2.2 (pages 5–7) codes a finite sequence of numbers below 2w + 2, with w + 1 a
power of 2, as four numbers p, r, s, t in base 4w + 4: the positions of its
even terms, the positions of its odd terms, and the integer halves of its even
and of its odd terms (Lemma 5). Lemma 6 (page 8) states Syr(2a, b) as a
system (29)–(36) in natural numbers w, p, r, s, t, and Theorem 1 (page 8)
turns it into one condition: for positive a and b,
Syr(2a, b) holds if and only if there are natural numbers w, p, r, s, t with
a ≤ w, b ≤ w and a product of seven binomial coefficients odd, two of them
encoding the equality (36) through Remark 1's convention that C(m, n) = 0
unless 0 ≤ n ≤ m. Corollary 1 (page 9) substitutes b = 1: the 3x+1 conjecture
holds if and only if for every positive a such w, p, r, s, t exist. Corollary
2 (pages 9–10) substitutes b = 2 and eliminates r, and Corollary 3 (page 10)
replaces the quantifiers over r, s, t by a finite triple sum. The conjecture
so stated is a for-all-exists sentence with a decidable matrix, of the
arithmetical class Π^0_2.

**A misprint in the copy read.** Page 7 gives the four numbers coding the
sequence 2a, x_1, ..., x_(m−1) as (4w + 4)p + 1, (4w + 4)r, (4w + 4)s + a and
(4w + 4)t, the a in the third slot because 2a is even with half a. By the
paper's (18), the image of a coded sequence under f is S + 3T + 2R, here
(4w + 4)(s + 3t + 2r) + a. The text prints 3((4w + 4)t + a) + 2(4w + 4)r +
(4w + 4)s instead, which puts the a in the odd-term slot, and the same term
recurs in (26), (36), Theorem 1, Corollary 1, (38) and Corollaries 2 and 3; all
of these were read on the page images of pages 7–10. As printed, Theorem 1 is
false. At w = 7, a = 1, b = 3 and p = r = s = t = 0, the seven coefficients
are C(15, 7) = 6435, the four coefficients C(0, 0), C(1, 0), C(0, 0), C(0, 0),
each 1, and the pair encoding (36), C(3, 3) and C(3, 3), each 1: all odd. Yet
the orbit of 2 is 2, 1, 2, 1, ..., which never reaches 3. With a in place of
3a, the pair is C(3, 1) = 3 and C(1, 3) = 0, and the product is even, as it
must be. Plasma AI checked this by hand. In the corpus's own reading, not
independently reviewed, the printed term makes the first coded step send 2a
to 3a rather than to a, so the printed Theorem 1 describes reachability of b
from 3a. Corollaries 1 and 2 as printed remain equivalent to the conjecture,
by the corpus's own argument, which is also not independently reviewed: if
every orbit from a multiple of 3 reaches 1, so does every orbit. If n is
prime to 3, choose j with 2^j n ≡ 5 (mod 9), which exists because 2
generates the units mod 9; then y = (2^(j+1) n − 1)/3 is an odd multiple of 3
with f(y) = 2^j n, so n lies on the orbit of y. Corollary 3 was not checked
in this form. [[chamberland_2003_update_survey/_index|Chamberland's 2003
survey]] restates Theorem 1 with the same term, written 3a + (4w + 4)(3t +
2r + s), on pages 25–26 of the copy its card names. Those pages, read on their
images, quantify w, p, r, s over Z+, leave t unquantified, and write a, b ≤ w;
the survey's transcription reads as that print does. With t read as
quantified like the others, that restatement fails too, with every variable
positive: w = 15, a = 1, b = 4, p = 64^2, r = 1 + 64, s = 4 · 64^2 and
t = 1 + 2 · 64, the coding of the run 3, 5, 8 in base 4w + 4 = 64, make all
seven coefficients odd, while 4 is not on the orbit of 2. Plasma AI checked
the seven parities with Lucas's theorem in a short computation of its own.
Whether the Acta print carries the misprint is not recorded here.

**Read status: claims checked; proofs not verified.** Lemmas 1–6, Theorem 1,
Remarks 1–4 and Corollaries 1–3 were read clause by clause on the page images
of the authors' copy (pages 3–10). The proofs of the lemmas and the derivation
of Section 2.3 were read as exposition and checked only as far as the
misprint above. The Acta print is unread.

**Hooks.**
[[../wiki/research/g2_divergence/carry_four_gap_reduction_l566/leads/complexity_transfer_ledger/_index|L566's
complexity_transfer_ledger]] and
[[../wiki/research/g2_divergence/carry_four_gap_reduction_l417/leads/complexity_transfer_ledger/_index|its
L417 copy]] file the binomial-parity language as a calibration row: the same
language carries the 3x+1 conjecture here, as a Π^0_2 sentence, and the
Riemann hypothesis in
[[matiyasevich_2018_riemann_hypothesis_parity_binomial_coefficients/_index|Matiyasevich
(2018)]], as a settled Π^0_1 one, so sharing it transfers nothing.
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/hardness_frontier_register/_index|L19's
hardness_frontier_register]] cites Corollary 1 for the same point in its row on
settled programmed instances. No claim consumes the paper, and no result page
is extracted.
