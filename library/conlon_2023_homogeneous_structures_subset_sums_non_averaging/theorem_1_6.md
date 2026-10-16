---
name: conlon_2023_homogeneous_structures_subset_sums_non_averaging/theorem_1_6
title: "Theorem 1.6: a non-averaging subset of [n] has at most Cn^{√2−1}(log n)^2 elements"
desc: |
  The 2023 polynomial improvement of the Erdős–Sárközy upper bound for
  non-averaging sets, the intermediate step between (n log n)^{1/2} and
  the sharp n^{1/4+o(1)} of Pham and Zakharov, with the paper's account of
  the earlier bounds.
created: 2026-09-18T15:45:00Z
updated: 2026-10-08T01:29:58Z
---

***

## Statement

A subset $A$ of $[n]=\{1,\ldots,n\}$ is *non-averaging* if "no element of
$A$ is the average of two or more other elements of $A$" (p. 4); $h(n)$ is
the largest size of such a subset of $[n]$.

**Theorem 1.6** (p. 5, quoted). "There is a constant $C$ such that if $A$
is a subset of $[n]$ with the property that no element of $A$ is equal to
the average of two or more other elements of $A$, then
$|A|\le Cn^{\sqrt2-1}(\log n)^2$."

(The paper's logarithms are base two unless said otherwise, p. 5; the
abstract states the bound as $n^{\sqrt2-1+o(1)}$.)

The introduction's history (p. 4): Straus showed $h(n)\ge e^{c\sqrt{\log n}}$;
Erdős and Straus showed $h(n)=O(n^{2/3})$ through the function $H(n)$, the
largest size of two subsets of $[n]$ whose subset-sum sets share no nonzero
element, with $h(n)\le2H(n)+2$ (Straus) and $H(n)=O(n^{2/3})$; Abbott
improved the lower bound to $\Omega(n^{1/10})$ and then $\Omega(n^{1/5})$;
the best lower bound $h(n)=\Omega(n^{1/4})$, "which we suspect to be
tight", is Bosznay's construction: for a fixed integer $q$ the integers
$n_i=iq^3+i(i+1)/2$, $i=1,\ldots,q-1$, form a non-averaging subset of $[n]$
with $n=q^4$; Erdős and Sárközy showed $H(n)=O(\sqrt{n\log n})$ through the
Freiman–Sárközy theorem on homogeneous progressions; the authors' earlier
paper gives $H(n)=O(\sqrt n)$, best possible for $H$ (the sets
$[1,c\sqrt n]$ and $[n-c\sqrt n,n]$ with $c<\sqrt2$), so that new tools are
needed below $\sqrt n$.

**Source.** D. Conlon, J. Fox and H. T. Pham, *Homogeneous structures in
subset sums and non-averaging sets*, arXiv:2311.01416v1 (2 November 2023),
34 pages; no later arXiv version and no journal record were found on
2026-09-18 (arXiv API record; Crossref bibliographic query). Theorem 1.6
on p. 5 and the history on p. 4 of that preprint, read in the text
layer.

**Read depth.** Claims checked: the definition, Theorem 1.6 and the
introduction's account of the earlier bounds were read clause by clause in
the text layer. The proof (Section 6, pp. 31--33) was not checked; its
reduction to Theorem 6.1 and the inputs it names were read on the page
images of pp. 31--32 for the proof pointer.

## Proof pointer

The proof is Section 6 (pp. 31--33). For the largest size $\tilde H(n)$ of
two non-averaging subsets $A,\tilde A$ of $[n]$ with $\max A<\min\tilde A$
whose subset sums share no nonzero element, $h(n)\le2\tilde H(n)+2$ (p. 31),
so it suffices to prove Theorem 6.1 (p. 32),
$\tilde H(n)\le Cn^{\sqrt2-1}(\log n)^2$ for all $n\ge2$, which is proved by
strong induction on $n$. The paragraph after the theorem (p. 5) outlines
the argument: the proof reduces, as in the
earlier work, to finding a long arithmetic progression in a set of subset
sums; for $|A|>Cn^{\sqrt2-1}(\log n)^2$ the paper's Theorem 1.5 (the
structure theorem for subset sums, p. 3) gives a large $\hat A\subseteq A$
such that either $\Sigma(\hat A)$ contains a long arithmetic progression or
$\hat A$ lies in a two-dimensional generalized arithmetic progression $P$
with $\Sigma(A')\supseteq(c|A'|)P$ for a large $A'\subseteq\hat A$; in the
latter case the non-averaging property and an induction show that
$\hat A$ is not dense on any one-dimensional fiber of $P$, which enlarges
$\Sigma(A')$ and leads to a contradiction. Not reconstructed here.

## Dependencies

Theorem 1.5 of the paper (its main technical result), whose proof occupies
Sections 2–3; Lemma 2.7, $|kP|\ge(k/2)^d|P|$ for a $d$-dimensional GAP $P$
with $kP$ proper (used on p. 32); and two inputs from the authors' earlier
paper [7], whose homogeneous-progression theorem is quoted as Theorem 1.2:
the argument of its Corollary 1.10, which gives $h(n)\le2\tilde H(n)+2$, and
its bound $H(n)=O(\sqrt n)$ (p. 4), which gives
$\tilde H(n)\le H(n)\le Cn^{1/2}$ (p. 31).

## Bears on

Context only: the structure theorem for subset sums that this proof uses
(Theorem 1.5) is a possible technique for the subset-sum covering in
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/padic_depth_wall|the corner window's p-adic depth wall]],
as the
[[conlon_2023_homogeneous_structures_subset_sums_non_averaging/_index|source card]]
explains; the bound itself is not used there.
