---
name: chen_2005_disjoint_arithmetic_progressions
title: "Chen (2005): On disjoint arithmetic progressions"
desc: |
  Proves that pairwise disjoint residue classes with distinct moduli in
  [2, x] number at most x exp(-(1/2 - o(1)) sqrt(log x log log x)), for
  arbitrary moduli; combinatorial context for the disjoint residue classes
  and residue-class partitions of the class-transposition group CT(Z).
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-09-04T09:41:06Z
updated: 2026-10-15T23:40:39Z
---

# Chen (2005): On disjoint arithmetic progressions

[[_index|..]]

[[chen_2005_disjoint_arithmetic_progressions/chen_2005_disjoint_arithmetic_progressions.pdf|chen_2005_disjoint_arithmetic_progressions.pdf]]: ...

[[chen_2005_disjoint_arithmetic_progressions/lemma_1|lemma_1]]: States the exact fixed-parameter smooth-number estimate imported from
Canfield, Erdős and Pomerance.

[[chen_2005_disjoint_arithmetic_progressions/lemma_2|lemma_2]]: Records the imported prime-factor tail and links its complete canonical
proof.

[[chen_2005_disjoint_arithmetic_progressions/lemma_3|lemma_3]]: Proves the large-Omega estimate when every prime exponent is bounded by a
fixed integer.

[[chen_2005_disjoint_arithmetic_progressions/lemma_4|lemma_4]]: Proves the high-prime-power tail with its explicit factor three and real
cutoff endpoints.

[[chen_2005_disjoint_arithmetic_progressions/lemma_5|lemma_5]]: Proves the common-prime and common-residue pigeonholes without a squarefree
hypothesis.

[[chen_2005_disjoint_arithmetic_progressions/lemma_6|lemma_6]]: Proves the half-constant disjoint-progression bound for any fixed bound on
prime exponents.

[[chen_2005_disjoint_arithmetic_progressions/theorem|theorem]]: Removes the bounded-exponent hypothesis using high-power counting, residue
selection and uniform rescaling.

***

Yong-Gao Chen, *On disjoint arithmetic progressions*,
**Acta Arithmetica 118.2 (2005), 143–148**.
[DOI and publisher record](https://doi.org/10.4064/aa118-2-4).

## Source and scope

The canonical [six-page published
PDF](chen_2005_disjoint_arithmetic_progressions.pdf) is retained byte-for-byte.
Its physical pages 1–6 are printed pp. 143–148. The last page records receipt on
23 February 2004 and revision on 13 February 2005. All six pages were visually
read; no OCR was used for this reconstruction. The file's text layer carries no
copyright or license line; the publisher's issue listing offers the article
"Free download under CC-BY license", naming no version or license URL
(https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/118/2,
read 2026-10-02); the article's own page was not opened.

For distinct moduli $2\le m_1<\cdots<m_s\le x$, let $f(x)$ be the maximum
number of pairwise disjoint residue classes. Write
$L(c,x)=\exp(c\sqrt{\log x\log\log x})$.
Chen proves $f(x)\le x/L(1/2-o(1),x)$ for arbitrary moduli.
The precise fixed-loss statement and full proof are in the
[[chen_2005_disjoint_arithmetic_progressions/theorem|main theorem]].

This extends
[[crootiii_2003_non_intersecting_arithmetic_progressions/theorem_1|Croot’s squarefree half-constant bound]]
to all moduli, improving Croot’s unrestricted coefficient $1/6$.
The common-prime selection explains the bridge from Croot’s squarefree
argument to later methods that retain exact prime-power blocks.
It is a historical bound, not a current-best claim.
Later sharp results are separate sources.

## Complete proof map

The five additional proof components are reconstructed in full.

- [[chen_2005_disjoint_arithmetic_progressions/lemma_3|Lemma 3]] bounds integers with many prime factors counted with multiplicity,
  when every prime exponent has a fixed upper bound. The multinomial
  weight and exponential-series tail are proved explicitly.
- [[chen_2005_disjoint_arithmetic_progressions/lemma_4|Lemma 4]] counts large high-exponent parts. Its prime-exponent
  representation and reciprocal tail include all real cutoff endpoints.
- [[chen_2005_disjoint_arithmetic_progressions/lemma_5|Lemma 5]] extends a common modulus by one prime while retaining a
  controlled subfamily and residue. It allows repeated prime factors.
- [[chen_2005_disjoint_arithmetic_progressions/lemma_6|Lemma 6]] iterates the selection to obtain the half-constant upper
  bound for bounded exponents. The common product, residue, surviving
  family, first-large-prime stop and multiplicity-controlled termination
  are all explicit.
- The [[chen_2005_disjoint_arithmetic_progressions/theorem|main theorem]] removes that exponent restriction by two pigeonholes,
  Chinese remainder compatibility and a uniform change of scale.

The same-paper proof steps are complete. The imported
[[chen_2005_disjoint_arithmetic_progressions/lemma_1|Lemma 1 smooth-number theorem]]
has its exact analytic statement and canonical Canfield–Erdős–Pomerance
source link; its original analytic proof remains external.
[[chen_2005_disjoint_arithmetic_progressions/lemma_2|Lemma 2]]
links the already complete Croot proof, which is not duplicated.
Lemma 3 likewise reuses the complete elementary prime-reciprocal estimate.

## Reconstruction details

The source’s abbreviated series tail is expanded into a geometric-ratio
bound and an integral factorial estimate. Lemma 4’s strict counting
comparison is written weakly to include the endpoint one, and its
Stieltjes-integral step is replaced by an equivalent nonnegative integral
with an explicit atom convention.

Lemma 6 is presented with a stop at the first large prime, avoiding any
implicit choice of a terminal chain. The argument relies on $\Omega$,
not just $\omega$, because the same prime can be chosen repeatedly.
The final proof supplies the coprimality needed to drop the common
high-exponent part, the possible quotient modulus one, and uniformity of
the scale $x/a$. These are stated expansions of the original argument,
not author-issued errata or claims of a new result.

The older Erdős–Szemerédi bounds in the introduction are historical
context. Their separate proof is not reconstructed in this source unit.
No current-status certification, formal proof or local Lean build is
asserted here.

## Bears on

**Bears on.** Combinatorial context, not a consumed result. A class
transposition interchanges two disjoint residue classes;
[[../wiki/problems/class_transposition_groups/kourovka_21_74_ct_decidability/_index|Kourovka 21.74]]
asks whether it is decidable that an element of CT(Z) permutes a nontrivial
partition of Z into residue classes, has only finite cycles, or has none, and
[[../wiki/problems/class_transposition_groups/kourovka_18_47_three_class_transpositions/_index|Kourovka 18.47]]
asks the same kind of question of the orbits of a group generated by three
class transpositions. Chen’s theorem limits how many pairwise disjoint residue
classes with distinct moduli in $[2,x]$ there can be, so a disjoint family with
more members than that bound must repeat a modulus. It says nothing about
decidability, about the cycles or orbits of an element of CT(Z), or about
families whose moduli repeat, and no claim or lead cites the source.
