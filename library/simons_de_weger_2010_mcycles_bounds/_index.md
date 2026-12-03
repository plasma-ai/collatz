---
name: simons_de_weger_2010_mcycles_bounds
title: "Simons–de Weger (2010): Theoretical and computational bounds for m-cycles of the 3n+1 problem"
desc: |
  Simons-de Weger (2010, v1.44): bounds for m-cycles of the 3n+1 problem --
  the authors' revision of a refereed paper whose Lemma 12 proof consumes
  Rhin's proposition with the height-over-(u1, u2) convention.
tags: []
sources: []
license: unstated
created: 2026-07-23T19:53:05Z
updated: 2026-12-03T03:14:09Z
---

# Simons–de Weger (2010): Theoretical and computational bounds for m-cycles of the 3n+1 problem

[[_index|..]]

***

## Source

The copy's URL and retrieval date were not recorded. The copy read was
`simons_de_weger_2010_mcycles_bounds.pdf`
(266,827 bytes). The file is the authors' version 1.44 of 2010, which prints no
copyright or license statement, and no publisher page applies to it; the term is
unstated.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

John Simons and Benne de Weger, *Theoretical and computational bounds
for m-cycles of the 3n+1 problem*, v1.44 (August 31, 2010); the
first-page footnote records that version 1.3 was published as Acta
Arith. 117 (2005) 51-70, and the v1.44 read was not compared with that
published text. Rules out nontrivial m-cycles for m <= 75 (Theorem
3(b), p. 5) via linear forms in logarithms, continued fractions and
approximation lattices. Carded for its proof of Lemma 12 (statement
p. 10, proof p. 11), which applies "the Proposition on p. 160 of
[Rh]" with u0 = 0 and H = u1 = K + L > |u2| = K, so the
proposition's constant term u0 is set to 0 and its height runs over
(u1, u2) -- an application in a refereed paper, read here in the authors' later
revision, consumed by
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
