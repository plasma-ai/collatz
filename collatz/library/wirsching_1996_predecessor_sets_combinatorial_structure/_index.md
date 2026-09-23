---
name: library/wirsching_1996_predecessor_sets_combinatorial_structure
title: "Wirsching (1996): on the combinatorial structure of 3N + 1 predecessor sets"
desc: |
  Günther Wirsching (1996), Discrete Math. 148, 265–286: 3n + 1
  predecessor sets of a noncyclic integer represented by admissible
  finite sequences (Section 1), the small sequences with a
  money-changing lower bound for predecessor counts (Section 2, Theorem
  2.4 on page 276), and an averaging heuristics with a limiting density
  on the unit interval (Section 3, Theorem 3.5); the Wirsching DM148
  check L564's walk_prior_art_docket lead owes. Publisher's open-archive
  PDF held; claims checked.
tags: []
sources: []
created: 2026-09-22T09:30:58Z
updated: 2026-09-22T09:30:58Z
---

# Wirsching (1996): on the combinatorial structure of 3N + 1 predecessor sets

[[library/_index|..]]

[[library/wirsching_1996_predecessor_sets_combinatorial_structure/wirsching_1996_predecessor_sets_combinatorial_structure.pdf|wirsching_1996_predecessor_sets_combinatorial_structure.pdf]]: ...

***

## Source and access

