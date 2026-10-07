---
name: yu_han_2021_tams_arxiv
title: "Han Yu (2021): an improvement on Furstenberg's intersection problem"
desc: |
  Han Yu (2021): for closed ×2- and ×3-invariant A_2, A_3 ⊂ [0, 1] with
  dim_H A_2 + dim_H A_3 = s < 1/2, the distance set of l = A_2 ∩ (uA_3 + v),
  u ≠ 0, is super sparse near 0 and its occupied dyadic scales W(|l − l|)
  satisfy #(W ∩ [k + 1, k + N]) = O(N^{27s}) uniformly in k (Theorem 1.5,
  arXiv v3); Theorem 1.6 gives o(N) sparseness at every point for s < 1.
  arXiv v3 read (v2 has identical text); the TAMS print is unverified.
tags: []
sources: []
license:
  yu_han_2021_tams_arxiv_v1.pdf: reserved
  yu_han_2021_tams_arxiv_v3.pdf: reserved
created: 2026-09-09T20:40:36Z
updated: 2026-10-07T22:28:35Z
---

# Han Yu (2021): an improvement on Furstenberg's intersection problem

[[_index|..]]

[[yu_han_2021_tams_arxiv/theorem_1_5|theorem_1_5]]: Let A_2, A_3 be closed ×2, ×3 invariant sets respectively with
dim_H A_2 + dim_H A_3 = s < 1/2, and l = l_{u,v} = A_2 ∩ (uA_3 + v),
u ≠ 0. The distance set |l − l| is super sparse near 0, and, uniformly in
k ∈ N, #(W(|l − l|) ∩ [k + 1, k + N]) = O(N^{27s}), W the sparse index of
Definition 1.4 (arXiv:1811.11073v3, page 2).

[[yu_han_2021_tams_arxiv/yu_han_2021_tams_arxiv_v1.pdf|yu_han_2021_tams_arxiv_v1.pdf]]: ...

[[yu_han_2021_tams_arxiv/yu_han_2021_tams_arxiv_v3.pdf|yu_han_2021_tams_arxiv_v3.pdf]]: ...

***

## Source and access

