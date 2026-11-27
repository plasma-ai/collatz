---
name: stephan_2026_minimal_word_transcendence
title: "Stephan (2026): transcendence criteria for the minimal word of the rational base 3/2"
desc: |
  Stephan (arXiv:2609.19007v2, 2026, unrefereed): for the ceiling orbit
  x_{n+1} = ⌈3x_n/2⌉ and its parity word w, if w is automatic then
  K = lim x_n(2/3)^n is transcendental (Theorem B), and either
  limsup P(w, m)/m = ∞ or K is irrational (Theorem C); reported verified in
  Lean on four cited axioms. Nothing about Z-numbers is claimed.
tags: []
sources: []
license: CC0-1.0
created: 2026-11-25T05:18:01Z
updated: 2026-11-25T08:37:39Z
---

# Stephan (2026): transcendence criteria for the minimal word of the rational base 3/2

[[_index|..]]

[[stephan_2026_minimal_word_transcendence/theorem_b|theorem_b]]: For every x_0 ≥ 1, if the parity word w of the orbit x_{n+1} = ⌈3x_n/2⌉ is
automatic, then K = lim x_n(2/3)^n is transcendental; equivalently an
algebraic K forces w non-automatic. Page 4 of arXiv v2 (Theorem A of v1);
the generic transcendental case is untouched (Remark 1.7).

[[stephan_2026_minimal_word_transcendence/theorem_c|theorem_c]]: For every x_0 ≥ 1, either the parity word w of x_{n+1} = ⌈3x_n/2⌉ has
P(w, m) > Cm for some m ≥ 1 for every C, that is
limsup P(w, m)/m = ∞, or K = lim x_n(2/3)^n is irrational. Page 4 of arXiv
v2 (Theorem B of v1); the limsup, not the limit, is claimed (Theorem 5.9).

***

## Source and access

