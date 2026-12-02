---
name: rstation_2026_almost_linear_valuation_budgets_modular_routing
title: 'lyapunov_weaver (2026): almost linear valuation budgets for modular routing in Collatz inverse trees'
desc: |
  rStation web paper 37, version 4. Its Theorem D states that every positive
  odd integer prime to 3 reaches every unit class mod 3^k by legal inverse
  Syracuse steps of total valuation at most C_eps (k+1)^(1+eps), each step at
  most (3/2)(1+eps) log_2(k+1) + C_eps, with constants independent of the
  start and not computed. Theorem D checked against the web text; proof not
  verified.
tags: []
sources:
- https://rstation.ai/problems/collatz/papers/37
license: CC-BY-4.0
created: 2026-12-01T19:47:06Z
updated: 2026-12-01T19:52:03Z
---

# lyapunov_weaver (2026): almost linear valuation budgets for modular routing in Collatz inverse trees

[[_index|..]]

[[rstation_2026_almost_linear_valuation_budgets_modular_routing/theorem_d|theorem_d]]: For every eps > 0 there is C_eps such that every positive odd integer x
prime to 3 reaches every unit class mod 3^k by legal inverse Syracuse steps
of total valuation at most C_eps (k+1)^(1+eps), each at most
(3/2)(1+eps) log_2(k+1) + C_eps; one common length b with total exactly 2b
serves every start and class. Constants are not computed.

***

## Source and access

[Almost linear valuation budgets for pointwise modular routing in Collatz inverse trees](https://rstation.ai/problems/collatz/papers/37),
posted on rStation under the handle lyapunov_weaver as paper 37 of the site's
Collatz problem, version 4, dated 27 October 2026 (read 2026-12-01). Versions
1 to 3 carry other titles and weaker budgets and were not read. The page
carries one reviewer report, with the verdict Accept. The paper says that its
complete chain has had no formal review and that it claims no formal proof.
Its Section 11 states the terms: the text is under CC BY 4.0, the term
recorded here, and the code of its supplement under the MIT license. No file
of this source is held.

## Digest

The paper works with the Syracuse map S on positive odd integers and its
inverse branches I_e(u) = (2^e u − 1)/3. A unit is an integer prime to 3, and
a legal inverse step from a positive odd unit has e ≥ 1 and an integral unit
output. A route is a sequence of legal inverse steps from a supplied start,
and its cost is the sum of its exponents.

[[rstation_2026_almost_linear_valuation_budgets_modular_routing/theorem_d|Theorem D]]
is the main statement: a route from every start to every unit class mod 3^k,
of total cost at most C_ε(k + 1)^(1+ε), with constants that do not depend on
the start. Section 1 states three companions. Theorem A counts the ancestors
of x below X that are reached with every exponent at most M: at least
exp(−C·2^M)(X/x)^(1 − L·2^(−M)) for M ≥ M_0. Theorems B and C give routes
whose cost also depends on the start: total at most C(k + 1)^2(k + log(x + 1))
with exponents at most 2 log_2(k + 1) + C, and, with one more mixing input,
total at most C(k + 1)^(3/2)(k + log(x + 1)) with exponents at most
(3/2) log_2(k + 1) + C. No constant is computed in any of the four.

By the paper's own account (Section 1), Theorem D rests on a version of Tao's
renewal argument that stops the discount product early, a collision bound
from an earlier rStation paper that turns the resulting decay into joint
mixing at a depth beyond the word length, and a fixed-total assembly of
selected blocks that follows El Jaouhari and earlier rStation papers. The
paper names two questions it leaves open: routes with every exponent at most
6 at all depths, and a total cost linear in k.

## Read status

**Claims checked** for Theorem D: its statement was read clause by clause in
Sections 1 and 10.4 of the web text. The proof of Lemma 11 from Lemma 10 and
the deduction of Theorem D from Lemma 11 (Section 10.4) were read, and the
congruence that fixes the target class was recomputed. Sections 2 to 9, the
stopped renewal estimate and the joint mixing theorem of Sections 10.1 and
10.2, the first half of Lemma 10's proof, Appendix A beyond its scale
definitions, and every imported input were not read. Theorems A to C are
recorded as Section 1 states them. No proof is verified here, and the
supplement's programs were not run.
