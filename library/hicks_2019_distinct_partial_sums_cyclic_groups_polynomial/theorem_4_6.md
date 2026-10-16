---
name: hicks_2019_distinct_partial_sums_cyclic_groups_polynomial/theorem_4_6
title: "Theorem 4.6: Alspach's conjecture holds for prime n = p and subsets of size p - 3"
desc: |
  The size p - 3 case of Alspach's conjecture in Z_p, by an explicit
  construction from graceful permutations and rotational sequencings,
  completing the near-full range together with the known sizes p - 1 and
  p - 2.
created: 2026-09-18T15:52:00Z
updated: 2026-10-08T14:29:35Z
---

***

## Statement

**Theorem 4.6** (p. 15): "Alspach's Conjecture holds in the case when $n=p$
is prime and $k=p-3$." (Conjecture 1.1, p. 2: every
$A\subseteq\mathbb Z_n\setminus\{0\}$ with $|A|=k$ and nonzero sum has an
ordering whose partial sums $s_0=0,s_1,\ldots,s_k$ are pairwise distinct;
see
[[hicks_2019_distinct_partial_sums_cyclic_groups_polynomial/theorem_2_2|theorem_2_2]].)
The introduction (p. 2) records that Bode and Harborth "established that
Conjecture 1.1 is true whenever $|A|=n-1,n-2$"; their paper, the
reference [9] (Discrete Math. 299 (2005), 3--10; the entry on p. 18, text
layer), is Bode and Harborth (2005), *Directed paths of diagonals within
polygons*. Its Theorem 1, "Conjecture 1 is true for $t=n-1$", and Theorem 2,
"Conjecture 1 is true for $t=n-2$", are both on printed p. 4 (PDF p. 2),
read there clause by clause on the page image; the one-line proof of
Theorem 1 on the same page says its sum $\binom n2$ is nonzero modulo $n$
only for even $n$, so for an odd prime $n=p$ the size $p-1$ is vacuous and
the size $p-2$ is Theorem 2.

**Source.** J. Hicks, M. A. Ollis and J. R. Schmitt, *Distinct partial
sums in cyclic groups: polynomial method and constructive approaches*,
arXiv:1809.02684v1 (7 September 2018; 18 pp., the copy read for this
page), Theorem 4.6 on p. 15, Theorem 4.3 on p. 12 and Lemma 4.4 on p. 13,
read in the text layer. Journal version: J. Combin. Des. 27 (2019), no. 6,
369--385, DOI 10.1002/jcd.21652 (Crossref record read 2026-09-18), not
compared.

**Read depth.** Claims checked: Theorem 4.6, Theorem 4.3 and Lemma 4.4 were
read clause by clause; Lemma 4.1 (p. 12) was read clause by clause on the
page image; the proof of Theorem 4.6 (pp. 15--16, a case analysis on
graceful permutations) was read for structure only.

## Proof pointer

Theorem 4.3 (attributed to [9]; p. 12): for odd $n$ and $x\ne0$, the
elements of $\mathbb Z_n\setminus\{0,x\}$ can be ordered with distinct
nonzero partial sums, by truncating a rotational sequencing of $\mathbb Z_n$
that ends in $x$. Lemma 4.4 (p. 13): if $x$ and $y$ are adjacent in some
rotational sequencing, the same works for $\mathbb Z_n\setminus\{0,x,y\}$.
For $p=2r+1$ the proof of Theorem 4.6 produces, for each pair
$\{d,r+1\}$ and then for general pairs, a rotational sequencing in which
the two omitted elements are adjacent, from graceful permutations of
length $r$ with prescribed first difference (Lemma 4.5, the "twizzler"
constructions of the cited literature), with the exceptional pairs
$(d,r)\in\{(2,5),(2,8)\}$ handled separately.

## Dependencies

[[hicks_2019_distinct_partial_sums_cyclic_groups_polynomial/theorem_4_3|Theorem 4.3]]
(Bode and Harborth, [9]),
[[hicks_2019_distinct_partial_sums_cyclic_groups_polynomial/lemma_4_1|Lemma 4.1]],
[[hicks_2019_distinct_partial_sums_cyclic_groups_polynomial/lemma_4_4|Lemma 4.4]],
Lemma 4.5 (p. 14), and the terrace and graceful permutation constructions
cited in Section 4.
