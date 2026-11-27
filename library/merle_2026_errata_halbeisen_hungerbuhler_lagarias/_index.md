---
name: merle_2026_errata_halbeisen_hungerbuhler_lagarias
title: "Merle (2026): Minor errata to Halbeisen–Hungerbühler (1997) and Lagarias (1990)"
desc: |
  Merle's unrefereed technical note (Zenodo, version 2, 2026) reports nine
  slips in Halbeisen-Hungerbuhler 1997 and twenty-one in Lagarias 1990, found
  while formalizing both papers in Lean, each with a correction backed by a
  Lean theorem or a script, and states that none invalidates a theorem. Read
  in full; no correction, Lean theorem or script checked here.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-11-25T05:16:57Z
updated: 2026-11-25T14:39:13Z
---

# Merle (2026): Minor errata to Halbeisen–Hungerbühler (1997) and Lagarias (1990)

[[_index|..]]

***

## Source and access

Eric Merle, *Minor errata to Halbeisen–Hungerbühler (1997) and Lagarias
(1990) on rational Collatz cycles, found while formalising them in Lean 4*,
technical note, version 2, November 7, 2026, Zenodo, DOI
[10.5281/zenodo.24043129](https://doi.org/10.5281/zenodo.24043129) (concept
DOI 10.5281/zenodo.23535497); version 1, of October 21, 2026, is
10.5281/zenodo.23535498, and version 2 reproduces its text unchanged with an
addendum. The record holds the note (7 pages), a Python script that re-runs
the numerical checks, and the script's recorded output. The Zenodo record,
read 2026-11-25, gives the license CC BY 4.0, and the note's header prints
"licence CC BY 4.0". The note is unrefereed. It states that its Lean
statements and proofs, its scripts and its text were written by an AI
system under the author's direction, the author being responsible for their
content.

No file of this source is held, and the card cites the edition it names
above.

## Digest and reading status

The note lists the slips found while formalizing
[[halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds/_index|Halbeisen–Hungerbühler
(1997)]] and [[lagarias_1990_rational_cycles/_index|Lagarias (1990)]] in
the folders `hh1997/` and `lagarias1990/` of Merle's repository
[one-obstruction-three-faces-lean](https://github.com/ericmerle3789/one-obstruction-three-faces-lean),
at its release v1.1 (Zenodo,
[10.5281/zenodo.23514572](https://doi.org/10.5281/zenodo.23514572)). Each
item quotes the printed text by journal page, says what is wrong and gives a
correction, backed by a Lean theorem, where a name ending in
`_printed_false` is a counterexample to the printed text, or by a script,
which the note says is not a proof. It lists nine items for
Halbeisen–Hungerbühler (H1–H9) and twenty-one for Lagarias (L1–L15 by Lean,
L16–L21 by script), and says that the list is not exhaustive.

Its §5 states that no item invalidates a theorem it formalized: every
lemma, proposition, corollary and theorem of Halbeisen–Hungerbühler, with
the §4.4 example under the hypothesis that the conjecture is verified up to
212 366 032 807 211; and every theorem of Lagarias but Theorems 3.3 and 4.3,
with the prime number theorem and the Baker–Fel'dman bound as named
hypotheses where the paper uses them, and Theorem 3.2 in the form
k ≤ (log_2 |D(v)|)^3 that its proof gives. Its §6 finds no earlier report of
any item except the two rows of Lagarias's Table 3.1, which the OEIS entries
A102280 and A102284 already correct. The version 2 addendum records that the
last claim of Halbeisen–Hungerbühler's Remark 1, the bound 1/2 for
l > 10^3, is now proved in Lean, at the repository's release v1.7, and
credits Knight's HAL preprint, the edition that
[[knight_2026_high_cycles/_index|the Knight card]] reads, for stating the
constants 1/6 and 1/2 without proof; it adds and withdraws no erratum.

What the note says about the statements the corpus reads is recorded on
[[halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds/_index|the
Halbeisen–Hungerbühler card, for equation (2), the §4.4 example and
Lemma 9]] and on
[[lagarias_1990_rational_cycles/_index|the Lagarias card, for Theorem 2.1,
the page-37 dichotomy and Corollary 2.1b]]. No corpus page consumes the
note.

The repository folders the note cites pin `leanprover/lean4:v4.34.0` in
their `lean-toolchain` files at tag v1.1. The advisory of
2026-08-02 on a Lean 4 kernel soundness defect
(https://openwall.com/lists/oss-security/2026/08/02/1) states the affected
range as all Lean 4 versions up to and including v4.31.0, with nightlies
through 2026-07-27, and the fix as nightly-2026-07-29; v4.34.0 lies outside
that range. The Lean theorems and the scripts are the author's checks,
reported and not counted: none was built or run here.

**Read status: claims checked** for the note's items, its §5 and §6 and the
addendum, read in full in version 2. The corrections
themselves were not checked, except that the Lagarias card's page image of
journal page 37 shows the denominator the note's item L1 corrects, and that
the Halbeisen–Hungerbühler author copy that card reads prints the text of
the items on journal pages 236–238.
