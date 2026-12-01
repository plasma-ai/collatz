---
name: lau_2026_explicit_positive_lower_density/theorem_1_3
title: 'Theorem 1.3: effective positive density of the predecessors of every target'
desc: |
  For every positive t with 3 not dividing t and every N, at least
  floor(t^(-25/11) N/D_A) odd n < N reach t within floor(10.46 log(n/t))
  ordinary steps; the seed is chosen without deciding whether t lies on a
  cycle, so the constant is effective, cycle members included.
tags: []
sources:
- Kenny Lau, Explicit positive lower density for the Collatz Conjecture,
  Hexagon preprint hexagon:2610.00249, version 2, Theorem 1.3, Remarks 1.4
  and 1.5, Lemma 7.2 and Propositions 7.3 and 7.4.
created: 2026-11-02T19:52:09Z
updated: 2026-12-01T07:38:10Z
---

# Theorem 1.3: effective positive density of the predecessors of every target

[[lau_2026_explicit_positive_lower_density/_index|Source digest]]

***

## Statement

Use the ordinary map T (the corpus's C), the Syracuse map S on odd integers
and natural logarithms, as in
[[lau_2026_explicit_positive_lower_density/corollary_1_2|Corollary 1.2]], and
D_A = 2^(2^(2^163)). Let t be a positive integer with 3 ∤ t and put
c(t) = t^(−25/11)/D_A. For every N > 0, at least ⌊c(t)N⌋ odd positive
integers n < N reach t within ⌊10.46 log(n/t)⌋ applications of T, and reach
the odd part of t within ⌊3.4881 log(n/t)⌋ applications of S (page 1). When t
is also odd, Remark 1.4 replaces the odd part of t by t itself. Remark 1.5
(page 2) explains the hypothesis: the only predecessors of a multiple of 3
are its doublings, a set of density zero.

The target t may lie on a cycle, trivial or not, and need not be known to
reach 1; the count is zero for N < t^(25/11) D_A.

## Proof and read status

Proposition 7.1 counts sources for a target that is odd, at least 16^16544,
not S-periodic and in a residue class modulo 3^(d0) where the
generation-9853 weighted density is large (page 22). Proposition 7.3
(page 23) supplies such a seed for every t with 3 ∤ t. Its candidates are the
integers (2^a t − 1)/3, which reach t after one odd step and a halvings;
Lemma 7.2 states that any 3^q consecutive candidates meet every residue class
modulo 3^q exactly once, so two candidates fall in the required class, and
since both have the same image under S, at most one of them is S-periodic.
The resulting seed t1 satisfies 16^16544 t < t1 < D_A t, and
Proposition 7.4 (pages 23–24) carries the count from t1 back to t, every
source of t1 being a source of t. Claims checked against the print.

The formal statement of this theorem, in the public development that the
preprint names, was checked by a local Lean build on 2026-12-01, on the
axioms `propext`, `Classical.choice` and `Quot.sound`. Two readings of the
written proof are also on record: they followed Propositions 7.3 and 7.4 and
the lemmas between Theorem 14.6 and this theorem and found no wrong step, and
neither followed the explicit Fourier bound of Theorem 14.6 to the end by
hand.
[[lau_2026_explicit_positive_lower_density/_index|The source digest]] lists
these checks under "Checks on record", with what each does not cover. The
build checks the formal statement, not the written proof; it is outside the
corpus's Lean tree.

## Scope

This is the effective form of
[[mazur_2026_positive_lower_density_predecessors/theorem_1_1|Mazur's
predecessor-density theorem]], with a clock added. Mazur's constants depend on
the target through a seed whose choice is existential, because it splits on
whether a fixed endpoint is periodic; the two-candidate argument above needs
no such split. The constant decreases with t, and no positive constant can be
uniform over all targets, since their predecessor sets are disjoint whenever
neither target reaches the other.
[[shaik_2026_positive_density_every_rate/theorem_i_2|Shaik's Theorem I.2]]
states an effective constant for every such target by a different root
construction, with every clock above 3/log(4/3).

## Corpus use

For
[[../wiki/research/g2_divergence/b1/root_uniform_predecessor_pressure_l40/doors/literature_transfer/_index|L40's
literature-transfer door]], the theorem is effective and covers targets on
cycles, two of the three losses that door records against the imports, but
its floor ⌊c(t)x⌋ is zero below x = t^(25/11) D_A, so it gives nothing at the
scales of L40's root-uniform bound. That hook is prospective.

Two claims use the theorem.
[[../wiki/theory/g2_divergence/L13524_finite_horizon_criterion/_index|L13524
uses it as stated]], for the ordinary map: a start that fails the conjecture
would send a positive proportion of all starts through a value that does not
drop.
[[../wiki/theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522
is a statement about the counted paths themselves]]: the count in the window
[X/32, X) and a bound for the steps left at every value of a path. It is
proved in Lean on top of the same development and is not a consequence of
the theorem as stated.
