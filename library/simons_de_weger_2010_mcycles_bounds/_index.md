---
name: simons_de_weger_2010_mcycles_bounds
title: "Simons–de Weger (2010): Theoretical and computational bounds for m-cycles of the 3n+1 problem"
desc: |
  Simons-de Weger (2010, v1.44): bounds for m-cycles of the 3n+1 problem --
  the authors' revision of a refereed paper whose Lemma 12 proof consumes
  Rhin's proposition with the height-over-(u1, u2) convention.
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-07-23T19:53:05Z
updated: 2026-12-05T08:51:43Z
---

# Simons–de Weger (2010): Theoretical and computational bounds for m-cycles of the 3n+1 problem

[[_index|..]]

[[simons_de_weger_2010_mcycles_bounds/simons_de_weger_2010_mcycles_bounds_journal.pdf|simons_de_weger_2010_mcycles_bounds_journal.pdf]]: ...

***

## Source

John Simons and Benne de Weger, *Theoretical and computational bounds for
m-cycles of the 3n + 1-problem*, Acta Arithmetica **117** (2005), no. 1, 51–70
(received on 4.12.2003 and in revised form on 10.11.2004, as printed on page
70); DOI [10.4064/aa117-1-3](https://doi.org/10.4064/aa117-1-3). The card
carries two editions of the paper: the journal edition, and the authors'
version 1.44 of August 31, 2010, whose first-page footnote says that version
1.3 is the one published in Acta Arithmetica.

The journal edition is the publisher's PDF, fetched from the download link on
IMPAN's page for the article
(`https://www.impan.pl/shop/en/publication/transaction/download/product/82263`):
20 pages, printed pp. 51–70 (PDF p. n is printed p. n + 50), its first page
headed "ACTA ARITHMETICA 117.1 (2005)". Held as
[simons_de_weger_2010_mcycles_bounds_journal.pdf](simons_de_weger_2010_mcycles_bounds_journal.pdf).
The file prints no copyright or license notice. IMPAN's page for the article
(https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/117/1/82263/theoretical-and-computational-bounds-for-m-cycles-of-the-3n-1-problem,
read 2026-12-05) and its page for the issue
(https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/117/1,
read 2026-12-05) offer the PDF "Free download under CC-BY license", naming no
version.

The copy of version 1.44 read was `simons_de_weger_2010_mcycles_bounds.pdf`
(266,827 bytes), 17 pages; its URL and retrieval date were not recorded. It
prints no copyright or license statement, and no publisher page applies to it;
the term is unstated.

Only the journal edition, under its open license, is held; the file of version
1.44 is not, since no license on record permits its redistribution, and the
card cites it as the edition named above.

The page numbers and constants in the digest below are version 1.44's, the
edition the corpus's pages cite, unless the journal edition is named. "The two
editions" gives the journal's page for each statement and says where the two
differ.

## The two editions

The journal edition and version 1.44 were compared on 2026-12-05. The
argument, the numbering of the statements and the plan of the sections are the
same. The two differ in the verified range they start from and in what is
computed from it.

- **Verified range** (Section 1.3; journal p. 53, v1.44 p. 3). The journal
  edition, written on November 10, 2004, has X_0 = 301 * 2^50 > 3.3889e17,
  from Roosendaal's distributed computation. Version 1.44 has
  X_0 = 5 * 2^60 > 5.7646e18, from Oliveira e Silva's.
- **Statements that read the same.** Lemma 1 (p. 53; v1.44 p. 3), Lemma 4
  (p. 57; p. 7), Corollary 5 (p. 58; p. 7), Lemmas 6 and 7 with the same
  b = 0.64576... and c_m (p. 58; p. 8), Lemma 8 (p. 59; p. 9), Lemmas 9 and
  10 (p. 60; pp. 9-10), Lemma 12 with its proof line and Corollary 13 (p. 61;
  pp. 10-11) and Lemma 14 (p. 61; p. 11). The proof of Lemma 8 has
  10^-17 K in the journal and 10^-18 K in v1.44.
- **Corollary 2** (p. 53; p. 3): K > 2.2564e8 in the journal, from q_18 and
  q_19; K > 9.0240e8 in v1.44.
- **Theorem 3** (p. 55; p. 5). Part (a) is the same. Part (b) excludes
  nontrivial m-cycles for 1 <= m <= 68 in the journal and for 1 <= m <= 75 in
  v1.44. Part (c) lists the possible (K, L) for 69 <= m <= 72 in the journal,
  five pairs with K from 5 750 934 602 875 680 to 24 454 584 384 601 569, and
  for 76 <= m <= 77 in v1.44. Part (d) starts at m >= 73 in the journal and
  at m >= 78 in v1.44. Its ceilings are the same in both: K < 1.3993 m delta^m,
  L < 0.81850 m delta^m and x_min < 339.14 m^2 delta^m up to m = 90;
  K < 1.4784 m delta^m, L < 0.86480 m delta^m and
  x_min < 5.1825e7 m^2 delta^m for 91 <= m <= 515619; K < 15.109 m delta^m,
  L < 8.8379 m delta^m and x_min < e^(6.1260 m) in the third range;
  K < 15.108 m delta^m, L < 8.8372 m delta^m and x_min < e^(6.1255 m) in the
  last; the bounds by powers of e agree too. Its floors and its last border
  differ. The journal has x_min > 3.3889e17 throughout, K > 5.2673e15 and
  L > 3.0811e15 for 73 <= m <= 90, K > 6.5470e10 and L > 3.8297e10 for
  91 <= m <= 515619, K > 2.2564e8 and L > 1.3199e8 for
  515620 <= m <= 131993764, and K > 1.7095 m, L >= m from m = 131993765.
  Version 1.44 has x_min > 5.7646e18, K > 1.1173e17 and L > 6.1715e16 for
  78 <= m <= 90, K > 7.5311e11 and L > 4.4054e11 for 91 <= m <= 515619,
  K > 9.0240e8 and L > 5.2787e8 for 515620 <= m <= 527875034, and
  K > 1.7095 m, L >= m from m = 527875035.
- **Corollary 11** (p. 60; p. 10): the same bounds on the convergent
  denominators, attached to other ranges of m. The journal has fifteen lines,
  from 2 <= m <= 19 with K > q_31 > 5.7509e15 to
  35662849 <= m <= 131993764 with K > q_18 > 2.2564e8 and m >= 131993765
  with K > 1.7095 m. Version 1.44 has seventeen, from m <= 6 with
  K > q_34 > 2.6711e17 to 312750583 <= m <= 527875034 with K > 9.0240e8 and
  m >= 527875035 with K > 1.7095 m.
- **Lemmas 15 to 18.** Lemma 15 (p. 62; p. 12) excludes 2 <= m <= 57 in the
  journal and 2 <= m <= 63 in v1.44. Lemma 16 (p. 64; p. 13) gives
  K < K_2(m) from m = 58 in the journal and from m = 64 in v1.44, up to
  m = 515619 in both. Lemma 17 (p. 65; p. 14) excludes 2 <= m <= 63 in the
  journal and 2 <= m <= 68 in v1.44. Lemma 18 (p. 67; p. 15) has no
  nontrivial m-cycle for 64 <= m <= 68, the candidates for 69 <= m <= 72 and
  those for 73 <= m <= 90 in the journal, against 69 <= m <= 75,
  76 <= m <= 77 and 78 <= m <= 90 in v1.44, with other tables.
- **Tables.** The table of k_1(m) and K_1(m) (p. 62; p. 11) agrees in the
  rows both print; the rows at the borders that X_0 sets differ (m = 27, 28,
  57, 58, 131993764 and 131993765 in the journal; 63, 64, 527875034 and
  527875035 in v1.44). The table of n(m) and A(m) (p. 63; p. 12) is the same
  but for its first row, which starts at m = 58 in the journal and at m = 64
  in v1.44. The table of j_2, J_2, k_2 and K_2 (p. 64; p. 13) agrees in the
  rows both print, at m = 64 and from m = 90 on, the row k_2(91) < 1.4784,
  K_2(91) < 2.1408e20 among them; the journal also has rows 58 and 63, v1.44
  rows 67 and 68.
- **Other text.** The journal edition has no abstract and no section of
  acknowledgements. Its first page (p. 51) has the title, with
  "3n + 1-problem" where v1.44 has "3n + 1 problem", the authors, the 2000
  Mathematics Subject Classification and a note of thanks. Section 1.1 is
  headed "Generalities" in the journal and "General" in v1.44. Section 8
  names the borders 68/69, 72/73 and 131993764/131993765 in the journal
  (p. 68) and 75/76, 77/78 and 343118772/343118773 in v1.44 (p. 16); the last
  of these is not a border of v1.44's own Theorem 3(d). The computing times
  and machines of Sections 6.2 and 7.2 differ.
- **Bibliography** (pp. 69-70; pp. 16-17). The journal has fifteen entries.
  Version 1.44 adds [OS], Oliveira e Silva's page on his verification, gives
  [Si] with volume and pages where the journal has "to appear", and gives
  another address for [Ro].
- **For the statements the corpus consumes.** The proof line of Lemma 12,
  Lemmas 4, 6 and 7 with Corollary 5, and the ceilings of Theorem 3(d) read
  the same in both editions. The entry bound K > 7.5311e11 on
  91 <= m <= 515619 and the exclusion up to m = 75 are version 1.44's only:
  the journal has K > 6.5470e10 on that range and excludes up to m = 68.

## Digest and reading status

John Simons and Benne de Weger, *Theoretical and computational bounds
for m-cycles of the 3n+1 problem*, v1.44 (August 31, 2010); the
first-page footnote records that version 1.3 was published as Acta
Arith. 117 (2005) 51-70, and "The two editions" above compares v1.44
with that published text. Rules out nontrivial m-cycles for m <= 75 (Theorem
3(b), p. 5; m <= 68 in the journal edition, p. 55) via linear forms in
logarithms, continued fractions and approximation lattices. Carded for its proof of Lemma 12 (statement
p. 10, proof p. 11), which applies "the Proposition on p. 160 of
[Rh]" with u0 = 0 and H = u1 = K + L > |u2| = K, so the
proposition's constant term u0 is set to 0 and its height runs over
(u1, u2) -- an application in a refereed paper, read in the authors' later
revision and in the journal edition, whose p. 61 prints the lemma and the same
proof line, consumed by
[[../wiki/theory/g1_tower/L328_rhin87_effective_measure/sources_and_sharpening|L328's source ledger as its third agreeing source, confirming the page
number and height convention of Rhin's measure]], which cites this
card. In g0 it is a consumed input, not
only a chain witness:
[[../wiki/theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|L116's ceiling
anatomy dissects the printed chain -- Lemma 4/Corollary 5, Lemmas 6, 7, and
12, Theorem 3(d), the champion table -- at printed strength]], and
[[../wiki/theory/g0_cycles/L119_hercher_ladder_stall/_index|L119's stall
certificate consumes printed Theorem 3(d)'s entry bound and ceiling]].
On the wall,
[[../wiki/theory/wall/adelic/L221_deep_agreement_rigidity/_index|L221's deep-agreement pin imports Theorem 3(d)'s x_min ceiling 5.1825e7 m^2 delta^m for 91 <= m <= 515619, instantiated at m = 92 as x_max(92) = 5.1825e7 * 92^2 * (log2 3)^92, as a stated hypothesis]], and [[../wiki/theory/wall/adelic/L218_adelic_dichotomy_void/_index|L218's word-repulsion corollary instantiates its literature ceiling on cycle minima from Theorem 3(d)]] -- instantiation inputs, not proof dependencies.

In g0,
[[../wiki/theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|L13501 compares its ceiling ln K < 1070 m / ln(2 + m) with Theorem 3(d)]]
and is weaker than it wherever ln(2 + m) <= 2323.
[[../wiki/theory/g0_cycles/L13550_deepest_half_crossing_ceiling/_index|L13550 compares its ceiling with Theorem 3(d) and is below the term (log2 3)^m of that theorem once ln m >= 159]].
[[../wiki/theory/g0_cycles/L13509_no_cycle_with_92_circuits/_index|L13509 takes the printed x_min ceiling of Theorem 3 at m = 92 as a stated hypothesis]],
to start a chain of finite checks, and
[[../wiki/theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_index|L13510 takes it at every m from 92 to 98]].
[[../wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499 states what Theorem 3(d) with Theorem 3(a) already gives of its conclusion]],
finiteness of the cycles with m < c ln K for every c below
1 / ln(log2 3).

Read status: claims checked — the consumed statements read against v1.44: the Lemma 12 proof line (p. 11, below the lemma's statement on p. 10: "We apply the Proposition on p. 160 of [Rh] with u0 = 0, H = u1 = K + L, and u2 = -K") by L328's source ledger for the page number, the proposition's constant term u0 (set to 0 in the application), and height convention; Lemma 4 / Corollary 5, Lemma 6, Lemma 7, Lemma 8's floor-dependent fudge, Lemma 12, Theorem 3(d) with its four range ceilings and floors, the Sec. 2.1 m >= 2 convention, and the Sec. 8 (p. 16) border commentary by L116 (_proof.md part A, constants carried as printed, two errata folded in, one of them restoring Theorem 3(d)'s printed range 91 <= m <= 515619 for the constant 1.4784; no independent verification record is retained under its `evidence/verify/`); Theorem 3(d)'s entry bound K > 7.5311e11 and ceiling 1.4784 m delta^m by L119. Proofs consumed at printed strength, not verified — L116 re-derives inline only the run-condition step (C2) and the L2/L3 fragments, and the two-log step rides Rhin's measure through Lemma 12 as printed.

The journal edition was read on 2026-12-05 for the comparison under "The two editions", statements only: its text layer in full, against the text layer of v1.44 word by word, and on its page images Section 1.3 with Lemma 1 and Corollary 2 (p. 53), the passage on Brox in Section 1.4 (p. 54), Theorem 3 (p. 55), Lemma 4 (p. 57), Corollary 5, Lemmas 6 and 7 and the constants b and c_m (p. 58), Lemma 8 (p. 59), Lemmas 9 and 10 and Corollary 11 (p. 60), Lemma 12 with its proof, Corollary 13 and Lemma 14 (p. 61), the first table and Lemma 15 (p. 62), the two tables of Section 6.2 and Lemma 16 (pp. 63-64), Lemma 17 (p. 65) and Lemma 18 with its tables (p. 67). On the side of v1.44, the title and abstract, Section 1.3 with Lemma 1 and Corollary 2, Theorem 3, Corollary 11, Lemmas 14 to 18 and the borders of Section 8 were read on its page images (pp. 1, 3, 5, 10 to 16), and its three tables of Section 6 and its bibliography in a working text of that version. No proof of the journal edition is verified.
