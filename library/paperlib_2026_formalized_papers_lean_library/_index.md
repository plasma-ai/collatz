---
name: paperlib_2026_formalized_papers_lean_library
title: "PaperLib (2026): a collection of formalized papers and its Lean library"
desc: |
  The Lean 4 library of a public collection of research papers formalized
  in Lean, read at its commit 642cfe6 in a scan of 2026-12-06 for
  statements that the map of the linear floor and the three open kills
  could use. Statements were read as text and their standing by a walk
  over names; nothing was built. The scan found exact Lean forms of tools
  that L611 and L591 import, and no tool that the map lacks. The corpus
  consumes none of it.
tags: []
sources: []
license: Apache-2.0
created: 2026-12-06T04:26:27Z
updated: 2026-12-06T05:04:57Z
---

# PaperLib (2026): a collection of formalized papers and its Lean library

[[_index|..]]

***

`PaperLib` is the Lean 4 library of a public collection of research papers
formalized in Lean. The collection has one entry for each formalized paper,
called a work below, and the library holds the mathematics that the works
share. The collection is the public repository `google-deepmind/formal-papers`
(`https://github.com/google-deepmind/formal-papers`). The corpus read the
library at its commit `642cfe616ff9cac7357068d0bb3f4043ef4a7be6` (5 December
2026), cited as `642cfe6`, together with the collection's second library,
[[tau_ceti_contributors_2026_tauceti_lean_library/_index|TauCeti, which 37,930 modules of PaperLib import]].
No file of this source is held. A corpus page that cites a declaration gives
its full name, the path of its file inside the library and that commit.

## What the scan asked, and its answer

A scan made on 2026-12-06 put one question to the collection: does it hold a
statement that
[[../wiki/research/kills_and_linear_floor/_index|the map of the linear floor and of the three open kills]]
could use, as a tool that the map lacks or as a barrier for it. The answer is
no. The scan kept nineteen statements on record: exact Lean forms of tools
that the corpus already imports, and four statements, Roth lemmas and a zero
estimate, that give the map no tool. It answered ten questions that the map's
pages had left to a reading. No claim's standing, tier or statement moved.

## What was indexed

- **The two libraries,** by a program that read every module as text, with
  comments and strings blanked: 117,904 modules, 84,003 of them in PaperLib
  (4,542,339,759 bytes), and 5,040,168 declarations, among them 3,158,174
  theorems, 1,064,193 lemmas and 582 megatheorems. PaperLib has 3,861,995
  theorems and lemmas.
- **The works:** 27,324, each with a description and a metadata record. Most
  descriptions say what part of the paper is formalized, where the
  formalization departs from the paper, and which modules of the library hold
  it: 17,691 modules of the library are named by 9,396 works.

A **megatheorem** is a declaration made with the library's keyword
`megatheorem`: a statement with no proof term. Corpus pages call such a
statement *assumed as printed in the library*. All 582 are in PaperLib.

## What was read, and at what depth

- **The libraries, by statements.** Two pools of modules were drawn: a first
  pool of 300, by path, by name, by import closure and by patterns in the
  statements, and a second pool of 700. Ten questions, each with a fixed list
  of files, were put to separate readings of the Lean text.
- **The works, by digests.** Of the 27,324 works, 27 name the map. Those 27
  and a first round of works drawn by subject, 155 in all, were read by a
  digest of each work's description.
- **Set against the corpus.** From what was read, 104 statements in all were
  set one by one against the claims and the research pages on file. Ten of
  them came from the works, and none of those ten was kept.
- **Not looked at.** 206 modules of the second pool, drawn for two subjects in
  which nothing had been kept; 285 pooled works beyond the first round; 25 of
  34 tools that an earlier pass over the library had listed; and 233
  statements named in the eight answers that were negative, which were not
  compared one by one. A test of the search against ten statements chosen in
  advance found all ten. A blind test reached 19 of 27 files and 29 of 34
  tools.

The scan's reading list and the statements it set aside are kept with the
scan's working record and are not a source.

## How standing was read

Nothing was built: no Lean was compiled, and `#print axioms` was not run. The
standing that a corpus page gives to a statement of this library is what a
walk over names found.

- **The walk.** For a statement, the walk takes every name in the text of its
  proof term, goes to that name's declaration, and goes on from there until it
  reaches leaves. It was run first for 322 statements, the main statements of
  78 files of the library and the tools named before the scan, and then for
  each statement that the scan kept. The first run covered 5,336 declarations
  in 493 modules; its largest walk has 1,322 declarations and its median 42.
