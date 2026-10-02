---
name: library/eliahou_verger_gaugry_2025_cras
title: "Eliahou–Verger-Gaugry (2025): rational base 3/2 and the 3x+1 problem"
desc: |
  Eliahou–Verger-Gaugry (2025): the base-3/2 words <n> of the integers
  meet the shortcut map T: the digit recursion a_0 = 2n_0 mod 3,
  n_1 = (2n_0 - a_0)/3 (Proposition 2), the append-1 law <T(n)> = <n>1
  for odd n (Corollary 8), and the even-proportion reformulation of the
  conjecture (Proposition 6); the corpus cites these by the arXiv v1
  labels 2.2, 3.2 and 2.6.
tags: []
sources: []
license:
  eliahou_verger_gaugry_2025_cras_arxiv_v1.pdf: CC-BY-4.0
  eliahou_verger_gaugry_2025_cras_vor.pdf: CC-BY-4.0
created: 2026-09-09T18:11:02Z
updated: 2026-09-09T19:05:06Z
---

# Eliahou–Verger-Gaugry (2025): rational base 3/2 and the 3x+1 problem

[[library/_index|..]]

[[library/eliahou_verger_gaugry_2025_cras/corollary_8|corollary_8]]: Corollary 8 (page 332; arXiv Corollary 3.2): for odd n in N,
<T(n)> = <n>1 in rational base 3/2, T(n) = (3n + 1)/2 - the odd
shortcut step appends the digit 1 at the least-significant (rightmost)
end; from Proposition 7, which also gives <3n/2> = <n>0 and
<(3n + 2)/2> = <n>2 for even n.

[[library/eliahou_verger_gaugry_2025_cras/eliahou_verger_gaugry_2025_cras_arxiv_v1.pdf|eliahou_verger_gaugry_2025_cras_arxiv_v1.pdf]]: ...

[[library/eliahou_verger_gaugry_2025_cras/eliahou_verger_gaugry_2025_cras_vor.pdf|eliahou_verger_gaugry_2025_cras_vor.pdf]]: ...

[[library/eliahou_verger_gaugry_2025_cras/proposition_2|proposition_2]]: Proposition 2 (page 331; arXiv Proposition 2.2): for n_0 >= 1 with
base-3/2 word <n_0> = a_k ... a_0, the last digit is a_0 = 2n_0 mod 3
and <n_0> = <n_1> a_0 with n_1 = (2n_0 - a_0)/3; moreover
a_0 = 2n_0 - 3n_1 and a_0 = n_1 mod 2.

[[library/eliahou_verger_gaugry_2025_cras/proposition_6|proposition_6]]: Proposition 6 (page 332; arXiv Proposition 2.6): Conjecture 4 (every
n_0 >= 1 has T^{(k)}(n_0) = 1 for some k >= 1, T the shortcut map) and
Conjecture 5 (for every n_0 >= 1 the proportion of even numbers among
the iterates T^{(k)}(n_0) tends to 1/2) are equivalent.

***

## Source and access

