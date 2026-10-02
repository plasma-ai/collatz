---
name: library/juschenko_monod_2013_cantor_systems_amenable
title: "Juschenko–Monod (2013): topological full groups are amenable"
desc: |
  Juschenko–Monod (2013): Theorem A, the topological full group of any
  minimal Cantor system is amenable, proved through an invariant mean on
  the finite subsets of Z for the piecewise-translation group W(Z);
  Corollary B gives the first finitely generated infinite simple amenable
  groups. Read in arXiv:1204.2132v3; cited as tier-0 literature context on
  L526's odometer full-group boundary and Tarski-side leads, and consumed
  by no claim.
tags: []
sources: []
license: reserved
created: 2026-09-09T17:51:03Z
updated: 2026-09-09T19:05:06Z
---

# Juschenko–Monod (2013): topological full groups are amenable

[[library/_index|..]]

[[library/juschenko_monod_2013_cantor_systems_amenable/juschenko_monod_2013_cantor_systems_amenable.pdf|juschenko_monod_2013_cantor_systems_amenable.pdf]]: ...

[[library/juschenko_monod_2013_cantor_systems_amenable/theorem_a|theorem_a]]: Theorem A (arXiv v3, page 1): the topological full group of any minimal
Cantor system (T, C), the homeomorphisms of C given piecewise by powers
of T with open pieces, is amenable; Corollary B: there are 2^{aleph_0}
finitely generated infinite simple amenable groups.

***

## Source and access

Kate Juschenko and Nicolas Monod, *Cantor systems, piecewise translations and
simple amenable groups*, Annals of Mathematics (2) **178** (2013), no. 2,
775–787. DOI
[10.4007/annals.2013.178.2.7](https://doi.org/10.4007/annals.2013.178.2.7)
(Crossref). Preprint arXiv:1204.2132, first posted 10 April 2012. The inspected
copy is the third and last arXiv version (`https://arxiv.org/pdf/1204.2132v3`,
stamped "arXiv:1204.2132v3 [math.GR] 29 Apr 2012"). Held as
[juschenko_monod_2013_cantor_systems_amenable.pdf](juschenko_monod_2013_cantor_systems_amenable.pdf):
171,803 bytes, SHA-256
`031fb3d1fa32a9dc07f55a88ee3f472dafa2547298ccfa30e7b6924519ae572e`. The arXiv
record names arXiv's non-exclusive distribution license (arXiv:1204.2132),
every other right reserved. It has 10 pages with a reliable text layer; the
statements below were nevertheless read on the page images, and page numbers
are the arXiv copy's. The Annals version of record (13 journal pages) was not
inspected. The pages read carry no printed usage notice.

## Digest and reading status

Definitions (page 1). A Cantor system (T, C) is a homeomorphism T of the
Cantor space C; it is minimal if T admits no proper invariant closed
subset. The topological full group of (T, C) is the group of all
homeomorphisms of C which are given piecewise by powers of T, each piece
being open in C; it is countable and, by Giordano–Putnam–Skau, a complete
invariant of flip-conjugacy. The introduction recalls Matui's results --
the commutator subgroup of the topological full group is simple for any
minimal Cantor system, and is finitely generated if and only if (T, C) is
conjugate to a minimal subshift -- and the Grigorchuk–Medynets conjecture
that the topological full group is amenable, which Theorem A confirms.

[[library/juschenko_monod_2013_cantor_systems_amenable/theorem_a|Theorem A]]
(page 1): the topological full group of any minimal Cantor system is
amenable. The same page remarks that the statement fails as soon as two
commuting homeomorphisms are allowed (Elek–Monod). Corollary B (page 1):
there exist finitely generated simple groups that are infinite amenable,
and 2^{aleph_0} non-isomorphic ones, by combining Theorem A with the
Giordano–Putnam–Skau and Matui results. The method (pages 1–2): W(Z) is
the group of bijections g of Z with |g|_w = sup_j |g(j) − j| finite; the
topological full group of a minimal Cantor system embeds in W(Z) by
identifying a T-orbit with Z (the homomorphism pi_p defined by
g(T^j p) = T^{pi_p(g)(j)} p, injective when the orbit of p is dense, page
9); and Theorem C (page 2) states that the W(Z)-action on the collection
of finite sets of integers admits an invariant mean giving full weight to
the collection of sets containing 0. Section 2 builds the L^2 functions
f_n on the Bernoulli space {0, 1}^Z behind Theorem C, Section 3 turns the
mean into amenability criteria (Lemma 3.1, Proposition 3.3), and Section 4
proves Theorem A on page 10 from Lemma 4.2 (for minimal T the image of
pi_p has the ubiquitous pattern property), Lemma 4.1 (the stabilizers of
the sets E△N are then locally finite) and Proposition 3.3. No proof is
reproduced here.

The corpus cites the paper on research pages only, as tier-0 literature
context, and no claim consumes it.
[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/odometer_full_group_boundary/_index|L526's
odometer_full_group_boundary lead]] cites Theorem A as its theorem of
record and adds its own argument that the +1 map on Z_2 x Z_3 is a
minimal Cantor odometer and that every multiplier-1 rcwa bijection with
{2,3}-smooth moduli is a piecewise power of it on clopen pieces, so that
the piecewise-translation stratum of CT_{2,3}(Z) is amenable; its upgrade
condition is the half-page check of that embedding, and what Theorem A
asks of the check is the paper's definition -- a homeomorphism of the
Cantor space given piecewise by powers of the odometer on open pieces
(finitely many open pieces partitioning a compact space are clopen, so
the lead's clopen wording is the same condition). The
[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/gt_tarski_side/_index|gt_tarski_side
lead]] cites the paper as the habitat of the technology for the open
question of where Kohl's three-involution group sits on the Tarski line,
restates Corollary B through Matui's simplicity and finite-generation
results, and records that the theorem does not decide that group, whose
generators scale; it labels the technique "extensive amenability", a term
that does not occur in this paper and belongs to the later
Juschenko–Matte Bon–Monod–de la Salle work the lead cites beside it.
[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/banach_tarski_gating_protocol/_index|The
Banach–Tarski gating protocol]] names the theorem as the habitat argument
of its admissibility filter and not as a citation for the printed
generators;
[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/_index|the
L526 leads index]] summarizes both leads; and
[[research/wall/foundations/no_affine_linearization_l66/leads/aadic_duality_orbit_transport/_index|L66's
aadic_duality_orbit_transport lead]] refers to the odometer lead's
Juschenko–Monod reading as the amenability half of its capacity fence.

**Read status: claims checked.** The definitions of Cantor system,
minimality and topological full group, Theorem A and Corollary B (page 1)
and Theorem C (page 2) were read clause by clause on the page images of
the arXiv copy; the embedding pi_p, Lemma 4.2 and the proof of Theorem A
(pages 9–10) were located in the text layer and read for their statements
only. No proof is verified, and the Annals version of record is unread.
The corpus's paraphrases of Theorem A and Corollary B agree with the
print; the minimality and embedding arguments on the odometer lead are
the lead's own and are not checked here.

## Extracted result

- [[library/juschenko_monod_2013_cantor_systems_amenable/theorem_a|Theorem A: minimal Cantor systems have amenable full groups]].
