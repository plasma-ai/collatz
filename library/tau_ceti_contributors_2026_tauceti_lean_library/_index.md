---
name: tau_ceti_contributors_2026_tauceti_lean_library
title: "Tau Ceti contributors (2026): the Lean library TauCeti"
desc: |
  The second Lean 4 library of a public collection of formalized papers,
  read at its commit of 19 November 2026 together with the collection's
  library PaperLib, in a scan of 2026-12-06. It has no megatheorem. Two
  Roth lemmas of it are cited on the map of the floor and the kills, as
  statements that do not give the first step for two marked gaps. The
  corpus consumes nothing of it, and nothing was built.
tags: []
sources: []
license: Apache-2.0
created: 2026-12-06T04:26:27Z
updated: 2026-12-06T05:04:57Z
---

# Tau Ceti contributors (2026): the Lean library TauCeti

[[_index|..]]

***

`TauCeti` is a Lean 4 library by "The Tau Ceti contributors" (the public
repository `TauCetiProject/TauCeti`,
`https://github.com/TauCetiProject/TauCeti`), the second
library of the public collection of formalized papers whose first library is
[[paperlib_2026_formalized_papers_lean_library/_index|PaperLib, on whose card the scan that read both is described]].
The corpus read it at its commit `d91980bdc255e6e50506be147ad9bcb88eb9fcc0`
(19 November 2026). No file of this source is held. A corpus page that cites
a declaration gives its full name, the path of its file inside the library
and that commit.

**Terms.** The Lean files of the library print, in their head, a copyright
line of 2026 for "The Tau Ceti contributors" and the notice "Released under
Apache 2.0 license as described in the file LICENSE". It was read in
`TauCeti/NumberTheory/DiophantineApproximation/Roth/IndexEstimate.lean` at
the commit. The file `LICENSE` at the root of the repository, read at the
same commit on 6 December 2026, is the text of the Apache License, Version
2.0. The term recorded is `Apache-2.0`.

## What was read

- **Indexed.** The checkout at the commit has 33,923 Lean files. 33,901 of
  them form the library, 394,905,482 bytes with 360,372 theorems and lemmas,
  and were indexed with PaperLib by the same program. The other 22 lie
  outside the library and were not indexed.
- **No megatheorem.** The library has no declaration made with the keyword
  `megatheorem`, declares no axiom, and has no `sorry` and no
  `native_decide`.
- **Read.** The library was read in the same scan as PaperLib and in the
  same way: statements as text, and standing by a walk over the names in a
  proof term's text, with nothing built. What that walk cannot see is said on
  the card of PaperLib. In one of the ten readings of the Lean text that the
  scan made, 393 files of this library were not read.

**A name does not say which library holds a file.** Files of PaperLib also
declare in the namespace `TauCeti`: the Lean statement of the count that L611
imports, `TauCeti.evertseSchlickeweiSchmidt_unitEquation_bound_aux`, is in a
file of PaperLib. The path decides.

## Read status

The corpus consumes no statement of this library. The two statements below
were read as statements in the Lean text during the scan, and their names,
paths and lines were checked against the files at the commit when the pages
that cite them were written. No proof was read. No rebuild and no kernel
replay was made, so neither is accepted here as an outside formal proof under
`docs/anatomy.md` "Tiers".

## Bears on

[[../wiki/research/kills_and_linear_floor/next_steps|Step 1 of the map's next steps asks whether the first step of the argument for one marked gap has a form with two gap variables; the page records that two Roth lemmas of this library do not supply it]]:

- `TauCeti.weightedIndex_le_of_logHeight_le`, in
  `TauCeti/NumberTheory/DiophantineApproximation/Roth/IndexEstimate.lean`
  (line 390), a Roth lemma in any number of variables;
- `MvPolynomial.formIndex_le_of_degree_ratio`, in
  `TauCeti/NumberTheory/DiophantineApproximation/Subspace/GeneralizedRothLemma.lean`
  (line 82), a Roth lemma for blocks of variables.

Each bounds an index, an order of vanishing, and gives no lower bound for a
value at a prescribed point. Each is a Lean statement, with nothing assumed
found under it by a walk over the names in its proof terms' text (177 and 261
declarations walked; no instance, simp set or tactic search is seen; nothing
was built). The edge is a record, not a use.
