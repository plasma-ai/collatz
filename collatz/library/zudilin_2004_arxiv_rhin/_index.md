---
name: library/zudilin_2004_arxiv_rhin
title: "Zudilin (2004): an essay on irrationality measures of logarithms"
desc: |
  Zudilin, An essay on irrationality measures of pi and other logarithms,
  arXiv:math/0404523 (v1 29 April 2004, v2 27 May 2004): a survey of the
  integral constructions behind the best irrationality exponents of log 2
  (Rukhadze), pi (Hata) and log 3 (Rhin); Section 3.4 prints Rhin's
  polynomial H_n(z) with its six exponents and Theorem 3 "after Rhin",
  mu(gamma) < 8.616 on Q log 2 + Q log 3 -- the digit-level cross-check of
  L328's source ledger. Both versions held; statements checked.
tags: []
sources: []
license:
  zudilin_2004_arxiv_rhin_arxiv_v1.pdf: reserved
  zudilin_2004_arxiv_rhin_arxiv_v2.pdf: reserved
created: 2026-09-09T20:43:25Z
updated: 2026-09-09T20:43:25Z
---

# Zudilin (2004): an essay on irrationality measures of logarithms

[[library/_index|..]]

[[library/zudilin_2004_arxiv_rhin/theorem_3|theorem_3]]: Theorem 3 (v1 page 13; v2 page 14): the irrationality exponent of (v2:
any nonzero) gamma in Q log 2 + Q log 3 satisfies mu(gamma) < 8.616,
attributed to Rhin's construction with the polynomial H_n(z) whose six
exponents 0.704324, 0.552418, 0.447582, 0.109072, 0.038934, 0.054368 are
the data L328's source ledger cross-checks.

[[library/zudilin_2004_arxiv_rhin/zudilin_2004_arxiv_rhin_arxiv_v1.pdf|zudilin_2004_arxiv_rhin_arxiv_v1.pdf]]: ...

[[library/zudilin_2004_arxiv_rhin/zudilin_2004_arxiv_rhin_arxiv_v2.pdf|zudilin_2004_arxiv_rhin_arxiv_v2.pdf]]: ...

***

## Source and access

Wadim Zudilin (Moscow), *An essay on irrationality measures of π and
other logarithms*,
[arXiv:math/0404523](https://arxiv.org/abs/math/0404523) [math.NT]; MSC
11J82 (primary), 11J72, 33C05, 33C65 (secondary). Two versions exist and
both are held; the arXiv record carries no journal reference.

- Version 1, submitted 29 April 2004 (stamp "arXiv:math/0404523v1
  [math.NT] 29 Apr 2004"; first-page header "E-print math.NT/0404523, 29
  April 2004"; running head "AN ESSAY ON IRRATIONALITY MEASURES OF
  LOGARITHMS"), 14 pages, references cited by letter tags ([Rh2], [Wu]).
  Held as
  [zudilin_2004_arxiv_rhin_arxiv_v1.pdf](zudilin_2004_arxiv_rhin_arxiv_v1.pdf):
  173,735 bytes, SHA-256
  `10649942e92a37a86331e5e96938fb0551fbf21445e797bf22e9eb8453bc1f11`.
- Version 2, submitted 27 May 2004 (stamp "arXiv:math/0404523v2 [math.NT]
  27 May 2004"; first-page date "14 May 2004"; dedicated "To my teacher
  and friend A. I. Galochkin on the occasion of his 60th birthday";
  running head "Irrationality measures of logarithms"), 16 pages,
  numbered references ([16], [20]) and a new Section 4, "Concluding
  improvisations".
  Held as
  [zudilin_2004_arxiv_rhin_arxiv_v2.pdf](zudilin_2004_arxiv_rhin_arxiv_v2.pdf):
  167,684 bytes, SHA-256
  `48f58b01e77eebd9b6cc6f2b0b86e9d5c9b7d588861020316fb6975bd1b8ba0d`. The
  arXiv abstract pages of both versions read "assumed 1991-2003 license"
  (https://arxiv.org/abs/math/0404523v1 and
  https://arxiv.org/abs/math/0404523v2, read 2026-10-02): arXiv's assumed
  license, every other right reserved.

Both files are arXiv's dvips/Ghostscript renderings of the author's TeX
with a reliable text layer; the consumed display and theorem were read on
the page images (v1 page 13; v2 pages 13-14). Neither copy carries a
usage notice. This is a different paper from the held
[[library/zudilin_2005_tschakaloff_irrationality/_index|Zudilin (2005)]]
and [[library/zudilin_2007_three_halves_power_bound/_index|Zudilin
(2007)]] cards; the 2007 card records that "Zudilin" in corpus prose
means this essay.

## Digest and reading status

The essay surveys how generalizations of the integrals
int_0^1 x^n (1 - x)^n (1 - (1 - a) x)^{-n-1} dx in Q log a + Q (display
(1), page 1, for rational a in (0, 2], a != 1) yield the best known upper
bounds for irrationality exponents, where mu(gamma) is the infimum of
the c such that |gamma - a/b| <= |b|^{-c} has only finitely many integer
solutions (page 1). Section 1 treats log 2 and Rukhadze's bound (Theorem
1), Section 2 pi and Hata's bound through Q(i)-approximations (Theorem
2), and Section 3, "Irrationality measure for log 3 (after G. Rhin)",
the log 3 case: section 3.1 notes the exponent 11.1017577... for gamma in
Q log 2 + Q log 3 obtainable from Section 2's method (Huttner's Corollary
3.1); section 3.2 explains Rhin's idea of linearizing the polynomial
optimization through integer transfinite diameters (Amoroso); section
3.3 puts a general polynomial H_n(z) in Z[z] of degree <= 2n with the
representation (23) into the integrals (24), which give simultaneous
approximations to log a_1, ..., log a_k, and names Wu's LLL-based
solution of the resulting optimization; section 3.4, "Measure for log
3", reproduces Rhin's choice for a_1 = 2/3, a_2 = 4/3 (v1 page 13; v2
page 13):

    H_n(z) = 2^14 . 3^(2n+7) . (z - 1)^[0.704324 n] (z - 2/3)^[0.552418 n]
             (z - 4/3)^[0.447582 n] x (5z - 4)^[0.109072 n]
             (17z^2 - 34z + 16)^[0.038934 n] (19z^2 - 36z + 16)^[0.054368 n]

