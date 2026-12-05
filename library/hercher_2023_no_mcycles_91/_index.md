---
name: hercher_2023_no_mcycles_91
title: "Hercher (2023): There are no Collatz m-cycles with m <= 91"
desc: |
  Hercher (2023): there are no Collatz m-cycles with m <= 91 -- the frontier
  of the Diophantine exclusion ladder at its 2023 publication.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-07-25T02:24:57Z
updated: 2026-12-05T08:16:04Z
---

# Hercher (2023): There are no Collatz m-cycles with m <= 91

[[_index|..]]

[[hercher_2023_no_mcycles_91/hercher_2023_no_mcycles_91.pdf|hercher_2023_no_mcycles_91.pdf]]: ...

***

## Source

[[hercher_2023_no_mcycles_91/hercher_2023_no_mcycles_91.pdf|hercher_2023_no_mcycles_91.pdf]] is the canonical source.

The first page's arXiv stamp reads `arXiv:2201.00406v3 [math.NT] 4 Apr 2023`, so
the file is arXiv's PDF of v3 (`https://arxiv.org/pdf/2201.00406v3`). Held as
[hercher_2023_no_mcycles_91.pdf](hercher_2023_no_mcycles_91.pdf).
The arXiv record for v3 states the Creative Commons Attribution
4.0 license (https://creativecommons.org/licenses/by/4.0/).

The journal's two-page *Corrigendum to Article 23.3.5*, by the author, is linked
from the [article
page](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.html) and
served at `https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/corrigendum.pdf`;
it prints no date, and the article page, read on 2026-11-03, labels its link
"Corrigendum, June 14 2026". The copy read was
`hercher_2023_no_mcycles_91_corrigendum.pdf` (124,287 bytes), fetched on
2026-10-22. It prints no copyright or license notice, and the article page names
none; the journal's [copyright
statement](https://cs.uwaterloo.ca/journals/JIS/), read on 2026-10-22, says that
authors retain the copyright of their papers and grant the journal "a perpetual,
royalty-free license to publish this paper in any collection of Journal papers
in any form", which names no open license.

The journal's version of record, Article 23.3.5, is served from the same
article page at `https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.pdf`:
22 pages, the first headed "Journal of Integer Sequences, Vol. 26 (2023),
Article 23.3.5" beside the journal's emblem, the last printing "Received
January 23 2022; revised version received January 24 2022, December 21 2022;
December 28 2022; March 12 2023. Published in Journal of Integer Sequences,
March 15 2023." The copy read was `hercher_2023_no_mcycles_91_journal.pdf`
(250,655 bytes), fetched on 2026-12-05. It prints no copyright or license
notice, and the article page, read on 2026-12-05, names none; the journal's
copyright statement, read again on 2026-12-05, has the wording quoted above,
every other right reserved.

Only the arXiv edition, under its open license, is held; the version of record
and the corrigendum are not, since no license on record permits their
redistribution, and the card cites them at the addresses above.

No transcription of the version of record is made: its terms are reserved,
and this card records, statement by statement, where it differs from the
arXiv text.

## Digest and reading status

Christian Hercher, *There are no Collatz m-cycles with m <= 91*,
arXiv:2201.00406v3 (2023; published J. Integer Seq. 26 (2023),
Article 23.3.5; 22 pp.). Works with the shortcut map, written C in
Definition 1 (page 1; the corpus's T, while the print's T(n_i) of
Definition 6 is a sum of reciprocals) -- the map convention is pinned
from this primary text. Extends the ladder from Simons-de Weger's
m <= 75 and Hercher's 2018 m <= 76 (page 3) to m <= 91: with K the
number of odd and L the number of even members of an m-cycle, upper
bounds on the reciprocal sums T(n_i) (Section 2) give
delta < (K+L)/K < delta + epsilon for delta = log(3)/log(2) (Theorem
16, Corollary 17, Theorem 21), the continued-fraction Lemma 22 turns
each such window into a lower bound on K, and iterating this seven
times in the proof of Theorem 23 (page 15) pushes K past Simons-de
Weger's upper bound K < 1.4784 m delta^m < 2.2 * 10^20 (page 16),
excluding every m-cycle with at most 91 local minima; the print says
these computations ran in a Sagemath worksheet in a few minutes (pages
3-4), the five-week C++ computation belonging to Corollary 29 (stated
on page 20, its proof and computing time on page 21). The most-consumed
source of the
g0 area -- [[../wiki/theory/g0_cycles/L183_hercher_thm21_repair/_index|L183's
in-tree Theorem 21 repair]],
[[../wiki/theory/g0_cycles/L119_hercher_ladder_stall/_index|L119's stall
certificate]],
[[../wiki/theory/g0_cycles/L136_q7_ladder_anatomy/_index|L136's ladder anatomy]],
the repaired conditional chain from
[[../wiki/theory/g0_cycles/L227_w92_cor5_population/_index|L227's candidate
population]] through
[[../wiki/theory/g0_cycles/L230_w92_closing_price/_index|L230's exact closing
price]] (its Corollary-5 wedge is Simons-de Weger's, not this paper's), and
[[../wiki/theory/g0_cycles/L4_conditional_cycle_length_floor/_index|L4's hardened
Corollary-29 rerun]], which needs the exact printed form. On the spine it
feeds [[../wiki/theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526's
corner-window door on band-scale gaps above m = 92]].
Theorem 23 itself, with Definition 5's local-minimum count, is consumed as
published at this card's claims-checked standing by
[[../wiki/theory/g0_cycles/L717_one_defect_uck_exclusion/_index|L717's one-defect
family exclusion]], for its actual-hit branch at m <= 91 only; the m >= 92
branch there uses none of this source.
[[../wiki/theory/g0_cycles/L13509_no_cycle_with_92_circuits/_index|L13509 takes the first row of Corollary 24's Table 1 as printed in v3 as a stated hypothesis]],
K >= 7.76 * 10^19 for m <= 98, against a ceiling on K at m = 92 that it
derives from finite checks; the version of record prints the same row
(page 16).
[[../wiki/theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_index|L13510 takes the same row for every m from 92 to 98, and Theorem 23 for m <= 91, as stated hypotheses]].

The journal's corrigendum finds an error in the derivation of the individual
inequalities T(n_{m−m2+1+ℓ}) < 3/(2^v − 1)^δ in the proof of Theorem 21 (the
bottom of the journal version's page 14), the step
[[../wiki/theory/g0_cycles/L183_hercher_thm21_repair/_index|L183]] (A) records
as unjustified, and proves instead the aggregate bound
T(n_{m−m2+1}) + Σ_{i=m−m2+2}^{m} T(n_i) < 3/(2^v − 1) + 3(m2 − 1)/(2^v − 1)^δ
that the proof uses later. It takes the window of m2 consecutive local minima
whose sum is maximal, so that, with Lemma 20 at the pair entering the window,
the chain x_{i+1} < δ x_i closes around the window for x_i = log_2(n_i + 1),
and then maximizes a convex sum over the region that Lemmas 8 and 20 and the
sum condition cut out. Its text calls the maximized sum "this sum" right after
displaying both the sum of the x_i and the sum of the k_i; the closing step
needs the sum of the x_i, since a window maximal for the sum of the k_i does not
support it, as
[[../wiki/theory/g0_cycles/L183_hercher_thm21_repair/_index|L183's part-A
witness, whose window is k-maximal, shows]]. With that reading the argument
proves Theorem 21 as printed, and
[[../wiki/theory/g0_cycles/L183_hercher_thm21_repair/_index|L183's part C
re-derives it at proof level]]. The all-m row of Corollary 24's Table 1, the
cycle floor the corpus consumes, comes in the print from the m-independent
statement it cites, not from Theorem 21 (proof of Corollary 24, page 16), so
the corrigendum leaves it untouched.

Two misprints in the proof text leave the results unchanged; both are in the
arXiv v3 text (pages 14 and 15) and in the LaTeX source the JIS article page
serves, read on 2026-11-03. The last display in the proof of Theorem 21 bounds
the complement by (97(m − m2) + 1)/(54 X_0), where Theorem 14 and the statement
give (97(m − m2) + 73)/(54 X_0). The last round in the proof of Theorem 23
prints the width δ + 1.11 · 10^−43, while the printed formula at the sixth
round's K = 205632218873398596256 gives 1.2297... · 10^−43; that width yields
the same K > 7.94 · 10^21, as
[[../wiki/theory/g0_cycles/L183_hercher_thm21_repair/_index|L183's evidence,
which re-runs the round from the formula, shows]].

Read status: claims checked — Theorem 21 read at proof level against both the arXiv v3 and the JIS version of record (its printed proof found broken at the window-minima step and repaired as Theorem 21' on L183, whose evidence re-runs the seven printed calibration rounds exactly, and its printed statement proved there in part C along the journal corrigendum), its inventory [H] Lemma 8, Lemma 20, Remark 7, Theorem 14, Theorem 16 and Lemma 22 each read at proof level there (Lemma 22 re-implemented in L183's evidence), and Definition 4, Corollary 19, Theorem 23, Corollary 24 Table 1, Corollary 29 and Remark 31 read against both texts on L4's proof page with the load-bearing constants cross-checked by two independent extractions; the computational corollaries (19, 24, 29) are consumed as printed statements with their computer proofs unverified (C++ programs for Corollaries 19 and 29, a Sagemath worksheet resting on Theorem 21, Corollary 19 and the cited m-independent bound for Corollary 24; the Corollary 29 program is recorded defective as a certifier), so the card stops short of proof verified. The introduction of v3 prints, in the paragraph after Definition 5, that Simons and de Weger proved m >= 68 for every nontrivial cycle. That m >= 68 is itself off by one under the paper's convention for the 2010 update, where m >= 76 means that m <= 75 is excluded: the published Simons-de Weger edition excludes m <= 68, as [[../wiki/problems/collatz/no_nontrivial_cycles/claims/2005_01_01_simons_de_weger|its claim page]] records. The journal's corrigendum was read clause by clause on its two page images on 2026-10-22; its argument is re-derived at proof level, author-recorded, as L183's part C.

The JIS version of record is not held. It was compared with v3 on 2026-12-05
over all 22 pages of both: by their text layers, word by word, and by matching
the printed lines of the two as images, with every place where either method
found a difference read on the page images of both. The title, the abstract,
the section headings, the numbers of the items, the bibliography and the
lines on the subject classification and keywords are the same, and so is the
wording of every numbered item but those named here. The two differ in these
places and in no other:

- Page 1: the version of record has the journal's heading where v3 has the
  arXiv stamp, and gives the author's department as "Abteilung für Mathematik
  und ihre Didaktik" where v3 has "Institut für Mathematik".
- Definition 4 (page 2): X_0 = 695 * 2^60 in the version of record,
  704 * 2^60 in v3, as L4's proof page records.
- Corollary 19 (page 12): the version of record assumes X_0 >= 695 * 2^60
  and bounds (K + L)/K above by delta + (1/(K * 3 log 2)) * (7/5) * m /
  (695 * 2^60); v3 assumes X_0 >= 704 * 2^60 and has delta +
  (1/(K * 3 log 2)) * m / (704 * 2^60), without the factor 7/5. In its proof
  the target for the average T(n_i) is (7/5)/(695 * 2^60) against
  1/(704 * 2^60), and the program considers partial sums of up to 36
  consecutive summands against 60.
- Proof of Theorem 23 (page 15): "X_0 = 695 * 2^60, about 8 * 10^20" against
  "704 * 2^60, about 8.1 * 10^20". The statement of Theorem 23 and the seven
  printed rounds are the same.
- Corollary 24, Table 1 (page 16). The version of record has the rows
  (m, K) = (98, 7.76 * 10^19), (117, 2.74 * 10^19), (276, 4.68 * 10^18),
  (3079, 3.97 * 10^17), (12055, 1.30 * 10^17), then (948987, 4.30 * 10^15),
  (1.14 * 10^6, 3.81 * 10^15), then (1.33 * 10^9, 1.64 * 10^12),
  (1.54 * 10^9, 8.90 * 10^11), (9.46 * 10^9, 1.37 * 10^11), and for all m
  7.20 * 10^10. In v3 the rows after the second are (369, 4.64 * 10^18),
  (4366, 3.97 * 10^17), (17096, 1.30 * 10^17), then (802380, 5.26 * 10^15),
  (1.07 * 10^6, 4.78 * 10^15), then (1.89 * 10^9, 1.64 * 10^12),
  (2.18 * 10^9, 8.90 * 10^11), (1.34 * 10^10, 1.37 * 10^11). The first two
  rows and the all-m row are the same. The proof says that the first three
  lines follow from Theorem 21 in the version of record, the first two in v3.
- Page 22: the version of record ends with the sequences concerned (A006577
  and A025586), the dates of receipt and publication and a link to the
  journal's home page.

Corollary 29, Theorem 21 with its proof, and the two misprints recorded above
are the same in both. The breaks after pages 1 to 5 fall a few lines earlier
in the version of record, whose heading takes room on page 1; from the break
after page 6 on they fall at the same lines. Three numbered items so begin on
another page: Definition 1 (page 1
of v3, page 2 of the version of record), Definition 5 (page 2, page 3) and
Lemma 8 (page 4, page 5). Every other numbered item, Table 1 and every section
heading begins on the same page in both. Every page locator and constant on
this card is v3's.

## Outside formalizations

Three outside Lean developments state the conclusion of Theorem 23, two of
them from Simons and de Weger's results taken as hypotheses. Each was read on
2026-11-25 at its statement files and README; none was built, replayed or
audited here, and no corpus Lean module adapts any of them. They
are their authors' and, for the first, the registry's checks, reported here
and not counted: the read status above is unchanged.

- Hamed Sadeghi, Moritz Firsching and Goran Žužić,
  [collatz-mcycles-lean](https://github.com/hamsade-google/collatz-mcycles-lean)
  (Apache-2.0). It is the development of
  [[../wiki/problems/collatz/no_nontrivial_cycles/claims/2026_11_15_sadeghi_firsching_zuzic|their
  pending claim page, which reaches this paper's rung by another route]].
  `CollatzMCycles.not_isMCycle_of_le_91_of_barina` states, for
  the shortcut map and an `IsMCycle m n` that says n > 0 lies on a cycle of
  some period p with p distinct members and exactly m local minima, that if
  every 1 ≤ k ≤ 2^71 reaches 1 under the ordinary map (hypothesis `hB`, the
  range of
  [[barina_2025_improved_verification_limit/section_6|Barina's published
  verification]]), no `IsMCycle m n` with m ≤ 91 and n > 2 holds. Beside it
  `CollatzMCycles.Diophantine.terminal` states that for K ≥
  2438425051595107335801557824 and every L the form (K + L) log 2 − K log 3
  is never strictly between 0 and 100 · 2^(1 − K/2^68). Its metadata says the
  route is independent of this paper's: a rotation of the cycle, a lower
  bound on every local minimum, a 2-adic reduction and a chain of
  continued-fraction steps checked by the kernel, with `terminal`, proved
  from Mathlib by multipoint Padé approximants, in place of
  [[rhin_1987_pade_effective_measures/proposition|Rhin's measure]] and of
  this paper's finite search; that an AI coding agent, Gemini, wrote most
  of the Lean proofs under the first author's direction; and that a range
  m ≤ 100 in an accompanying write-up, not found, rests on `native_decide`
  and is not part of the submission. The Palomar registry holds it as
  PALOMAR-2026-11-15-000008, version 1 (Sadeghi alone) registered
  2026-11-15 and version 2 (all three) 2026-11-16, at the repository's
  commits of 2026-11-15, recording a comparator check of six statements
  against a challenge file that imports only Mathlib, with the nanoda and
  con-ron checkers, the permitted axioms `propext`, `Quot.sound` and
  `Classical.choice`, the trust level "high" and an automated review
  "neutral" with no warnings; its provenance entry calls the development an
  independent proof of this paper's theorem, with the 2026 corrigendum. The
  `lean-toolchain` file pins `leanprover/lean4:v4.35.0`.
- Justin Alick's `Collatz.hercher_theorem`, in the development of
  [[../wiki/problems/collatz/no_nontrivial_cycles/claims/2026_09_28_alick|Alick's
  m ≤ 101 claim page]], states that if every 0 < n ≤ 695 · 2^60 reaches 1
  and Simons and de Weger's Lemma 12 holds on every nontrivial cycle (its
  `RhinBound`), every nontrivial cycle has at least 92 local minima. Its
  README says it formalizes this paper's method with the corrigendum, taking
  the ceiling on K from Lemma 12 rather than from Simons and de Weger's
  Theorem 3. The `lean-toolchain` file pins `leanprover/lean4:v4.35.0-rc3`.
- Azad and Shastri L. Nimmagadda's `Collatz.Hercher.hercher_m_ge_92`, in
  the development of
  [[../wiki/problems/collatz/no_nontrivial_cycles/claims/2026_10_03_azad_nimmagadda|their
  m ≤ 92 claim page]], states the same conclusion from verification up to
  695 · 2^60 and two hypotheses restating Simons and de Weger's Theorem 3 in
  version 1.44. Its README calls it a proof of the corrected result. The
  `formal/lean-toolchain` file pins `leanprover/lean4:v4.34.1`.

The advisory of 2026-08-02 on a Lean 4 kernel soundness defect
(https://openwall.com/lists/oss-security/2026/08/02/1) states the affected
range as all Lean 4 versions up to and including v4.31.0, with nightlies
through 2026-07-27, and the fix as nightly-2026-07-29; none of the three pins
lies in that range.
