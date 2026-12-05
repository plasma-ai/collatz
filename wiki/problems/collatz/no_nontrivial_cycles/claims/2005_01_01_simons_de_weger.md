---
name: problems/collatz/no_nontrivial_cycles/claims/2005_01_01_simons_de_weger
title: Simons and de Weger, no nontrivial m-cycle with few local minima
desc: |
  Simons and de Weger's Theorem 3: no nontrivial m-cycle of the shortcut map
  for m ≤ 68 in the refereed edition (Acta Arith. 2005), m ≤ 75 in the 2010
  revision, both read, with bounds on K, L and the least element beyond.
authors:
- John Simons
- Benne de Weger
status: accepted
claim: proved
scope: partial
evidence:
- refereed
published: 2005
submitted: null
links:
- url: https://doi.org/10.4064/aa117-1-3
  kind: paper
created: 2026-10-07T05:07:09Z
updated: 2026-12-05T07:13:33Z
---

***

**Claim.** For the shortcut map T, T(n) = (3n + 1)/2 for odd n and n/2 for
even n (Section 1.1), an m-cycle is a periodic orbit with m local minima:
its members fall into m runs, each an increasing run of odd numbers
followed by a decreasing run of even numbers (Sections 1.1–1.2). K and L
count the odd and even members, x_min is the least member,
δ = log 3 / log 2, and the m-fold repetition of {1, 2} is the trivial
m-cycle; an m-cycle containing a number greater than 2 is nontrivial.
The refereed evidence this page lists covers the published edition, whose
Theorem 3(b) excludes every nontrivial m-cycle with 1 ≤ m ≤ 68 (page 55;
Covers below); the wider range the revision prints rests on the authors'
later unrefereed update.
Theorem 3 (Main Theorem, page 5 of version 1.44) states: (a) for
every m there are only finitely many m-cycles, which the paper credits to
Brox; (b) for 1 ≤ m ≤ 75 there is no nontrivial m-cycle; (c) for m = 76
and 77 every possible nontrivial m-cycle has x_min > 5.7646 · 10^18 and one
of four listed (K, L) pairs (three of them for m = 76), with K between
1.1797 · 10^17 and 2.5465 · 10^17; (d) for m ≥ 78 explicit bounds in four
ranges of m, among them, for 91 ≤ m ≤ 515 619,
7.5311 · 10^11 < K < 1.4784 m δ^m, 4.4054 · 10^11 < L < 0.86480 m δ^m and
5.7646 · 10^18 < x_min < 5.1825 · 10^7 m^2 δ^m. The method generalizes
Steiner's and Simons's: an upper bound on Λ = (K + L) log 2 − K log 3
exponential in K from the chain equation (Lemma 7), a lower bound from
Rhin's irrationality measure of δ (Lemma 12), the resulting ceilings on K,
L and x_min exponential in m, and floors from the verified range
x_min > X_0 = 5 · 2^60 (Section 1.3: Oliveira e Silva's verification, which on
August 31, 2010 had reached that bound) through a generalized Crandall lemma
(Lemma 10) and an approximation-lattice search for 69 ≤ m ≤ 90 (Lemma 18).
[[../library/simons_de_weger_2010_mcycles_bounds/_index|The paper is carded
for Lemma 12's application of Rhin's proposition, and the card records which
statements its consumers checked against version 1.44]].

**Covers.** Rungs 1 through 75 of the local-minimum ladder of
[[problems/collatz/no_nontrivial_cycles/_index|the cycle problem]]: no
cycle of T on the positive integers with at most 75 local minima exists
other than repetitions of {1, 2}. Rung 1 is Steiner's and rung 2 Simons's,
reproved here from m = 2 on (Lemmas 15, 17 and 18(a) cover 2 ≤ m ≤ 63,
2 ≤ m ≤ 68 and 69 ≤ m ≤ 75). The refereed range is narrower than the
statement read: the file is the authors' version 1.44 of August 2010,
whose footnote says that version 1.3 is the one published in Acta
Arithmetica.
[[../library/lagarias_2006_annotated_bibliography_2/_index|Lagarias's
annotated bibliography]] (arXiv:math/0608208v6, entry 101) summarises the
published paper as excluding nontrivial m-cycles for 1 ≤ m ≤ 68, which is
what Theorem 3(b) of the journal edition prints. Hercher's
introduction (held arXiv v3, pages 2–3) reports the published edition as
proving m ≥ 68 and the 2010 update as proving m ≥ 76 with the larger X_0
then known; under his own convention for the update, where m ≥ 76 means
that m ≤ 75 is excluded, his m ≥ 68 is off by one. The paper's own
Section 8 says the border 75/76 is set directly by X_0. The journal edition,
read on the page images of its pages 53 and 55, starts from
X_0 = 301 · 2^50 and prints the range 1 ≤ m ≤ 68 in Theorem 3(b), with
69 ≤ m ≤ 72 left to listed candidates in part (c); its Lemmas 15, 17 and
18(a) cover 2 ≤ m ≤ 57, 2 ≤ m ≤ 63 and 64 ≤ m ≤ 68. The rungs of version
1.44 above the published range, m = 69 through 75,
rest on the authors' unrefereed update and on the 2010 verified range.
Parts (c) and (d) bound but do not exclude m ≥ 76. Nothing on divergent
trajectories or on negative integers.

**Depends on.** Nothing in this wiki; the result is the paper's own
theorem for 2 ≤ m ≤ 75, with Steiner's 1977 theorem (not held) cited for
m = 1 and Brox's finiteness theorem cited for part (a). The outside inputs
it consumes are Rhin's irrationality measure of log 3 / log 2 (Lemma 12)
and the verified range X_0 = 5 · 2^60, taken as the paper cites them.

**Dating.** The Crossref record for the DOI, read 2026-10-07, gives Acta
Arithmetica 117 (2005), issue 1, pages 51–70, with the year 2005 as its
only date; the month and day in the page name are placeholders. The page
is named by the 2005 publication, not by the 2010 version read.

**Acceptance.** Refereed: Acta Arithmetica 117 (2005), no. 1, 51–70; the
DOI resolves in Crossref to that record. The refereed edition is version
1.3 by the footnote of version 1.44; version 1.44 is the authors'
later update, with no publisher page of its own. The card compares the two:
they differ in the verified range X_0 and in what is computed from it
(Corollaries 2 and 11, Lemmas 15 to 18, parts (b) and (c) of Theorem 3 and
the floors and the last border of part (d)), and the ceilings of
Theorem 3(d) are the same in both.

**Read depth.** The card records claims checked, by the theory pages that
consume the paper, against version 1.44: the Lemma 12 proof line applying
Rhin's proposition (the lemma is stated on page 10 and its proof opens
page 11), Lemma 4 and Corollary 5, Lemmas 6, 7 and 8,
Lemma 12, Theorem 3(d) with its four range ceilings and floors, the
Section 2.1 convention m ≥ 2 and the Section 8 border commentary; proofs
are consumed at printed strength, not verified. Theorem 3(b), the
exclusion this page records, is not among the statements the card lists as
checked; for this page the statement of Theorem 3 was read on the page
image of page 5 of version 1.44, and Lemma 18(a) on the page image of
page 15, statements only. The lattice computation behind Lemma 18
(3.2 seconds by the paper's account) and the external value of X_0 are
taken as printed. Theorem 3 of the journal edition was read on the page
image of its page 55, and its Lemmas 15, 17 and 18 on those of pages 62, 65
and 67, statements only. This page does not claim a verified proof or a Lean
formalization.
