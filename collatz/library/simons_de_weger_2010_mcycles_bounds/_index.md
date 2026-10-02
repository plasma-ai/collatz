---
name: library/simons_de_weger_2010_mcycles_bounds
desc: |
  Simons-de Weger (2010, v1.44): bounds for m-cycles of the 3n+1 problem --
  the refereed application whose Lemma 12 proof consumes Rhin's proposition
  with the height-over-(u1, u2) convention.
tags: []
sources: []
license: unstated
created: 2026-07-23T19:53:05Z
updated: 2026-09-05T00:54:50Z
---

# library/simons_de_weger_2010_mcycles_bounds

[[library/_index|..]]

[[library/simons_de_weger_2010_mcycles_bounds/simons_de_weger_2010_mcycles_bounds.pdf|simons_de_weger_2010_mcycles_bounds.pdf]]: ...

***

## Source

[[library/simons_de_weger_2010_mcycles_bounds/simons_de_weger_2010_mcycles_bounds.pdf|simons_de_weger_2010_mcycles_bounds.pdf]] is the canonical source.

The copy's URL and retrieval date were not recorded. Held as
[simons_de_weger_2010_mcycles_bounds.pdf](simons_de_weger_2010_mcycles_bounds.pdf):
266,827 bytes, SHA-256
`974d861520e524c550e719fde5ebf5cb73234ed9fc4f5002befeee88256e99dd`. The file
is the authors' version 1.44 of 2010, which prints no copyright or license
statement, and no publisher page applies to it; the term is unstated.

## Digest and reading status

John Simons and Benne de Weger, *Theoretical and computational bounds
for m-cycles of the 3n+1 problem*, v1.44 (August 2010); published as
Acta Arith. 117 (2005) 51-70. Rules out nontrivial m-cycles for
m <= 75 via linear forms in logarithms and continued fractions. Held
for its proof of Lemma 12, which applies "the Proposition on p. 160 of
[Rh]" with free u0 and height over (u1, u2) -- a refereed published
application consumed by
[[theory/g1_tower/L328_rhin87_effective_measure/sources_and_sharpening|L328's
source ledger as its third agreeing source, confirming the page
number and height convention of Rhin's measure]], which links this
PDF directly. In g0 it is a consumed input, not
only a chain witness:
[[theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|L116's ceiling anatomy
dissects the printed chain -- Lemma 4/Corollary 5, Lemmas 6, 7, and
12, Theorem 3(d), the champion table -- at printed strength]], and
[[theory/g0_cycles/L119_hercher_ladder_stall/_index|L119's stall certificate
consumes printed Theorem 3(d)'s entry bound and ceiling]].
On the wall, [[theory/wall/adelic/L221_deep_agreement_rigidity/_index|L221's deep-agreement pin imports the m = 92 window row's ceiling x_max(92) = 5.1825e7 * 92^2 * (log2 3)^92 as a stated hypothesis]], and [[theory/wall/adelic/L218_adelic_dichotomy_void/_index|L218's word-repulsion corollary instantiates its literature ceiling on cycle minima from Theorem 3(d)]] -- instantiation inputs, not proof dependencies.

Read status: claims checked — the consumed statements read against v1.44: the Lemma 12 proof line (p. 10, "We apply the Proposition on p. 160 of [Rh] with u0 = 0, H = u1 = K + L, and u2 = -K") by L328's source ledger for the page number, free u0, and height convention; Lemma 4 / Corollary 5, Lemma 6, Lemma 7, Lemma 8's floor-dependent fudge, Lemma 12, Theorem 3(d) with its four range ceilings and floors, the Sec. 2.1 m >= 2 convention, and the Sec. 8 (p. 16) border commentary by L116 (_proof.md part A, constants carried as printed, two errata folded in, range labels re-checked against v1.44 by its fresh-context refutation pass); Theorem 3(d)'s entry bound K > 7.5311e11 and ceiling 1.4784 m delta^m by L119. Proofs consumed at printed strength, not verified — L116 re-derives inline only the run-condition step (C2) and the L2/L3 fragments, and the two-log step rides Rhin's measure through Lemma 12 as printed.
