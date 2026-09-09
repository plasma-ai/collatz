---
name: library/ceccherini_grigorchuk_delaharpe_1999_amenability/theorem_7
title: "Theorem 7: the Tarski alternative for pseudogroups"
desc: |
  Theorem 7, the Tarski alternative (arXiv page 5): for a pseudogroup G of
  transformations of a set X, exactly one holds -- G is amenable (has a
  G-invariant mean on X) or X has a paradoxical G-decomposition; and the
  version normalized on a non-empty subset A.
tags: []
sources: []
created: 2026-09-09T17:52:13Z
updated: 2026-09-09T17:52:13Z
---

# Theorem 7: the Tarski alternative for pseudogroups

[[library/ceccherini_grigorchuk_delaharpe_1999_amenability/_index|Source digest]]

## Statement

Setting (Definition 1, pages 2–3; Definitions 4 and 5, page 4, of the
arXiv copy). A pseudogroup G of transformations of a set X is a set of
bijections gamma: S -> T between subsets S, T of X such that (i) the
identity X -> X is in G, (ii) the inverse of every element is in G,
(iii) the composition delta gamma: S -> U of gamma: S -> T and
delta: T -> U in G is in G, (iv) the restriction gamma|S': S' -> gamma(S')
of gamma in G to any subset S' of S is in G, and (v) a bijection between
subsets of X whose restrictions to the pieces of some finite partition of
its domain lie in G lies in G. For gamma: S -> T in G, alpha(gamma) = S
and omega(gamma) = T. A G-invariant mean on X is a mapping
mu: P(X) -> [0, 1] which is finitely additive
(mu(S_1 ∪ S_2) = mu(S_1) + mu(S_2) for disjoint S_1, S_2), invariant
(mu(omega(gamma)) = mu(alpha(gamma)) for all gamma in G) and normalized
(mu(X) = 1); for A in X, a G-invariant mean on X normalized on A is a
mapping mu: P(X) -> [0, ∞] which is finitely additive and invariant with
mu(A) = 1. The pseudogroup G is amenable if there exists a G-invariant
mean on X. A paradoxical G-decomposition of X is a partition
X = X_1 ⊔ X_2 such that there exist gamma_j in G with alpha(gamma_j) = X_j
and omega(gamma_j) = X for j = 1, 2. For a non-empty subset A of X, G_(A)
is the pseudogroup of the elements of G with domain and range inside A
(Example 2 (iv), page 3).

Theorem 7 (Tarski alternative), page 5. Let G be a pseudogroup of
transformations of a set X. Exactly one of the following holds:

- either G is amenable,
- or there exists a paradoxical G-decomposition of X.

Let moreover A be a non-empty subset of X and let G_(A) be the pseudogroup
obtained by restriction of G, as in Example 2 (iv). Exactly one of the
following holds:

- either there exists a G-invariant mean on X normalized on A,
- or there exists a paradoxical G_(A)-decomposition of A.

Remark 6 (i), page 4, is the easy half: a paradoxical decomposition
cannot exist when G is amenable, because 1 = mu(X) = mu(X_1) + mu(X_2)
= 2 is impossible.

## Proof and use

**Read status: claims checked; proof not verified.** The statement, the
definitions above and the paragraph locating the proof were read on the
page images of pages 2–5 of arXiv:1603.04212v1 (SHA-256 `9e4ddbf7…`,
identified on the source digest). The paper attributes the theorem to
Tarski ([Tar1]–[Tar3]), notes a Hahn–Banach proof written up in [HS1],
and derives the first statement from
[[library/ceccherini_grigorchuk_delaharpe_1999_amenability/theorem_25|Theorem
25]] together with Theorem 32 (Chapter III, pseudogroups of bounded
perturbations of the identity on metric spaces) through its Hall–Rado
theorem (Theorem 35); the second statement is sketched on page 5 by
extending a G_(A)-invariant mean on A to a mean on X normalized on A.
Theorems 32 and 35 were not read.

In the corpus,
[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/tight_groupoid_localization/_index|L526's
tight_groupoid_localization lead]] cites the theorem for the dichotomy
"invariant mean or paradoxical decomposition, never both, never neither"
that makes "amenable or paradoxical" well-posed for the Collatz germ
pseudogroup. Cautions: the theorem is stated for pseudogroups in the
sense of Definition 1, so a family of partial bijections -- the lead's
inverse monoid of Collatz germs with residue-class domains -- must first
be closed under restriction to arbitrary subsets and under finite
gluing, the way Example 2 (i) closes a group action; and the invariant
mean it produces is invariant on every subset of every domain. Which
side holds for that pseudogroup is not decided anywhere in the corpus,
and no claim consumes the theorem.
