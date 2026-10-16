---
name: belgikar_2024_new_applications_ergodic_theory_sets_differences
title: "Belgikar, Bergelson, Black and Kruzel (2024): New Applications of Ergodic Theory to Sets of Differences"
desc: |
  Reproves and generalizes the Stewart-Tijdeman and Ruzsa theorems on
  difference sets of sets of positive upper density by pointwise ergodic
  methods: sparsified differences along [n^c], amenable groups with tempered
  Følner sequences, and cancellative semigroups. Context, one step removed,
  for the density arguments of the positive-density convergence frontier.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-04T09:21:15Z
updated: 2026-10-15T23:40:39Z
---

# Belgikar, Bergelson, Black and Kruzel (2024): New Applications of Ergodic Theory to Sets of Differences

[[_index|..]]

[[belgikar_2024_new_applications_ergodic_theory_sets_differences/belgikar_2024_new_applications_ergodic_theory_sets_differences.pdf|belgikar_2024_new_applications_ergodic_theory_sets_differences.pdf]]: ...

***

Kabir Belgikar, Vitaly Bergelson, Gabriel Black, David Kruzel, New Applications
of Ergodic Theory to Sets of Differences. arXiv preprint (2024).
arXiv:2412.01185. The copy read for this card is arXiv:2412.01185v2 (19 July
2025), and the theorem labels below are that version's.

The paper gives a short ergodic proof of Ruzsa's theorem (their Theorem 1.1: for
S_1,...,S_k of positive upper density there is S with d(S) >= prod dbar(S_i) and
Delta_1(S) contained in the intersection of the Delta_2(S_i), with that
intersection syndetic) and then extends it in two directions. Theorem 1.2
handles the sparsified difference sets Delta_{1,c} and Delta_{2,c} defined via
[n^c] for non-integer c > 0, keeping the sharp bound d(S) >= prod of the upper
densities and showing the intersection D_c is thick; Theorem 1.3 covers integer
c with d(S) > 0 and D_c syndetic. Theorem 1.5 (proved as Theorem 4.9)
generalizes the whole statement to a countably infinite amenable group with
arbitrary left Folner sequences and one left tempered sequence, and Theorem
4.24 extends it to cancellative amenable semigroups; Section 5 gives tempered
Folner sequences in (N,+), (N,times), the Heisenberg group and locally finite
groups.
The engine is pointwise ergodic theory, in particular Lindenstrauss's pointwise
theorem for tempered Folner sequences, together with a Poincare-recurrence
extension. Its Theorem 4.1, which allows any Folner sequence, applied along
intervals on which a set has density tending to its upper Banach density, gives
bounded gaps for the infinite-difference set of every set of positive upper
Banach density.

Source: <https://arxiv.org/abs/2412.01185v2>. The arXiv record
(https://arxiv.org/abs/2412.01185, read 2026-10-02) names the Creative Commons
Attribution 4.0 license.

**Results.**

- Theorem 1.1 (Ruzsa): Restated classical result: for S_i of positive upper
  density there is S with d(S) >= prod dbar(S_i), Delta_1(S) inside the
  intersection D of the Delta_2(S_i), and D syndetic with at most
  prod 1/dbar(S_i) translates covering Z.
- Theorem 1.2: For non-integer c > 0, the analog with Delta_{1,c}, Delta_{2,c}
  holds with d(S) >= prod of upper densities and D_c thick.
- Theorem 1.3: For integer c, the same containment holds with d(S) > 0 and D_c
  syndetic (but possibly not thick).
- Theorem 1.5 / Theorem 4.9: Amenable-group version: for a countably infinite
  amenable group with left Folner sequences G (tempered), F_1,...,F_k, there is
  S with d_G(S) >= prod of the upper F_i-densities and Delta_1(S) inside the
  intersection of the Delta_2(F_i,S_i), which is syndetic.
- Theorem 4.24: Extension of Theorem 4.9 to countably infinite cancellative
  amenable semigroups via embedding into the group of quotients; there the
  right translates D m_i^{-1} cover G, and the left translates too when G is a
  group.

## Bears on

**Bears on.** Context and a possible technique, one step removed, not a
consumed result. The
[[../wiki/research/frontiers|frontier map's section on positive-density convergence]]
concerns sets of positive integers of positive lower natural density: the
explicit set of starts that reach 1 in logarithmic time in
[[../wiki/theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715]],
and the set of starts that never reach 1, which the corollary of the
[[mazur_2026_positive_lower_density_predecessors/_index|predecessor-density note]]
makes either empty or of positive lower density. The paper gives sets of
positive upper density structure through their difference sets: Ruzsa's
theorem and its extensions find a set $S$ of positive density whose difference
set $\Delta_1(S)$ lies in the intersection of the $\Delta_2(S_i)$, and make that
intersection syndetic, or thick for the sparsified differences of Theorem 1.2,
by pointwise ergodic theorems along tempered Følner sequences. Nothing in that
section uses difference sets; the results concern the additive structure of a
fixed set, not the Collatz map acting on it, and no lead or claim consumes the
paper.