Günther Wirsching, *On the combinatorial structure of 3N + 1 predecessor
sets*, Discrete Mathematics **148** (1996), 265–286. DOI
[10.1016/0012-365X(94)00243-C](https://doi.org/10.1016/0012-365X(94)00243-C).
The running head reads "Discrete Mathematics 148 (1996) 265-286"; the
first page gives the author's affiliation as the Katholische Universität
Eichstätt, Mathematisch-Geographische Fakultät, and records "Received 21
October 1992; revised 4 May 1994". The held file is the publisher's PDF,
fetched 2026-09-22 from
`https://www.sciencedirect.com/science/article/pii/0012365X9400243C/pdf`
(the article's open-archive PDF link on ScienceDirect, whose per-request
query string is not recorded), served without charge. It has 22 PDF
pages carrying the printed pages 265–286, a 2002 Acrobat Capture scan
with an OCR text layer that garbles the script letters and the displays,
so statements must be read on the page images; the first page prints
"0012-365X/96/$15.00 © 1996—Elsevier Science B.V. All rights reserved"
and no license notice. Held as
[wirsching_1996_predecessor_sets_combinatorial_structure.pdf](wirsching_1996_predecessor_sets_combinatorial_structure.pdf):
799,159 bytes, SHA-256
`02d2dd619887a43b1eaf5ec1479e6094ce16013ac94a2aef425779e95fdb2129`.

## Digest and reading status

**The paper.** The map is T of display (0.1) on page 265, n/2 for even n
and (3n + 1)/2 for odd n, on the integers; the predecessor set P(a) is
the set of integers n with T^k(n) = a for some k ≥ 0 (page 265), and the
representation is stated for noncyclic a, meaning T^n(a) ≠ a for every n
≥ 1 (page 268). Every statement below was read on the page images of the
held file, since the text layer garbles the script letters and the
displays; printed page p is PDF page p − 264.

**Section 1, admissible sequences (pages 266–272).** F is the set of
finite sequences (α_0, …, α_μ) of nonnegative integers. Display (1.1) on
page 266 sets the length ℓ(s) = μ, one less than the number of entries,
the absolute value |s| = α_0 + ⋯ + α_μ and the norm ‖s‖ = |s| + ℓ(s).
With v_+(q) = 2q and v_−(q) = (2q − 1)/3 on the rationals, the
sequence's operator v_s of (1.2) applies α_μ doublings, then v_−, then
α_{μ−1} doublings, and so on, ending with α_0 doublings; Lemma 1.1 (page
266) writes it as v_s(q) = c(s)·q − r(s) with the coefficient c(s) =
2^{‖s‖}/3^{ℓ(s)} and a remainder r(s) that is a sum of μ terms 2^{k +
α_0 + ⋯ + α_k}/3^{k+1}, k = 0, …, μ − 1. Concatenation s·t merges the
last entry of s with the first of t (page 267), the order t ≤ s of (1.3)
means s = r·t for some r (page 268), and s is admissible with respect to
an integer a when v_t(a) is an integer for every t ≤ s; E(a) is the set
of such s. Lemma 1.2 (page 268): for admissible s, T^{‖s‖}(v_s(a)) = a.
Lemma 1.3 (page 269): for noncyclic a, distinct admissible sequences
give distinct values v_s(a), so the evaluation map (1.6) from E(a) to
P(a) is a bijection. Display (1.7) filters both sides by dyadic windows:
P_n(a) is the part of P(a) in (2^{n−1}a, 2^n a], and E_n(a) the
admissible sequences with 2^{n−1} < c(s) ≤ 2^n. Lemma 1.4 (page 269):
for a, n ∈ N there is a map from E_n(a) to P_n(a), s ↦ 2^{g_s}v_s(a)
with the unique g_s ≥ 0 that lands in the window, injective when a is
noncyclic. Pages 270–271 define minimal sequences, state the refinement
(1.12) of the identity between that map and the evaluation map, recall
Terras's stopping time χ(n) and the coefficient stopping time τ(n), and
prove Proposition 1.5: (1.12) implies the coefficient stopping time
conjecture (1.13), τ(n) = χ(n) for all n ≥ 2. Lemma 1.6 (page 271): s is
admissible with respect to a if and only if v_s(a) alone is an integer.
Corollary 1.7 (page 271): for every sequence s there is exactly one
residue y modulo 3^{ℓ(s)} such that s is admissible with respect to a
exactly when a ≡ y mod 3^{ℓ(s)}; the paper compares it with Crandall's
Lemma 4.3 (page 272).

**Section 2, small sequences and money changing (pages 272–278).**
Display (2.1) on page 272 defines the small sequences S by α_i <
2·3^{i−1} for every i = 0, …, μ, which forces α_0 = 0; S_μ is the small
sequences of length μ, and (2.3) bounds |s| ≤ 3^μ − 1 − μ on S_μ. The
reduction κ: F → S zeroes α_0 and reduces each α_i, i ≥ 1, modulo
2·3^{i−1}. Lemma 2.1 (page 272): s is admissible with respect to a if
and only if κ(s) is. Page 274 counts: A_m(a) is the set of admissible
sequences of absolute value m (2.7), finite; every sequence is recovered
from its reduction by adding k_0 to α_0 and 2·3^{i−1}k_i to α_i, with
κ(f(s, k)) = s and |f(s, k)| = |s| + m when the k_i pay m as in (2.8),
displays (2.8)–(2.9); p_μ(m) of (2.10) is the number of ways to pay m
with coins of the μ + 1 values 1, 2·3^0, …, 2·3^{μ−1}, unlimited supply,
order not counted. With B_{m,μ}(a) the admissible sequences of absolute
value m and length μ (2.11) and G_μ(a) = S_μ ∩ E(a) the admissible small
sequences of length μ (2.12), display (2.13) on page 275 gives
|B_{m,μ}(a)| = Σ_{s ∈ G_μ(a)} p_μ(m − |s|), and G(a) = κ(E(a)) is the
union of the G_μ(a). Lemma 2.2 (page 275): for a ∈ Z and μ ≥ 1, G_μ(a)
is nonempty exactly when G_{μ+1}(a) is. Corollary 2.3 (page 275): a ≡ 0
mod 3 exactly when G(a) = G_0(a); page 276 draws the consequence that a
≡ 0 mod 3 exactly when P(a) = {2^n a : n ≥ 0} and identifies it with
Lemma 2 of Krasikov (1989). Theorem 2.4 (page 276): for a, n ∈ N with a
noncyclic and λ = log_2(3/2), |P_n(a)| ≥ Σ_{s ∈ G(a)} p_{ℓ(s)}(n + λℓ(s)
− |s|), where p_μ is extended to real arguments by the Gauss bracket and
is zero on negative arguments (page 276); the paper notes that the sum
is finite although G(a) is infinite for a ≢ 0 mod 3, and that an
explicit formula for the number of its terms seems hard to obtain.
Pages 277–278 motivate: a δ > 0 with 2^n δ below the sum for all n
(2.16) would give liminf 2^{−n}|{x ∈ P(a) : x ≤ 2^n a}| > 0 (2.15); the
generating function (2.17) of p_μ is the product of (1 − z^{c_i})^{−1}
over the coin values c_0 = 1 and c_i = 2·3^{i−1}, all its poles lie on
the unit circle, so (2.18) limsup p_μ(m)^{1/m} = 1 for each μ and
likewise for p_∞(m) = max_μ p_μ(m); hence a single small sequence's
term can never grow like 2^n, and the paper takes this as a hint that a
substantial part of P(a) consists of integers whose own admissible
sequence is small (page 278), which is what Section 3 counts.

**Section 3, averaging and small sequences (pages 278–285).** g_a(k, μ)
of (3.1) is the number of admissible small sequences of length μ and
absolute value k, zero when k < 0 or a is not an integer; (3.2) rewrites
Theorem 2.4 as the double sum Σ_μ Σ_k p_μ(n + λμ − k)·g_a(k, μ), and
(3.3) replaces p_μ by 1 or 0 to get S_a(n) = Σ_μ Σ_{k=0}^{n+[λμ]} g_a(k,
μ) ≤ |P_n(a)|. Page 279 records that Corollary 1.7 makes g_a(k, μ)
depend on a only through a mod 3^μ, defines the average g(k, μ) of (3.5)
as the sum of g_a(k, μ) over the 3^μ residues a divided by 2·3^{μ−1},
and states Lemma 3.1: for a ≢ 0 mod 3, μ ≥ 1 and any small sequence
(α_0, …, α_{μ−1}) of length μ − 1 there is exactly one α_μ ≥ 0 making
(α_0, …, α_μ) an admissible small sequence of length μ. Corollary 3.2
(page 280): |G_μ(a)| = 2^{μ−1}·3^{(μ−1)(μ−2)/2} for a ≢ 0 mod 3 and μ ≥
1. ψ(k, μ) of (3.8) counts the small sequences of length μ and absolute
value k, k balls into μ urns with fewer than 2·3^{i−1} balls in urn i;
Lemma 3.3 (page 280) gives its support 0 ≤ k < 3^μ − μ, a window
recursion over the previous length, the symmetry k ↔ 3^μ − μ − 1 − k,
and the plateau value 2^{μ−1}·3^{(μ−1)(μ−2)/2} exactly for 3^{μ−1} − μ ≤
k < 2·3^{μ−1}; Corollary 3.4 (page 281) transfers the four to g through
ψ(k, μ) = 2·3^{μ−1}·g(k, μ) (3.10), with plateau
2^{μ−2}·3^{(μ−1)(μ−4)/2}. The step functions φ_μ of (3.12) rescale ψ(·,
μ) to the unit interval with integral 1; Theorem 3.5 (page 282): they
converge uniformly to a nonnegative C^∞ function φ on R with support [0,
1] and integral 1, satisfying φ(x) = (3/2)∫_{3x−2}^{3x} φ for every real
x, the symmetry φ(x) = φ(1 − x), and φ = 3/2 on [1/3, 2/3]; the appendix
(page 285) sketches a contraction argument, shows that φ is determined
by the first two conditions, and refers the rigorous proof to the
author's 1992 preprint [8]. Conjecture 3.6 (page 282) is posed loosely,
as "In some sense, g_a(k, μ) ≈ g(k, μ) for large μ" (page 282), with a
reference [9] for a precise form; replacing g_a by g gives A_n (3.14), a
single sum (3.16) over μ of 3·g(K(n, μ), μ + 1) with K(n, μ) = min{n +
[λμ], 3^{μ−1} − μ} (3.15), approximated through φ by Ã_n (3.18). Lemma
3.7 (page 283): φ(3^{−μ}x) ≤ 4^{−μ}·3^{−μ(μ−3)/2}·x^μ·φ(x) for 0 ≤ x ≤
1/9. The paper states that it is not known whether Ã_n converges or
diverges (page 283) and that Lemma 3.7 does not settle it (page 284).

**Consumers and the print.** The consumer that owes the "Wirsching
DM148" check is
[[research/wall/wallk/backward_walk_duality_certificates_l564/leads/walk_prior_art_docket/_index|L564's
walk_prior_art_docket lead]], which describes it as a
completeness-neighbour check on "small sequences", "the fiber counts"
and "the feasible-vector residue lemma" and locates the small-sequences
section at Section 2, pages 272–277, with Theorem 2.4 on page 276. In
the print, the small
sequences are (2.1) on page 272; the fiber counts are Lemma 3.1 (page
279), Corollary 3.2 (page 280) and the convolution (2.13) (page 275);
the residue lemma is Corollary 1.7 (page 271), with Lemma 2.1 (page 272)
reducing admissibility to the small reduction. Theorem 2.4 is on page
276 as the docket says; Section 2 opens on page 272 and closes on page
278, where Section 3's heading follows its last paragraph, so the
docket's "272–277" stops one page short. On a statement-level reading of
all twenty-two pages, the paper states nothing about the monotonicity of
least representatives along backward words, about threshold-pruned
enumeration, or about pruning of any kind; its completeness statements
are the bijection (1.6), Lemma 2.1 and the lift (2.9), and its
uniqueness statement is Lemma 3.1. The docket's check is not recorded
here; the two preceding sentences are the print facts it needs, and its
disposition stays with the docket.

[[research/wall/wallk/mirror_calculus_package_l563/routes/published_rebase_imports/_index|L563's
published_rebase_imports route]] names the "small sequences" section
with the caveat that the snippet it knows is fiber-uniqueness, not
monotone pruning; that agrees with the print, where the fiber-uniqueness
statement is Lemma 3.1 on page 279, in Section 3 (whose heading also
names small sequences) rather than Section 2. The route's convolution
e_l = p_l ∗ g_l with coin capacities 2·3^{l−1} is written in the
notation of Wirsching's later works, the 2003 Discrete Contin. Dyn.
Syst. paper or the Lecture Notes in Mathematics 1681 monograph, neither
of which this card holds or checks; its counterpart here is (2.13) on
page 275 and the inner sum of (3.2) on page 278, with the coins 1 and
2·3^{i−1} of page 274 and the bounds α_i < 2·3^{i−1} of (2.1). The
class-function property that
[[research/g2_divergence/c1/odd_children_rotation_l14/leads/wirsching_predecessor_density/_index|L14's
wirsching_predecessor_density lead]] reads from the 2003 paper and the
1998 monograph, and that the route locates at the 2003 paper's display
(1.2), appears here on page 279 for g_a(k, μ), as a consequence of
Corollary 1.7. The [[library/collatz_analytic|analytic shelf row]]
describes Theorem 2.4 as a money-changing lower bound for predecessor
counts, which agrees with page 276. Three facts about the print: the
proof of Lemma 2.1 on page 273 cites "Lemma 1.7" for the result labelled
Corollary 1.7; the display for |A_m(a)| on page 275 prints the
money-changing count with a π where (2.10) and (2.13) use p; the first
page prints the SSDI 0012-365X(94)00243-6, whose check character differs
from the DOI suffix.

**Hooks.**
[[research/wall/wallk/backward_walk_duality_certificates_l564/leads/walk_prior_art_docket/_index|L564's
walk_prior_art_docket lead]] owes the "Wirsching DM148"
completeness-neighbour check (the small sequences, the fiber counts and
the feasible-vector residue lemma), having read only the abstract and
Lagarias's bibliography-1 annotation of the 1998 book;
[[research/wall/wallk/mirror_calculus_package_l563/routes/published_rebase_imports/_index|L563's
published_rebase_imports route]] names the Discrete Math. 148 "small
sequences" section as one of three completeness-neighbour checks to run
before L564(2)'s novelty language hardens. Neither page consumes a
statement of this paper; the print facts their check needs are recorded
above, and the check's disposition stays with those pages.
[[research/g2_divergence/c1/odd_children_rotation_l14/leads/wirsching_predecessor_density/_index|L14's
wirsching_predecessor_density lead]] reads Wirsching's
predecessor-density program from two other works, the Discrete Contin.
Dyn. Syst. 9 (2003) paper and the Lecture Notes in Mathematics 1681
monograph, neither of which is held; the class-function property it
reads there has its antecedent on page 279 here. On the analytic shelf
the paper sits beside
[[library/krasikov_1989_how_many_numbers/_index|Krasikov (1989)]], its
reference [4], whose Lemma 2 page 276 identifies with the description of
P(a) for a ≡ 0 mod 3; that identification agrees with the print's
Lemma 2 (page 793), as Krasikov's card records. Prospective: no page
consumes any statement of this paper.

**Read status: claims checked.** The map (0.1) and the definitions of
P(a) and of noncyclic (pages 265 and 268); the sequence conventions
(1.1)–(1.3), admissibility and E(a), the evaluation map (1.6), the
windows (1.7), the map (1.8)–(1.9) that Lemma 1.4's proof defines, the
minimal sequences and (1.11)–(1.13); Lemmas 1.1–1.4, Proposition 1.5,
Lemma 1.6 and Corollary 1.7 (pages 266–271); the small sequences
(2.1)–(2.3), κ, the counts (2.7)–(2.13) and the real extension of p_μ;
Lemma 2.1, Lemma 2.2, Corollary 2.3 and Theorem 2.4 (pages 272–276);
displays (2.15)–(2.18), (3.1)–(3.5), the count (3.7) in Corollary 3.2's
proof, (3.8) and (3.10)–(3.18); Lemma 3.1, Corollary 3.2, Lemma 3.3,
Corollary 3.4, Theorem 3.5, Conjecture 3.6 and Lemma 3.7 (pages
279–283), all read clause by clause on the page images of the held file
and compared with the consumers' transcriptions as recorded above.
Unread at that grade: every proof, including the appendix's sketch of
Theorem 3.5 (page 285), located and not verified; no proof grade is
claimed, and this card extracts no result page.
