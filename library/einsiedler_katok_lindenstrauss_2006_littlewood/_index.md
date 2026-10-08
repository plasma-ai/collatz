---
name: einsiedler_katok_lindenstrauss_2006_littlewood
title: "Einsiedler–Katok–Lindenstrauss (2006): Invariant measures and the set of exceptions to Littlewood's conjecture"
desc: |
  Higher-rank measure rigidity and the distinction between small exceptional sets and no exceptional points.
tags: []
sources: []
license: reserved
created: 2026-09-05T00:00:00Z
updated: 2026-10-08T03:40:38Z
---

# Einsiedler–Katok–Lindenstrauss (2006): Invariant measures and the set of exceptions to Littlewood's conjecture

[[_index|..]]

[[einsiedler_katok_lindenstrauss_2006_littlewood/einsiedler_katok_lindenstrauss_2006_littlewood.pdf|einsiedler_katok_lindenstrauss_2006_littlewood.pdf]]: ...

[[einsiedler_katok_lindenstrauss_2006_littlewood/theorem_1_5|theorem_1_5]]: The Littlewood exceptional set has Hausdorff dimension zero.

***

Manfred Einsiedler, Anatole Katok, and Elon Lindenstrauss, *Invariant measures
and the set of exceptions to Littlewood's conjecture*, Annals of Mathematics
**164** (2006), 513–560, [DOI](https://doi.org/10.4007/annals.2006.164.513).
The inspected edition is [arXiv:math/0612721v1](https://arxiv.org/abs/math/0612721v1),
December 22, 2006, with journal pagination. The
[primary PDF](https://arxiv.org/pdf/math/0612721v1) is publicly accessible.
The inspected version is retained unchanged. Held as
[einsiedler_katok_lindenstrauss_2006_littlewood.pdf](einsiedler_katok_lindenstrauss_2006_littlewood.pdf):
441,125 bytes. The arXiv abstract page reads "assumed 1991-2003 license"
(https://arxiv.org/abs/math/0612721v1, read 2026-10-02): arXiv's assumed
license, every other right reserved.

**Read status: claims checked for Theorem 1.3 and Corollary 1.4, p. 515,
and Theorem 1.5, p. 516**, with the definitions in Section 1.2. Their proofs
have not been verified; later results are outside this coverage.

The source connects Diophantine approximation to diagonal actions on spaces
of unimodular lattices. Its positive-entropy classification applies to
invariant ergodic probability measures for the full positive diagonal group
on `SL(k,R)/SL(k,Z)`, with `k ≥ 3`. Positive entropy for some one-parameter
subgroup of the diagonal group is a hypothesis of Theorem 1.3; without it the
classification is Margulis's Conjecture 1.1 (p. 514), which the source leaves
open. Algebraicity does not mean the full ambient invariant measure in every
dimension: Corollary 1.4 gives that stronger conclusion when `k` is prime.

The extracted [[einsiedler_katok_lindenstrauss_2006_littlewood/theorem_1_5|Theorem 1.5]]
controls the exceptional set for simultaneous multiplicative approximation.
Its relevance to Collatz is methodological: a rigidity argument can drastically
restrict exceptional behavior without eliminating every exceptional point.
A zero-dimensional set may still contain the particular point encoded by an
integer starting value.

To use this machinery for Collatz, one would first need an actual homogeneous
space model, invariance under the required diagonal group, and a justified
entropy hypothesis or substitute. The appearances of powers of two and three
in orbit formulas establish none of these interfaces. This source therefore
informs the design and limitations of a rigidity route; it supplies no
pointwise Collatz conclusion.
