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
updated: 2026-10-07T22:28:32Z
---

# Simons–de Weger (2010): Theoretical and computational bounds for m-cycles of the 3n+1 problem

[[_index|..]]

[[simons_de_weger_2010_mcycles_bounds/simons_de_weger_2010_mcycles_bounds.pdf|simons_de_weger_2010_mcycles_bounds.pdf]]: ...

***

## Source

[[simons_de_weger_2010_mcycles_bounds/simons_de_weger_2010_mcycles_bounds.pdf|simons_de_weger_2010_mcycles_bounds.pdf]] is the canonical source.

The copy's URL and retrieval date were not recorded. Held as
[simons_de_weger_2010_mcycles_bounds.pdf](simons_de_weger_2010_mcycles_bounds.pdf):
266,827 bytes. The file is the authors' version 1.44 of 2010, which prints no
copyright or license statement, and no publisher page applies to it; the term is
unstated.

## Digest and reading status

John Simons and Benne de Weger, *Theoretical and computational bounds
for m-cycles of the 3n+1 problem*, v1.44 (August 31, 2010); the
first-page footnote records that version 1.3 was published as Acta
Arith. 117 (2005) 51-70, and the held v1.44 was not compared with that
published text. Rules out nontrivial m-cycles for m <= 75 (Theorem
3(b), p. 5) via linear forms in logarithms, continued fractions and
approximation lattices. Held for its proof of Lemma 12 (statement
p. 10, proof p. 11), which applies "the Proposition on p. 160 of
[Rh]" with u0 = 0 and H = u1 = K + L > |u2| = K, so the
proposition's constant term u0 is set to 0 and its height runs over
(u1, u2) -- an application in a refereed paper, read here in the authors' later revision, consumed by
[[../wiki/theory/g1_tower/L328_rhin87_effective_measure/sources_and_sharpening|L328's
source ledger as its third agreeing source, confirming the page
number and height convention of Rhin's measure]], which links this
PDF directly. In g0 it is a consumed input, not
only a chain witness:
[[../wiki/theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|L116's ceiling anatomy
dissects the printed chain -- Lemma 4/Corollary 5, Lemmas 6, 7, and
12, Theorem 3(d), the champion table -- at printed strength]], and
[[../wiki/theory/g0_cycles/L119_hercher_ladder_stall/_index|L119's stall certificate
consumes printed Theorem 3(d)'s entry bound and ceiling]].
On the wall, [[../wiki/theory/wall/adelic/L221_deep_agreement_rigidity/_index|L221's deep-agreement pin imports Theorem 3(d)'s x_min ceiling 5.1825e7 m^2 delta^m for 91 <= m <= 515619, instantiated at m = 92 as x_max(92) = 5.1825e7 * 92^2 * (log2 3)^92, as a stated hypothesis]], and [[../wiki/theory/wall/adelic/L218_adelic_dichotomy_void/_index|L218's word-repulsion corollary instantiates its literature ceiling on cycle minima from Theorem 3(d)]] -- instantiation inputs, not proof dependencies.

Read status: claims checked — the consumed statements read against v1.44: the Lemma 12 proof line (p. 11, below the lemma's statement on p. 10: "We apply the Proposition on p. 160 of [Rh] with u0 = 0, H = u1 = K + L, and u2 = -K") by L328's source ledger for the page number, the proposition's constant term u0 (set to 0 in the application), and height convention; Lemma 4 / Corollary 5, Lemma 6, Lemma 7, Lemma 8's floor-dependent fudge, Lemma 12, Theorem 3(d) with its four range ceilings and floors, the Sec. 2.1 m >= 2 convention, and the Sec. 8 (p. 16) border commentary by L116 (_proof.md part A, constants carried as printed, two errata folded in, one of them restoring Theorem 3(d)'s printed range 91 <= m <= 515619 for the constant 1.4784; no independent verification record is retained under its `evidence/verify/`); Theorem 3(d)'s entry bound K > 7.5311e11 and ceiling 1.4784 m delta^m by L119. Proofs consumed at printed strength, not verified — L116 re-derives inline only the run-condition step (C2) and the L2/L3 fragments, and the two-log step rides Rhin's measure through Lemma 12 as printed.

Disclosure (2026-10-07): the Lemma 12 proof line was relocated from
p. 10 to p. 11 (the lemma's statement is on p. 10), the standing of
that line was restated from a refereed published application to an
application in a refereed paper read here in the authors' later
revision v1.44, which is not the published text, and the L221 hook's
m = 92 window row was restated as Theorem 3(d)'s 91 <= m <= 515619
range ceiling instantiated at m = 92; L328's source ledger and L221
now follow the corrected reading.
