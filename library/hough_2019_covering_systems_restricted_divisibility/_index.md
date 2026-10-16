---
name: hough_2019_covering_systems_restricted_divisibility
title: "Hough–Nielsen (2019): Covering systems with restricted divisibility"
desc: |
  Proves that every covering system of congruences with distinct moduli, all
  greater than 1, has a modulus divisible by 2 or by 3, by a staged
  probabilistic sieve bounding the density of the uncovered set from below;
  technique context for the congruence-cover design of the non-lift selection
  route on L568.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:41:06Z
updated: 2026-10-07T20:53:42Z
---

# Hough–Nielsen (2019): Covering systems with restricted divisibility

[[_index|..]]

***

Hough, Robert D. and Nielsen, Pace P., Covering systems with restricted
divisibility. Duke Math. J. 168 (2019), no. 17, 3261-3295.
DOI: 10.1215/00127094-2019-0058. The arXiv record names arXiv's
non-exclusive distribution license (arXiv:1703.02133), every other right
reserved. The copy read for this card is the arXiv v2 PDF (8 August 2018).

Theorem 1 states that every distinct covering system of congruences (distinct
moduli, all greater than 1) has some modulus divisible by 2 or by 3. This is
negative progress on the Erdős-Selfridge problem of whether a distinct covering
system with all moduli odd exists, and answers a question raised in the
literature; earlier work had only shown that an odd squarefree distinct covering
system must involve at least 18 primes (Simpson-Zeilberger) or 22 primes
(Guo-Sun). The proof works probabilistically in Z/QZ with Q the lcm of the
moduli: it gives a positive lower bound for the density of the uncovered set R =
Z minus the union of the residue classes, although quantitatively it estimates
related quantities. It sieves in stages, grouping moduli by prime factors in
successive ranges: the first stage uses a Shearer-type theorem (Theorem 2),
later stages a Lovász-type theorem (Theorem 4) inside 'good' fibres modulo the
partial lcm Q_i, each stage weighted by a probability measure on Z/Q_iZ chosen
so that most fibres are good. The paper also recalls the
first author's result that the least modulus of a distinct covering system is at
most 10^16.

Source: <https://arxiv.org/abs/1703.02133v2>.

**Results.**

- Theorem 1 (p. 1 of arXiv v2): "Every distinct covering system of
  congruences has a modulus divisible by either 2 or 3."
- Density set-up (Section 2): Writes P(R) for the density of the uncovered set
  in Z/QZ and reduces Theorem 1 to a positive lower bound for that probability.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context and a possible technique, not a consumed result.
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/routes/nonlift_congruence_cover/_index|The non-lift congruence-cover route]]
on [[../wiki/theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]]
licenses anchors by residue classes modulo a certified divisor $m$ of the
period $P_k$, chooses the classes to cover $\mathbb Z/m$ and hence every offset
in $\mathbb Z/P_k$, and poses a rung-uniform cover theorem with moduli drawn
from certified orders. Its recorded designs use one modulus per rung, where
covering is a matter of taking enough classes, so Theorem 1 says nothing about
them. If a design instead used several distinct moduli, each greater than 1 and
dividing $P_k$, it would cover $\mathbb Z/P_k$ exactly when it covers
$\mathbb Z$, and Theorem 1 says it can do so only if some modulus is even or
divisible by 3 (an observation of this card); the staged sieve, which bounds
the uncovered density from below, is a possible technique for showing that a
proposed design fails to cover. The paper says nothing about orders of 2,
anchors or Collatz orbits. No claim or lead cites the source.
