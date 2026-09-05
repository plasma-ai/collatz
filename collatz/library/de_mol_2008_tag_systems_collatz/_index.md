---
name: library/de_mol_2008_tag_systems_collatz
desc: |
  De Mol (2008): a small tag system computing the Collatz function, and the
  general two-way simulation between tag systems and Collatz-like functions.
tags: []
sources: []
created: 2026-07-25T02:33:00Z
updated: 2026-09-05T00:54:50Z
---

# library/de_mol_2008_tag_systems_collatz

[[library/_index|..]]

[[library/de_mol_2008_tag_systems_collatz/de_mol_2008_tag_systems_collatz.pdf|de_mol_2008_tag_systems_collatz.pdf]]: ...

***

## Source

[[library/de_mol_2008_tag_systems_collatz/de_mol_2008_tag_systems_collatz.pdf|de_mol_2008_tag_systems_collatz.pdf]] is the canonical source.

## Digest and reading status

Liesbeth De Mol, *Tag systems and Collatz-like functions*, Theoret.
Comput. Sci. 390 (2008) 92-101 (open-access full text from the Ghent
University academic bibliography, biblio.ugent.be record 436211;
17-pp. manuscript). Constructs a small tag system that computes the
iteration of the Collatz function and shows how tag systems and
Collatz-like functions simulate each other — the halting problem for
tag systems becomes a question about the iterated behavior of
Collatz-like maps. The published primary source recording the
provenance of
[[theory/models_computation/L17_tag_system_equivalence/_index|L17's
re-derived bridge construction, whose proof remains
self-contained]].

Read status: unread — the consumed statements are the definition of the 2-tag system D (a -> bc, b -> a, c -> aaa, deletion number 2, unary encoding a^n) and its theorem that D computes the iterated Collatz shortcut, consumed by L17 as provenance only; neither has been read against the held text (the halting convention, step order, and which Collatz map the paper's theorem names are pinned by L17's own re-derivation, not by a page-cited read of De Mol), so the attribution is an open prior-art debt; the general two-way tag/Collatz-like simulation is not consumed. Proofs not verified against the paper; L17's self-contained proof carries the mathematics.
