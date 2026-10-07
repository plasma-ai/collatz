---
name: juschenko_monod_2013_cantor_systems_amenable/theorem_a
title: "Theorem A: minimal Cantor systems have amenable full groups"
desc: |
  Theorem A (arXiv v3, page 1): the topological full group of any minimal
  Cantor system (T, C), the homeomorphisms of C given piecewise by powers
  of T with open pieces, is amenable; Corollary B: there are 2^{aleph_0}
  finitely generated infinite simple amenable groups.
tags: []
sources: []
created: 2026-09-09T17:51:03Z
updated: 2026-10-07T08:43:13Z
---

# Theorem A: minimal Cantor systems have amenable full groups

[[juschenko_monod_2013_cantor_systems_amenable/_index|Source digest]]

***

## Statement

Setting (page 1 of the arXiv copy). A Cantor system (T, C) consists of
the Cantor space C and a homeomorphism T of C; the system is minimal
when no proper closed subset of C is invariant under T. The topological
full group of a Cantor system is, in the paper's words, "the group of
all homeomorphisms of C which are given piecewise by powers of T, each
piece being open in C" (page 1).

Theorem A (page 1). For every minimal Cantor system (T, C), the
topological full group of (T, C) is an amenable group.

Corollary B (page 1), deduced from Theorem A with the results of
Giordano–Putnam–Skau [GPS99] and Matui [Mat06] recalled in the
introduction: finitely generated simple groups that are both infinite and
amenable exist, and there are 2^{aleph_0} pairwise non-isomorphic ones.

Theorem C (page 2), the reformulation through which Theorem A is proved:
let W(Z) be the group of all bijections g of Z for which
|g|_w := sup{|g(j) − j| : j ∈ Z} is finite. The action of W(Z) on the
finite subsets of Z admits an invariant mean that gives full weight to
the finite subsets containing 0.

## Proof and use

**Read status: claims checked; proof not verified.** The three
statements and the definitions were read on the page images of pages 1–2
of arXiv:1204.2132v3 (identified on the source digest). The proof of Theorem A
stands on page 10: Lemma 4.2 (page 9) shows that for minimal T the injective
image pi_p of the topological full group in W(Z), given by g(T^j p) =
T^{pi_p(g)(j)} p for a point p, has the ubiquitous pattern property; Lemma 4.1
(page 9) makes the stabilizers of the sets E△N locally finite; Proposition 3.3
(page 8) then yields amenability from the invariant mean of Theorem C, whose
construction is Sections 2–3. None of this was read beyond the statements. The
paper itself notes (page 1) that the statement fails for the full group of two
commuting homeomorphisms.

In the corpus,
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/odometer_full_group_boundary/_index|L526's
odometer_full_group_boundary lead]] cites Theorem A for the amenability
of the topological full group of the +1 odometer on Z_2 x Z_3, into which
it places the multiplier-1 rcwa bijections with {2,3}-smooth moduli by an
argument of its own (minimality of the odometer, clopen pieces, locally
constant exponent), and
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/gt_tarski_side/_index|the
gt_tarski_side lead]] cites it as habitat only, since its generators
scale. Cautions: the theorem needs a single homeomorphism (the paper's
own remark rules out its Z^2 analog), and the pieces must partition the
Cantor space into open sets, with the map a homeomorphism; passing
amenability to a subgroup of the full group is the standard closure
property, not a statement of this paper. No claim consumes the theorem.
