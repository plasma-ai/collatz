---
name: research/models_computation/arithmetic_frieze/source_scope
title: "Source scope for arithmetic exchange constructions"
desc: "Selected frieze theorem hypotheses, explicit LP mutation rules, and a conditional Laurent input with no imported cycle conclusion."
tags: []
sources: []
created: 2026-10-27T09:20:01Z
updated: 2026-10-27T09:20:01Z
---

# Source scope for arithmetic exchange constructions

***

The [[../library/gunawan_schiffler_2020_frieze_vectors/_index|Gunawan--Schiffler source record]]
identifies the published article and arXiv:1806.00940v3. Selected reading
uses the TeX text of that version: the coefficient convention in Section
2, Proposition 3.4, Lemma 4.1 and Theorem 4.2. This is textual access,
not a new visual inspection or a complete reconstruction of its external
cluster-category and surface dependencies.

The cluster algebras in that paper have trivial coefficients. Proposition
3.4 characterizes a frieze vector at an acyclic seed by all its exchange
divisibilities, with the nonzero hypotheses of the surrounding definition.
Lemma 4.1 concerns a positive integral affine type A frieze and a cluster
whose regular variables all have value 1; mutation at a maximum greater
than 1 strictly lowers that value, and a newly regular variable has value
1. Theorem 4.2 iterates this construction to a unit cluster. Its geometric
hypotheses and coefficient convention do not hold for the weighted LP
objects here. No global positivity, unitary-frieze theorem, or terminal
transfer is imported from that source.

The LP definitions and mutation rules used in the explicit construction
are those in Sections 2 and 3 of Thomas Lam and Pavlo Pylyavskyy,
[Laurent phenomenon algebras, arXiv:1206.2611v3](https://arxiv.org/html/1206.2611v3).
The rules needed for the finite construction are stated in L5620's proof
and checked directly. The freezing convention in Section 3.5 treats
frozen-variable monomials as coefficient units and retains the exchange
Laurent polynomials; dropping those normalizers can change a numerical
specialization of a rank-two slice.

The unbounded enlarged-integrality assertion assumes the following
interface: every cluster variable is Laurent over Z[m] in the variables
of every reachable seed. The source's Theorem 5.1 and its caterpillar
proof give the advertised general Laurent property. The theorem and
proof were inspected, but their full external dependency chain was not
re-derived here. Consequently the enlarged conclusion is kept conditional
on that interface. None of L5620--L5625 uses it as an unexamined premise.
Laurentness alone supplies no positivity theorem.

Theorem 1.1 of Lam and Pylyavskyy,
[Linear Laurent phenomenon algebras, arXiv:1206.2612v2](https://arxiv.org/html/1206.2612v2),
concerns unweighted directed graphs with independent constant coefficients.
Its discussion of weighted and dependent coefficients does not grant the
specialized mX_(i-1)+1 classification used here. The finite pattern is
therefore derived explicitly, not attributed to that theorem.

These source distinctions determine the proof obligations: direct finite
exchanges are author mathematics; global enlarged Laurentness is an explicit
conditional input; affine type A unitarity is an inapplicable comparison.
No source theorem supplies the missing positive integer native decoder.
