---
name: leen_2026_gaussian_law_collatz_total_stopping_times
title: 'Leen (2026): a Gaussian law for Collatz total stopping times'
desc: |
  Zenodo preprint stating that the positive integers whose orbit reaches 1
  have a natural density h > 0 and that their total stopping times obey a
  Gaussian law around (2/log(4/3)) log n in shortcut steps. Unread here
  beyond the record's abstract; the entropy route uses it only to compare
  deadlines.
tags: []
sources:
- https://doi.org/10.5281/zenodo.23046896
license: CC-BY-4.0
created: 2026-12-02T22:38:09Z
updated: 2026-12-02T22:38:09Z
---

# Leen (2026): a Gaussian law for Collatz total stopping times

[[_index|..]]

***

## Source and access

David Leen, *A Gaussian law for Collatz total stopping times*, Zenodo
preprint, version 1, published 29 September 2026,
doi:10.5281/zenodo.23046896. The Zenodo record
(https://zenodo.org/records/23046896, read 2026-12-02) lists a PDF and its
TeX source and states the license Creative Commons Attribution 4.0
International, the term recorded here. Its notes say that the main results
are formalized in Lean 4, in a development available from the author, and
that AI assistance was used. No file of this source is held.

## Digest

From the record's abstract. Let B be the set of positive integers whose
shortcut Collatz orbit reaches 1 and τ(n) the first hitting time. The paper
states that B has a natural density h > 0 and that, for every real t, the
n in B with (τ(n) − c log n)/√(v log n) ≤ t have density h·Φ(t), where
d = log(4/3), c = 2/d, v = 2(log 3)^2/d^3 and Φ is the standard normal
distribution function. It follows that the convergent starts with
τ(n) ≥ c log n have density h/2.

## Read status

**Unread.** Only the Zenodo record and its abstract were read. Theorem 1.1,
Proposition 7.2 and Section 8, which the corpus page below cites, are not
checked against the text, and the formalization was not seen.

## Corpus use

[[../wiki/research/g2_divergence/positive_density_constant/entropy_route/s15_time_restriction|Section 15
of the entropy route converts this law to ordinary steps to compare
deadlines]]: under it, the starts reaching 1 within c log n ordinary steps
have density 0, h/2 or h as c is below, at or above 3/log(4/3). That section
is conditional on this unread source. Neither lower bound of the route uses
it.