- **Its three outcomes.** *Assumed as printed*: the statement is itself a
  megatheorem (3 of the 322). *Over a megatheorem*: the walk reaches one below
  the statement (15). *Nothing found below*: the walk met no megatheorem, no
  `sorry` and no axiom (304). The megatheorems reached are three:
  `PaperLib.NumberField.matveev_reducedDegree_linearForm_log`,
  `PaperLib.NumberField.yu_padicLogarithms_sharp_bound` and
  `PaperLib.Complex.matveev_three_logs`.
- **What the walk cannot see.** It reads names in the text only. Instances,
  simp sets, the tactics `grind` and `aesop`, and notation are not seen. Where
  it guesses how a name resolves (by a declared prefix, by a matching suffix,
  by field notation, or through `to_additive`), it can add a false edge and
  does not drop one. So "nothing found below" reports a search. It is not a
  proof that nothing is assumed.
- **The libraries' own text.** Neither library declares an axiom or uses
  `native_decide`, and the word `sorry` occurs only in a linter module,
  `PaperLib.Meta.Linter.SorryStatement`. 587 modules of PaperLib import
  libraries that the index did not cover; no walk reached one of them.

**The works' metadata cannot tell proved from assumed.** Every one of the
27,324 metadata records has a `sorry` count of 0 and the same review status,
"agent-reviewed". Of the works, 27 list an axiom beyond Lean's standard three
and 31 name a megatheorem of the library; 5,256 descriptions use the word
"megatheorem", most of them to say that the work rests on none. So whether a
result of a work rests on a megatheorem is read from the library, by the walk
above, and not from the work's record.

## Read status

The corpus consumes no statement of this library: no claim's statement or
proof uses one. Where a corpus page cites a declaration by name, its statement
was read in the Lean text during the scan, and its name, path and line were
checked against the file at the commit when the page was written. No proof
was read. No rebuild and no kernel replay was made and no review of statement
fidelity is filed, so no statement of the library is accepted here as an
outside formal proof under `docs/anatomy.md` "Tiers".

The notes that cite no declaration report one reading of the files, which was
not checked against the Lean text: those on numeration in base 3/2, on Padé
approximants and Hankel determinants, on classes of words, and on rational
cycles. The note on the library's definitions of the map is of the same kind,
except that the exponent, the hypothesis and the range of the one count it
names were checked against the Lean statement.

**Terms.** The file `LICENSE` at the root of the collection's repository,
read at the commit on 6 December 2026, is the text of the Apache License,
Version 2.0. The collection's `README.md` at the same commit says, under
"License", that all code and documentation in the collection "are licensed
under the Apache License, Version 2.0". The term recorded is `Apache-2.0`.
The card quotes nothing beyond the names of declarations.

## Bears on

Every edge below is a record, not a use: no page consumes a statement of the
library.

- **The count of solutions of the unit equation.**
  [[../wiki/theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611 (tier 1) imports the count of Evertse, Schlickewei and Schmidt as published; its page records the library's Lean statement of the count, with the same constant, and the three ranges of height in its proof]].
- **Linear forms in logarithms.**
  [[../wiki/theory/g1_tower/L591_linear_forms_import_row/_index|L591 (tier 0) imports the bounds of Matveev's lineage, of Yu's and of Bugeaud and Laurent; its page records the library's Lean forms of Bugeaud and Laurent's Theorem 3 for rationals, a weaker core of Yu's bound with no Kummer condition, and the smaller constants of the library's Matveev megatheorems as a thing to check against the print]].
- **The map's next steps.**
  [[../wiki/research/kills_and_linear_floor/next_steps|Step 6 of the map's next steps, on the number of terms, is answered in the negative on the library's statements, and the question of step 1 on Roth lemmas and zero estimates is answered no]];
  [[../wiki/research/kills_and_linear_floor/number_of_terms_in_formalized_statements|the table of step 6 has 29 rows]].
- **Five notes, each a "no".**
  [[../wiki/research/kills_and_linear_floor/routes_tried|Route 13 of the map's routes, on multiplication by 3/2]];
  [[../wiki/research/spine_potential/g1_tower_kill_l527/leads/linear_contact_pole_conjecture/_index|the lead on the pole conjecture]]
  and
  [[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/pf_h2_minus_two_block_words/_index|the lead on PF-H2-minus, for Padé approximants and Hankel determinants]];
  [[../wiki/theory/g1_tower/L13568_bounded_bend_block_tape_floor/_index|L13568 (tier 0), for classes of words]];
  [[../wiki/theory/g2_divergence/b1/L83_asymptotic_size_floor/_index|L83 (tier 0), for the library's definitions of the map and the counts stated on them]];
  and
  [[../wiki/research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|the page of rational controls, for rational cycles]].
