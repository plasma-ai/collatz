---
name: library/collatz/computation
desc: |
  Collatz-like functions as computation: De Mol's tag systems
  computing the Collatz iteration and her survey of the
  solvability/unsolvability frontier for small tag systems.
tags: []
sources: []
created: 2026-07-25T02:33:00Z
updated: 2026-09-04T06:53:36Z
---

# library/collatz/computation

[[library/collatz/_index|..]]

[[library/collatz/computation/de_mol_2008_tag_systems_collatz.pdf|de_mol_2008_tag_systems_collatz.pdf]]:
De Mol (2008): a small tag system computing the Collatz function, and the
general two-way simulation between tag systems and Collatz-like functions.

[[library/collatz/computation/de_mol_2009_solvability_boundaries_tag_systems.pdf|de_mol_2009_solvability_boundaries_tag_systems.pdf]]:
De Mol (2009): survey of the boundaries of solvability and unsolvability in tag
systems, with computer-experimental results on very small tag systems.

***

## Card catalog

### de_mol_2008_tag_systems_collatz.pdf

Liesbeth De Mol, *Tag systems and Collatz-like functions*, Theoret.
Comput. Sci. 390 (2008) 92-101 (open-access full text from the Ghent
University academic bibliography, biblio.ugent.be record 436211;
17-pp. manuscript). Constructs a small tag system that computes the
iteration of the Collatz function and shows how tag systems and
Collatz-like functions simulate each other — the halting problem for
tag systems becomes a question about the iterated behavior of
Collatz-like maps. The published primary source recording the
provenance of
[[models_computation/L17_tag_system_equivalence/_index|L17's
re-derived bridge construction, whose proof remains
self-contained]].

Read status: unread — the consumed statements are the definition of the 2-tag system D (a -> bc, b -> a, c -> aaa, deletion number 2, unary encoding a^n) and its theorem that D computes the iterated Collatz shortcut, consumed by L17 as provenance only; neither has been read against the held text (the halting convention, step order, and which Collatz map the paper's theorem names are pinned by L17's own re-derivation, not by a page-cited read of De Mol), so the attribution is an open prior-art debt; the general two-way tag/Collatz-like simulation is not consumed. Proofs not verified against the paper; L17's self-contained proof carries the mathematics.

### de_mol_2009_solvability_boundaries_tag_systems.pdf

Liesbeth De Mol, *On the boundaries of solvability and unsolvability in tag
systems. Theoretical and experimental results*, arXiv:0906.3329v1 (2009; 11
pp.). Surveys older and newer results locating the frontier between decidable
and undecidable classes of tag systems (shift number, alphabet size), with
emphasis on computer experiments on very small tag systems near the boundary.
Held for the literature search that
[[models_computation/L19_immortal_tag_configurations/doors/novelty_against_the_literature/_index|L19's
novelty-against-the-literature door explicitly charges as unsearched]] — a held
input to that open door, not yet consumed grounding.

Read status: unread — no consumer; held as an input to L19's novelty-against-the-literature door, whose search (whether the failure of uniform termination of D, or any immortal configuration, is recorded in the tag-system literature) is charged as unsearched, so no statement of the survey is consumed and none has been read against the text.