(exponents are floors), "(a 'justification' of the choice is done in
[Wu])", and states that by these means Rhin proves
[[library/zudilin_2004_arxiv_rhin/theorem_3|Theorem 3]]: the
irrationality exponent of (v2: any nonzero) gamma in Q log 2 + Q log 3
satisfies mu(gamma) < 8.616. The construction and the theorem are
attributed to Rhin's [Rh2] = [16], the Séminaire de Théorie des Nombres
paper held as
[[library/rhin_1987_pade_effective_measures/_index|Rhin (1987)]], and
the justification to [Wu] = [20], Math. Comp. 72 (2002), held as
[[library/wu_2003_linear_independence_logs/_index|Wu (2003)]]. Theorems
1 and 2, Propositions 1 and 2 (Hata's lemmas) and Section 4 were not
read beyond their headings.

The corpus consumes only the printed data of section 3.4, as a
corroboration.
[[theory/g1_tower/L328_rhin87_effective_measure/sources_and_sharpening|L328's
source ledger]] records that "Zudilin 2004 (arXiv:math/0404523, Theorem 3
'after Rhin') lists Rhin's six polynomial exponents 0.552418, 0.704324,
0.447582, 0.109072, 0.038934, 0.054368 -- digit-for-digit the list
printed under Proposition III-1.1 in Wu's thesis", with the rescaling
17x^2 - 102x + 144 = 9(17z^2 - 34z + 16) under x = 3z, and
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] lists the
essay among its digit-level cross-checks (with
[[library/wu_2003_linear_independence_logs/_index|Wu 2003]]) beside the
restatements in
[[library/wu_2000_linear_independence_thesis/_index|Wu's thesis]],
[[library/waldschmidt_2016_linear_independence_logs/_index|Waldschmidt's
notes]] and
[[library/simons_de_weger_2010_mcycles_bounds/_index|Simons-de Weger]].
Against the print: the six exponents agree digit for digit (the ledger
lists the first two as 0.552418, 0.704324, where the print attaches
0.704324 to (z - 1) and 0.552418 to (z - 2/3)); the rescaling identity is
correct arithmetic, and 19x^2 - 108x + 144 = 9(19z^2 - 36z + 16) is its
unrecorded companion; the ledger does not use Theorem 3's inequality
itself, which bounds an irrationality exponent (finitely many exceptions
are allowed by the definition) and so is a statement of a different kind
from the effective inequality (7) of Rhin's Proposition that L328
consumes. Nothing else in the corpus cites the essay.

**Read status: claims checked.** The definition of mu(gamma) on page 1
and the text of section 3.4 with the display of H_n(z) and Theorem 3
were read clause by clause on the page images of v1 page 13 and v2 pages
13-14; the bibliography entries [Rh1], [Rh2], [RT] and [Wu] (v1 page 14)
and [15]-[17] and [20] (v2 page 16) were read on the text layer; the two
versions agree on every consumed digit. No proof is verified: the essay
proves nothing about Theorem 3 beyond attributing it to Rhin, and
Sections 1, 2 and 4 were not read.

## Extracted result

- [[library/zudilin_2004_arxiv_rhin/theorem_3|Theorem 3 (after Rhin): mu(gamma) < 8.616 on Q log 2 + Q log 3, with Rhin's polynomial]].
