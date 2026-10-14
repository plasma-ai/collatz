---
name: kraft_monks_2010_shift_endomorphisms
title: "Kraft–Monks (2010): shift endomorphisms and Collatz quotients"
desc: |
  Continuous block maps classify quotient systems conjugate to the shortcut Collatz map.
tags: []
sources: []
license: reserved
created: 2026-09-05T00:00:00Z
updated: 2026-10-13T05:32:04Z
---

# Kraft–Monks (2010): shift endomorphisms and Collatz quotients

[[_index|..]]

[[kraft_monks_2010_shift_endomorphisms/theorem_1|theorem_1]]: The precise quotient construction and surjectivity criterion of Kraft–Monks.

***

Benjamin Kraft and Keenan Monks, *On conjugacies of the 3x+1 map induced by
continuous endomorphisms of the shift dynamical system*, Discrete Mathematics
**310** (2010), 1875–1883. [DOI](https://doi.org/10.1016/j.disc.2010.02.009).
The text read is the [author
manuscript](https://monks.scranton.edu/files/pubs/KraftMonks.pdf), whose first
page prints "Preprint submitted to Elsevier" and the date February 10, 2010. All
page references use its pagination. No explicit redistribution license was
established. The copy read was `kraft_monks_2010_shift_endomorphisms.pdf`
(172,065 bytes). The file prints no notice; the hosting site's only rights
statement is its footer "Copyright © Kenneth G. Monks", with no grant
(https://monks.scranton.edu/, read 2026-10-02).

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

**Read status: claims checked** for Theorem 1 and its definitions in
Sections 1–2, pp. 1–2. Section 3.1's proof location was checked, but its
argument was not independently verified. The later cycle theorems are not
covered by this status.

A continuous endomorphism of the one-sided binary shift is described by a
finite block rule. Transporting such a rule through the parity conjugacy
produces an endomorphism of the shortcut Collatz map on `Z_2`. The authors
then identify points having the same image and let Collatz act on the
resulting equivalence classes. [[kraft_monks_2010_shift_endomorphisms/theorem_1|Theorem 1]]
says precisely when this quotient system is conjugate to the original one:
the block-rule endomorphism must be onto. The abstract and Section 2 then
announce one infinite family of such quotients, the maps `Ψ_{M_k}` built on
the block maps `M_k` (digit sums modulo 2), each of whose classes is a
complete residue system modulo `2^{k−1}`, and cycle results built on them.

This is a useful test for a change of symbolic coordinates. A candidate
quotient needs a specified block rule, its fibers, and an actual surjectivity
argument; a finite sample of output words supplies none of these globally.
The source's convention for conjugacy here is a bijection intertwining maps.
Its dynamical domain is all of `Z_2`, and the theorem does not say that the
intertwining bijection preserves positive integers, rational origins, or
arithmetic size. Consequently an equivalent quotient can reorganize cycle
questions while leaving the arithmetic restriction that makes Collatz hard
entirely unresolved.