Han Yu, *An improvement on Furstenberg's intersection problem*,
arXiv:1811.11073 [math.NT; also math.DS, math.MG]: v1 27 November 2018
(47 pages, under the title *Discrepancies of irrational rotations, binary
expansions of powers of 3 and an improvement on Furstenberg's slicing
problem*), v2 26 February 2021 and v3 11 June 2021 (28 pages each; the
arXiv comment reads "Accepted in Transactions of the american
mathematical society"). Published in Transactions of the American
Mathematical Society **374** (2021), no. 9, 6583–6610, DOI
[10.1090/tran/8410](https://doi.org/10.1090/tran/8410) (Crossref). The
journal version was not inspected, and its numbering and pagination are
unverified; every locator on this card is to arXiv v3, whose printed page
numbers are its PDF page numbers. The v3 first page prints "2010
Mathematics Subject Classification. Primary: 11K55, 28A50, 28A80, 28D05,
37C45" and the key words "dynamical system, binary-ternary independence,
discrepancy".

Two arXiv copies are held. The inspected copy is v3
(`https://arxiv.org/pdf/1811.11073v3`): 28 pages, stamp "arXiv:1811.11073v3
[math.NT] 11 Jun 2021", dvips/Ghostscript output with a reliable text
layer. Held as
[yu_han_2021_tams_arxiv_v3.pdf](yu_han_2021_tams_arxiv_v3.pdf): 312,048
bytes. The v2 file (also 312,048 bytes) has a text layer identical to v3's
except for its stamp "arXiv:1811.11073v2 [math.NT] 26 Feb 2021", so Theorem 1.5
has the same label and wording in v2 and v3; v2 is not held here. The first
version (`https://arxiv.org/pdf/1811.11073v1`), 47 pages, stamp
"arXiv:1811.11073v1 [math.NT] 27 Nov 2018", is a differently organized paper
whose abstract leads with the binary expansions of powers of 3; there the
statement corresponding to Theorem 1.5 is Theorem 8.1 (page 24), with the same
hypothesis s < 1/2 and the same conclusion #W(|l − l|) ∩ [a + 1, a + N] =
O(N^{27s}) uniform in a ∈ N, and no "Theorem 1.5" exists (Section 1 of v1 ends
with Corollary 1.2). Held as
[yu_han_2021_tams_arxiv_v1.pdf](yu_han_2021_tams_arxiv_v1.pdf): 882,489 bytes.
The arXiv record names arXiv's non-exclusive distribution license for both
versions (arXiv:1811.11073), every other right reserved. Neither copy carries a
printed usage notice on the pages read.

## Digest and reading status

Section 1.1 (pages 1–3) states Conjecture 1.1, the strong form of
Furstenberg's intersection problem (closed ×2, ×3 invariant A_2, A_3 with
dim_H A_2 + dim_H A_3 < 1 have A_2 ∩ A_3 ⊂ Q), recalls Furstenberg's
density of {2^k 3^m a mod 1} [F67] and his CP-chain result that
dim_H A_2 ∩ A_3 = 0 when the dimension sum is below 0.5 [F70], Theorem 1.2
(Hochman–Shmerkin's projection theorem for uA_2 + vA_3) and Theorem 1.3
(Shmerkin, Wu: for u ≠ 0 the upper box dimension of A_2 ∩ (uA_3 + v) is
at most max{0, dim_H A_2 + dim_H A_3 − 1}; the print writes "≤ min{0, …}"
where the standard statement has max, a display not consumed here). It then
introduces sparseness. Definition 1.4 (page 2): for a compact A ⊂ R,

    W(A) = {k ∈ N : A ∩ ([2^{−k−1}, 2^{−k}] ∪ [−2^{−k}, −2^{−k−1}]) ≠ ∅}

is the sparse index of A near 0, and A is sparse (super sparse) near 0 if
W(A) has upper natural density (upper Banach density) 0; W(A, a) =
W(A − a) is the sparse index near a ∈ A, and for a set in a line not
parallel to the Y-axis W(A, a) = W(π_Y(A), π_Y(a)). The densities are
those of Section 3.7 (page 6): d̄(W) = limsup_n #{W ∩ [1, n]}/n and
d_B(W) = limsup_{k, M → ∞} (1/k) #{W ∩ [M, M + k − 1]}. Section 3.6 (page
6): A_p denotes an arbitrary closed ×p mod 1 invariant subset of [0, 1]
(a ∈ A_p implies {pa} ∈ A_p), for which dim_H A_p equals the upper box
dimension [F08, Theorem 5.1]. The main results:
[[yu_han_2021_tams_arxiv/theorem_1_5|Theorem 1.5]] (page 2), the
windowed band count for the distance set when s < 1/2; Theorem 1.6 (page
3): for dim_H A_2 + dim_H A_3 < 1 and u ≠ 0, l_{u,v} = A_2 ∩ (uA_3 + v) is
super sparse near each of its points a, with
#(W(l_{u,v}, a) ∩ [k + 1, k + N]) = o(N) uniformly in |u| ∈ (γ, γ^{−1}),
a ∈ l_{u,v} and k ∈ N for each fixed γ > 0; Corollary 1.7, a uniform
upper box dimension estimate (N(l_{u,v}, 2^{−N}) ≤ 2^{εN} for N ≥ N_ε,
uniformly in |u| ∈ (γ, γ^{−1}) and v ∈ R); and the consequences listed on
page 3: by Proposition 4.3, s < 1/27 gives H_g(l_{u,v}) = 0 for the gauge
g(x) = exp(−(−log x)^{27s}), and by Proposition 4.2 a dimension sum below
1 gives Assouad dimension dim_A l_{u,v} = 0. A remark on page 2 says the
results hold with 2, 3 replaced by p, q with log p/log q ∉ Q, the bound
O(N^{27s}) becoming O(N^{C(p,q)s}). The abstract describes the method as
"a direct geometrical counting argument" revisiting Wu and Shmerkin; the
paper develops Wu's ergodic sampling theorem (Sections 1.2 and 7),
doubling measures (Theorem 4.1), the relations between sparseness and
dimension (Section 4.2), discrepancy lemmas for irrational rotations
(Section 5, where Remark 5.3 mentions α = log 2/log 3), the proof of
Theorem 1.5 (Section 6, pages 14–15, through Lemmas 5.1 and 5.2 and the
dipole direction set of Section 4.3), Sinai's factor theorem and Wu's
theorem (Section 7), the proof of Theorem 1.6 (Section 8), and further
results (Corollary 9.1, page 26, the paper's
"higher dimensional version of Corollary 1.7", whose printed hypothesis
is that log p_1/log p_i for i ∈ {2, …, k} "are irrational numbers which
are linearly independent over the field of rational numbers"; the page
then displays condition (*), that 1, log p_1/log p_2, …, log p_1/log p_k
are Q-linearly independent, calls it hard to exemplify for k ≥ 3, and
states that Schanuel's conjecture, Conjecture 9.2, implies (*) when
p_1, …, p_k are multiplicatively independent, e.g. 2, 3, 5).

The corpus consumes the paper on one research lead.
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/ladder_slicing_two_base_repulsion/_index|L528's
ladder_slicing_two_base_repulsion lead]] specifies, as its link 6, "Yu's
Theorem 1.5 (arXiv:1811.11073, Trans. AMS 2021) in its windowed band-count
form" for an import that is "not yet minted"; its transcription matches
the print, and a parenthetical adds the print's l = A_2 ∩ (uA_3 + v) with
u ≠ 0 and its uniformity in k only. The lead also reads the s < 1/27
gauge-measure consequence and, on 1/2 ≤ s < 1, names Theorem 1.6's o(N)
as a bound on the sparse index W(l_{u,v}, a) of the intersection near its
own points rather than on Theorem 1.5's distance-set index W(|l − l|),
with the print's uniformity in |u| ∈ (γ, γ^{−1}), a and k; its reading of
that bound as ineffective (a weak-* compactness proof) is not checked
here, and its constant extraction "through the continued fraction of
log₂3" is its own program. The lead's link 3 states the paper's uniform
box-dimension-zero statement (Corollary 1.7) and sparseness (Theorems 1.5
and 1.6) under the printed hypothesis dim_H A_2 + dim_H A_3 < 1 (the
abstract, page 1; Theorem 1.6 and Corollary 1.7, page 3).
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/fiber_itinerary_intersection/_index|L568's
fiber_itinerary_intersection lead]] names "direct counting in the Han Yu
style" as a donor genre without a statement. No theory page consumes the
paper. Its shelf neighbors are
[[rudolph_1990_x2_x3_invariant_measures/_index|Rudolph (1990)]]
and
[[bourgain_lindenstrauss_michel_venkatesh_2009_effective_xaxb/_index|Bourgain–Lindenstrauss–Michel–Venkatesh (2009)]]
on [[dynamics_rigidity|the rigidity shelf]]. One caution: Theorem
1.5's uniformity is printed in k only, and the O-constant is not stated
to be uniform in u and v (Theorem 1.6 does print uniformity in
|u| ∈ (γ, γ^{−1}) for its o(N) conclusion), so a use across families of
intersections needs more than the printed statement.

**Read status: claims checked.** Definition 1.4 and Theorem 1.5 were read
clause by clause on the page image of page 2 of arXiv v3 and the density
definitions on the page image of page 6; Theorem 1.6, Corollary 1.7, the
consequences on page 3, Section 3.6 and the remark on general bases were
read on the text layer; the v1 text layer was read to locate Theorem 8.1
and the v2 text layer to compare it with v3. The proof (Section 6, with
Sections 4 and 5) was not read, and nothing here verifies it. On
2026-10-07 the description of that proof was corrected: it uses Lemmas 5.1
and 5.2 and does not rest on the ergodic sampling theorem of Section 7,
which serves Theorem 1.6.

## Extracted result

- [[yu_han_2021_tams_arxiv/theorem_1_5|Theorem 1.5: windowed band count O(N^{27s}) for the distance set]].