Ralf Stephan, *Transcendence criteria for the minimal word of the rational
base 3/2*, [arXiv:2609.19007](https://arxiv.org/abs/2609.19007) [math.NT];
the arXiv record, read on 2026-11-25, gives v1 as submitted on 18 July 2026
(its PDF stamped "arXiv:2609.19007v1 [math.NT] 18 Jul 2026", 21 pages) and v2
on 17 September 2026 (30 pages, date line September 18, 2026), with no journal
reference; the manuscript is unrefereed, and the author's affiliation is
IGDORE. The version read is v2 (`https://arxiv.org/pdf/2609.19007v2`); v1 was
compared for its labels and its count of cited axioms only. The arXiv record
places both versions under the CC0 1.0 Universal public domain dedication. No
file of this source is held.

v1 states the two main results as Theorems A and B and cites the
Adamczewski–Faverjon transcendence input as one of three axioms of its Lean
development; v2 renumbers them Theorems B and C, names that input Theorem A
and derives it in Lean from two lemmas one level below it, so that v2 assumes
four cited inputs. The abstract that the arXiv record gives for v2 still
says "on three cited axioms", as v1's PDF does; the v2 PDF's own abstract
says that four quoted inputs are assumed.

## Digest and reading status

Setting (pp. 1–3 and 10–11). For a positive integer x_0 put
x_{n+1} = ⌈3x_n/2⌉ and w_n = x_n mod 2, so that 2x_{n+1} = 3x_n + w_n
(Definition 3.1, Proposition 3.2); for x_0 = 1 the word w is the minimal word
g_{3/2} of the rational base number system of Akiyama, Frougny and Sakarovitch,
with an index shift (Remark 1.1). The constant
K = x_0 + (1/3)Σ_{j≥0} w_j(2/3)^j equals lim x_n(2/3)^n (Definition 3.6,
Proposition 3.7); for x_0 = 1 it is the Odlyzko–Wilf constant
K(3) = 1.6222705028..., whose irrationality the paper reports open since 1977.
P(w, m) counts the distinct length-m factors of w. Reproved known results:
x_n = ⌊K(3/2)^n⌋ for every n (Theorem 1.2, p. 2, attributed to Odlyzko–Wilf
and to Akiyama–Frougny–Sakarovitch), w is not eventually periodic (Theorem
1.3), and Dubickas's P(w, n) > 1.70951129n for large n (Theorem 1.4). New
structure: the length-m factors of w at positions a and b agree exactly when
2^m divides x_b − x_a (Theorem 4.2, p. 12), so P(w, m) is the number of residues
modulo 2^m that the orbit meets (Proposition 4.3).

The two main results are
[[stephan_2026_minimal_word_transcendence/theorem_b|Theorem B (p. 4): if w is
automatic, K is transcendental]] and
[[stephan_2026_minimal_word_transcendence/theorem_c|Theorem C (p. 4): either
limsup P(w, m)/m = ∞ or K is irrational]]. The algebraic irrational half of
Theorem B comes from Theorem A (p. 3), Adamczewski and Faverjon's form of
Cobham's 1968 conjecture: for a bounded automatic sequence of non-negative
integers and a rational α with 0 < |α| < 1, the value Σ a_j α^j is rational or
transcendental. The rational half comes from a Diophantine kernel, Theorem 5.6
(p. 16): for every rational δ ≠ 0 and rational ϑ ∈ (0, 1) only finitely many
2 ≤ a < c have ‖δ((3/2)^c − (3/2)^a)‖ ≤ ϑ^c. Its proof follows the v2 and v3
route of the [[stephan_2026_steering_word_complexity/_index|steering-word paper]]
(cited as [RS26, Thm. 5.6]), with the Corvaja–Zannier Main Theorem for bounded
gaps and the repaired Nair–Kumar–Rout pair theorem for unbounded gaps, both
derived in the formalization from the Evertse–Schlickewei subspace theorem
(Remark 1.12, p. 6). §5.4 extends the bounded-gap kernel to algebraic
multipliers (Theorem 5.14) on the printed Corvaja–Zannier theorem, reduces
superlinearity for algebraic K to one named pair statement (Theorem 5.15), and
gives Corollary 5.16 (p. 20): if K is algebraic, w has only finitely many close
repetitions. Conjecture 6.5 (p. 23, Dubickas's at x_0 = 1): P(w, m) = 2^m for
every x_0 and m, supported by the unformalized computation of §6.3.

The paper never mentions Z-numbers. The map is the one of Mahler's recurrence
(2): the integer parts of a Z-number α follow it from x_0 = ⌊α⌋, which is at
least 1 since the orbit of 0 stays at 0, so α is the constant K of that orbit,
and K is a Z-number exactly when every {K(3/2)^n} = K(3/2)^n − x_n lies below
1/2. This reading is the card's; Theorems B and C concern the arithmetic
nature of K and the complexity of w, not that condition, and settle no instance
of Mahler's question.

**Formal record.** Appendix B (pp. 28–30) names the Lean declaration and axiom
footprint of every statement except the computations of §6.3, in the
repository [rwst/Transcendence-Criteria](https://github.com/rwst/Transcendence-Criteria),
with four cited axioms: `AF.lemme_2_2` (Adamczewski–Faverjon 2017, Lemme 2.2),
`AF.lemma_2_8` (Adamczewski–Faverjon 2022, Lemma 2.8),
`Subspace.evertseSchlickewei` and `CZ.pseudoPisot_approx_alg`, the last
carried only by §5.4. The repository's head, read on 2026-11-25, is a commit of
2026-08-06, earlier than v2; its tree holds the twenty-nine
`CITED/AdamczewskiFaverjon*.lean` files Appendix B names, and its
`lean-toolchain` file pins `leanprover/lean4:v4.33.0-rc1`. The Lean kernel
soundness defect disclosed on 2026-08-02 in an
[oss-security advisory](https://openwall.com/lists/oss-security/2026/08/02/1)
affects, as the advisory states the range, all Lean 4 versions up to and
including v4.31.0 and the nightlies through 2026-07-27, fixed in
nightly-2026-07-29; v4.33.0-rc1 lies outside that stated range, but it was
released on 2026-07-15, before the fix was merged into Lean on 2026-07-28
(lean4 pull request 14577), so it predates the fix; it also predates
v4.33.1, which fixes further kernel soundness issues (lean4 pull requests
14806 and 14807). No Palomar record of
the repository was found (the registry's repository lookup, read on
2026-11-25). The author's check is reported and not counted: nothing was built
here.

**Read status: claims checked.** Theorems B and C and Theorem A were read
clause by clause in the text layer of the v2 PDF (pp. 3–4), with Remark 1.1,
Theorems 1.2–1.4, 1.8, 1.9, 1.11 and 1.13, Remark 1.12, Definitions 3.1 and
3.6, Propositions 3.2, 3.7, 3.8 and 4.3, Theorems 4.2, 4.7, 5.1, 5.6, 5.9, 5.14
and 5.15, Corollary 5.16, Conjecture 6.5 and the opening of Appendix B; the
proofs of Theorems B and C (§§5.1–5.3) were read for their structure and are
not verified. v1's abstract and the labels of its two main theorems were
compared.

## Extracted results

- [[stephan_2026_minimal_word_transcendence/theorem_b|Theorem B: an automatic word forces a transcendental constant]].
- [[stephan_2026_minimal_word_transcendence/theorem_c|Theorem C: superlinear complexity or an irrational constant]].

## Corpus hook

[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/mahler_sparse_decoupling/_index|L527's
mahler_sparse_decoupling lead]] reads the L34 ghost's size recursion
d_{i+1} = ⌈3d_i/2⌉ as Mahler's decoupled integer-part map; this paper studies
the parity word of the same map, and its Proposition 4.3, which turns factor
counts of that word into residue counts modulo 2^m, is the kind of 2-adic
statement the lead says its horn needs. The hook is prospective: no corpus
page consumes the paper.
[[../wiki/problems/diophantine/mahler_three_halves_problem/_index|Mahler's 3/2
problem records it among its known results]] as concerning the constants that
a Z-number would have to equal, without settling any. The rational-base
setting is carded at
[[akiyama_frougny_sakarovitch_2008/_index|Akiyama–Frougny–Sakarovitch (2008)]]
and the linear complexity floor at
[[dubickas_2009_integer_sequences_linear_maps/_index|Dubickas (2009)]].