Shalom Eliahou and Jean-Louis Verger-Gaugry, *The number system in
rational base 3/2 and the 3x + 1 problem*, Comptes Rendus. Mathématique
**363** (2025), 329–336, DOI
[10.5802/crmath.662](https://doi.org/10.5802/crmath.662), online
20 May 2025 (Centre Mersenne); also
[arXiv:2504.13716v1](https://arxiv.org/abs/2504.13716) [math.NT],
18 April 2025, 9 pages, the only arXiv version, whose record reads "To
appear in Comptes Rendus. Mathématique". Two copies were inspected and
both are held here.

- Version of record: the journal's open file
  (`https://comptes-rendus.academie-sciences.fr/mathematique/item/10.5802/crmath.662.pdf`),
  9 PDF pages: a Mersenne cover sheet, then printed pages 329–336, so printed
  page n is PDF page n − 327. Held as
  [eliahou_verger_gaugry_2025_cras_vor.pdf](eliahou_verger_gaugry_2025_cras_vor.pdf):
  410,790 bytes, SHA-256
  `c60e9aac13bdbd37ef23c1730ad5dab3b306d0d46a481a9a28d4948e7fe34ee5`. The cover
  sheet prints, quoted verbatim: "This article is licensed under the Creative
  Commons Attribution 4.0 International License.
  http://creativecommons.org/licenses/by/4.0/". The card records the notice as
  printed. Printed pages below refer to this copy.
- arXiv PDF (`https://arxiv.org/pdf/2504.13716v1`), stamp
  "arXiv:2504.13716v1 [math.NT] 18 Apr 2025", 9 pages, no printed usage
  notice. Held as
  [eliahou_verger_gaugry_2025_cras_arxiv_v1.pdf](eliahou_verger_gaugry_2025_cras_arxiv_v1.pdf):
  170,744 bytes, SHA-256
  `578449b0619900cbb2f2cac97191811da848024f104f938ae258fff9ebc40a84`. The
  arXiv record for v1 states the Creative Commons Attribution 4.0 license
  (https://creativecommons.org/licenses/by/4.0/).

**Two numberings.** The version of record numbers its statements in one
sequence (Definition 1, Propositions 2–3, Conjectures 4–5, Proposition
6, Proposition 7, Corollary 8, Remark 9, …, Proposition 21); the arXiv
version numbers them by section (Definition 2.1, Propositions 2.2–2.3,
Conjectures 2.4–2.5, Proposition 2.6, Proposition 3.1, Corollary 3.2,
Remark 3.3, …). The corpus cites "Prop. 2.2", "Prop. 2.6" and
"Cor. 3.2" — the arXiv labels — beside the journal reference. The
result pages here are filed under the version-of-record labels and
carry both.

## Digest and reading status

Following Akiyama–Frougny–Sakarovitch [2], every n ∈ N has a unique
expression n = (1/2)(a_k (3/2)^k + a_{k−1} (3/2)^{k−1} + ⋯ + a_0) with
digits a_i ∈ {0, 1, 2} and a_k ≠ 0 if n ≥ 1; ⟨n⟩ = a_k a_{k−1} ⋯ a_0 is
its representation in rational base 3/2, ⟨0⟩ = ε, and 0w is identified
with w; |⟨n⟩| = log_{3/2}(n) + O(1) by Morgenbesser–Steiner–Thuswaldner;
the language L = {⟨n⟩ : n ∈ N} is prefix-closed (Definition 1, page
330). The Collatz function is T(n) = n/2 for n ≡ 0 mod 2 and
(3n + 1)/2 for n ≡ 1 mod 2 (display (1), page 330) — the shortcut map of
this corpus.
[[library/eliahou_verger_gaugry_2025_cras/proposition_2|Proposition 2]]
(page 331; arXiv Proposition 2.2): for n_0 ∈ N \ {0} with
⟨n_0⟩ = a_k ⋯ a_0, a_0 ≡ 2n_0 mod 3 and ⟨n_0⟩ = ⟨n_1⟩ a_0 where
n_1 = (2n_0 − a_0)/3; moreover a_0 = 2n_0 − 3n_1 and a_0 ≡ n_1 mod 2.
Proposition 3 is the odometer: ⟨n⟩ = u0v with v ∈ {1, 2}* gives
⟨n + 1⟩ = u2v^σ, σ the cyclic permutation 2 ↦ 1 ↦ 0 ↦ 2; Table 1 lists
⟨n⟩ for 1 ≤ n ≤ 27. Conjecture 4 (page 331) is the Collatz conjecture
for T; Conjecture 5 (page 332) says the proportion of even numbers among
the iterates T^{(k)}(n_0) tends to 1/2;
[[library/eliahou_verger_gaugry_2025_cras/proposition_6|Proposition 6]]
(page 332; arXiv Proposition 2.6) states that Conjectures 4 and 5 are
equivalent, proved from T^{(k)}(m) ≤ (3.1)^{k_1} m / 2^k for a minimal
counterexample m ≥ 10 and ln 2/ln 3.1 > 0.6. Proposition 7 (page 332;
arXiv 3.1): for w = ⟨n⟩ ∈ L, w1 ∈ L iff n is odd, and then
w1 = ⟨(3n + 1)/2⟩ = ⟨T(n)⟩; w0 ∈ L iff n is even iff w2 ∈ L, and then
w0 = ⟨3n/2⟩ and w2 = ⟨(3n + 2)/2⟩.
[[library/eliahou_verger_gaugry_2025_cras/corollary_8|Corollary 8]]
(page 332; arXiv Corollary 3.2): for odd n, ⟨T(n)⟩ = ⟨n⟩1. Remark 9
(page 333) reads it as the base-3/2 mirror of halving in base 2: the odd
step "just add[s] 1 as rightmost digit". § 3.2–3.3 (pages 333–334)
treat the saturated words ⟨sat(k)⟩ ∈ {1, 2}^k, show
sat(k) = U^{(k)}(0) for U(n) = (3n + 2)/2 (n even), (3n + 1)/2 (n odd),
and § 4 (pages 334–335) poses Question 17, Conjectures 18–19 (the
proportion of 1s in ⟨sat(k)⟩ tends to 1/2; ⟨sat(∞)⟩ is normal),
Question 20 (⟨T(n)⟩ from ⟨n⟩ for even n) and the parity criterion
Proposition 21. Nothing past Corollary 8 is consumed.

The corpus consumes three statements, as coordinates and as a
reformulation, never as a kill. On the theory side, the derivation
package of
[[theory/spine_potential/L606_halving_realizer_correctness/derivation/_index|L606]]
and its
[[theory/spine_potential/L606_halving_realizer_correctness/derivation/derivation|derivation]]
record Corollary 8 as the sign-site convention of the intended Collatz
composition — the map's +1 is the forced digit 1 written at the
least-significant end at each odd node, `[1·w] = 1/2 + r[w]` in their
least-significant-first notation with r = 3/2 — while stating that the
correctness theorem itself uses no Collatz dynamics; the print writes
words most-significant-first and appends the 1 on the right, so their
"prepended" and the print's "rightmost" are the same digit. On the
research side
[[research/spine_potential/g1_tower_kill_l527/routes/afs_tape_dichotomy/_index|afs_tape_dichotomy]]
takes Corollary 8 as its append-1 law (an anchor run of depth d writes
the block 1^d on the base-3/2 tape), verifies its convention against it
on 20 odd controls, and files Proposition 6 as whole-conjecture currency
under its H2-OVERLAP flag; its
[[research/spine_potential/g1_tower_kill_l527/routes/afs_tape_dichotomy/evidence/_index|evidence page]]
builds ⟨n⟩ by Proposition 2's recursion (a_0 = 2n mod 3,
n_1 = (2n − a_0)/3) before profiling the halving edits; and the door
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/unexplored_leads_corner_displacement/_index|unexplored_leads_corner_displacement]]
gates its anchored-forcing leg on the published dictionary "odd
T-step = append digit 1 in base 3/2" and lists the dictionary port as a
citation to verify at probe time. No claim consumes the paper.

**Read status: claims checked.** Definition 1, Proposition 2 with its
two-line proof display, Conjectures 4–5, Proposition 6, Proposition 7,
Corollary 8 and Remark 9 were read clause by clause on the page images
of printed pages 331–332 and of arXiv pages 2, 4 and 5; the rest of both
copies was read in the text layer. Proposition 6's proof was read and is
not verified. The consumers' recursion, append-1 law and even-proportion
equivalence agree with the print; their statement labels are the arXiv
version's, not the version of record's.

## Extracted results

- [[library/eliahou_verger_gaugry_2025_cras/proposition_2|Proposition 2 (arXiv 2.2): the digit recursion of ⟨n⟩]].
- [[library/eliahou_verger_gaugry_2025_cras/proposition_6|Proposition 6 (arXiv 2.6): the even-proportion reformulation]].
- [[library/eliahou_verger_gaugry_2025_cras/corollary_8|Corollary 8 (arXiv 3.2): the append-1 law for odd n]].
