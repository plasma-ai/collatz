---
name: conlon_2023_homogeneous_structures_subset_sums_non_averaging
title: "Conlon–Fox–Pham (2023): Homogeneous structures in subset sums and non-averaging sets"
desc: |
  The subset sums of m >= Cn^(1/k) integers in [n] contain a proper
  homogeneous generalized arithmetic progression of dimension d <= k-1 and
  size at least cm^(d+1); non-averaging subsets of [n] have at most
  Cn^(sqrt 2 - 1)(log n)^2 elements. A possible technique for subset-sum
  covering at L526's corner window.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:41:06Z
updated: 2026-10-08T01:29:58Z
---

# Conlon–Fox–Pham (2023): Homogeneous structures in subset sums and non-averaging sets

[[_index|..]]

[[conlon_2023_homogeneous_structures_subset_sums_non_averaging/theorem_1_6|theorem_1_6]]: The 2023 polynomial improvement of the Erdős–Sárközy upper bound for
non-averaging sets, the intermediate step between (n log n)^{1/2} and
the sharp n^{1/4+o(1)} of Pham and Zakharov, with the paper's account of
the earlier bounds.

***

David Conlon, Jacob Fox, Huy Tuan Pham, Homogeneous structures in subset sums
and non-averaging sets. arXiv preprint (2023). arXiv:2311.01416.

The copy read for this card is arXiv:2311.01416v1 (2 November 2023, 34
pages), whose pagination is used here; no later arXiv version and no journal
record were found on 2026-09-18 (arXiv API record; Crossref bibliographic
query for the title), so the paper is cited as a preprint. For a set or
sequence $A$ of integers, $\Sigma(A)$ is the set of subset sums (p. 1); a
generalized arithmetic progression (GAP) $Q=\{x+\sum_{i\le d}n_iq_i:0\le n_i\le w_i-1\}$
is proper if its $w_1\cdots w_d$ sums are distinct and homogeneous if
$\gcd(q_1,\ldots,q_d)$ divides $x$ (p. 2). Theorem 1.4 (p. 2): for each
integer $k\ge1$ there are constants $C,c>0$ such that, whenever
$A\subseteq[n]$ has $m=|A|\ge Cn^{1/k}$ elements, the subset sums
$\Sigma(A)$ include a proper homogeneous GAP of some dimension $d\le k-1$
with at least $cm^{d+1}$ elements, the homogeneous form of a theorem of
Szemerédi and Vu
(Theorem 1.3). Theorem 1.5 (p. 3), the main technical result: for
$\beta>1$ and $0<\eta<1$ there are $c,d>0$ such that if $A\subseteq[n]$
has size $m$ with $n\le m^\beta$ and $s\in[m^\eta,cm/\log m]$, then some
$\hat A\subseteq A$ of size at least $m-c^{-1}s\log m$ lies, with $0$, in
a proper GAP $P$ of dimension at most $d$, and some $A'\subseteq\hat A$ of
size at most $s$ has $\Sigma(A')$ containing a homogeneous translate of
the proper GAP $csP$. Theorem 1.6 (p. 5), the application: there is a
constant $C$ such that a subset $A$ of $[n]$ in which no element is the
average of two or more other elements has $|A|\le Cn^{\sqrt2-1}(\log n)^2$
(the abstract's $n^{\sqrt2-1+o(1)}$), the first polynomial improvement of
the Erdős--Sárközy bound of 1990. The introduction (pp. 1--4) records the
history of the non-averaging function $h(n)$: Straus's
$h(n)\ge e^{c\sqrt{\log n}}$, the Erdős--Straus bound $h(n)=O(n^{2/3})$
through the function $H(n)$ (two subsets of $[n]$ whose subset sums share
no nonzero element; $h(n)\le2H(n)+2$), Abbott's $\Omega(n^{1/10})$ and
$\Omega(n^{1/5})$, Bosznay's construction $n_i=iq^3+i(i+1)/2$,
$1\le i\le q-1$, giving $h(n)=\Omega(n^{1/4})$, Erdős and Sárközy's
$H(n)=O(\sqrt{n\log n})$ from the Freiman--Sárközy theorem, and the
authors' earlier $H(n)=O(\sqrt n)$, sharp for $H$. Section 2 develops the
tools (approximation of dense sets by GAPs, stability), Section 3 proves
Theorem 1.5, Section 5 proves Theorem 1.4 from a variant of it (Theorem 3.1)
and the convex geometry of Section 4, and Section 6 (pp. 31--33) proves
Theorem 1.6, whose deduction is outlined on p. 5.

Read status: claims checked, in the text layer, for the
definitions, Theorems 1.4, 1.5 and 1.6 and the introduction's account of
the earlier bounds (pp. 1--5); the proofs were not read, apart from the
opening of Section 6 (pp. 31--32), read on the page images
for the result page's proof pointer. Result page:
[[conlon_2023_homogeneous_structures_subset_sums_non_averaging/theorem_1_6|theorem_1_6]].

Source: <https://arxiv.org/abs/2311.01416v1>. The arXiv record names arXiv's
non-exclusive distribution license (arXiv:2311.01416), every other right
reserved.

**Results.**

- Theorem 1.4 (p. 2): for $m\ge Cn^{1/k}$ elements of $[n]$ the subset sums
  contain a proper homogeneous $d$-dimensional GAP of size at least
  $cm^{d+1}$ for some $d\le k-1$.
- Theorem 1.5 (p. 3): the structure theorem quoted above, the paper's main
  technical result.
- Theorem 1.6 (p. 5): $|A|\le Cn^{\sqrt2-1}(\log n)^2$ for every
  non-averaging $A\subseteq[n]$
  ([[conlon_2023_homogeneous_structures_subset_sums_non_averaging/theorem_1_6|theorem_1_6]]).

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** A possible technique, not a consumed result. In
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/padic_depth_wall|the corner window's p-adic depth wall]],
Theorem 7, a candidate proof awaiting adversarial audit, shows that the carry
set of a cell contains a constant plus every subset sum of the $s$ weights
$v_i=3^{k-i}2^{2i-2}$, each a unit modulo every $M$ prime to $6$, and so
covers $\mathbb Z/M$ for each such $M\le s+1$; beyond $s+1$ the page has
counting evidence only. Theorems 1.4 and 1.5 are structure results of the kind
that could carry the covering further: Theorem 1.4 puts a proper homogeneous
GAP with at least $cm^{d+1}$ elements, of some dimension $d\le k-1$, inside the
subset sums of any $m\ge Cn^{1/k}$ elements of $[n]$, and Theorem 1.5 places
most of such a set in a proper GAP $P$ of bounded dimension and finds a part
of size at most $s$ whose subset sums contain a homogeneous translate of
$csP$. They do not apply as stated: the paper works
with distinct integers in $[n]$ and concludes about integers, while the
weights are large integers read modulo $M$, whose residues need not be
distinct, and passing from a progression inside the subset sums to every class
modulo $M$ would be new work. The non-averaging bound of Theorem 1.6 is not
used. No claim or lead cites the source.
