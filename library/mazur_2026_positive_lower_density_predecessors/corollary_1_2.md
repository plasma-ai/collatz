---
name: mazur_2026_positive_lower_density_predecessors/corollary_1_2
title: 'Corollary 1.2: the starts not reaching 1 are empty or of positive lower density'
desc: |
  Either every positive integer reaches 1 under the ordinary map, or the starts
  that do not reach 1 have positive lower natural density; so convergence to 1
  on a set of upper natural density one would imply the conjecture.
tags: []
sources:
- Lech Mazur, Positive Lower Density of Collatz Predecessors, manuscript
  version 1.0, Corollary 1.2 and Section 5.
created: 2026-10-13T12:01:07Z
updated: 2026-11-25T15:23:08Z
---

# Corollary 1.2: the starts not reaching 1 are empty or of positive lower density

[[mazur_2026_positive_lower_density_predecessors/_index|Source digest]]

***

With the ordinary map and the counting convention of
[[mazur_2026_positive_lower_density_predecessors/theorem_1_1|Theorem 1.1]],
let `G = P(1)` be the positive integers that reach 1 and `E` the other
positive integers; `E` would contain the starts of a nontrivial cycle and of
an unbounded orbit, and the paper does not assert that either exists.
Corollary 1.2
(page 1) states: either every positive integer reaches 1, or `E` has
positive lower natural density; consequently, if `G` has upper natural
density one, every positive integer reaches 1.

The proof (Section 5, pages 5–6) uses two facts. Every positive orbit reaches
a value not divisible by 3: for `n = 2^j u` with `u` odd, `C^(j+1)(n)` is
`3u + 1`. And failing to reach 1 is invariant in both directions along a
path: a start whose path reaches a value that reaches 1 reaches 1 itself, and
if the path from `n` to `a` passes through 1 first, then `a` lies on the
cycle 1, 4, 2 and reaches 1. So a start in `E`, its orbit value `a` with
`3 ∤ a`, and every predecessor of `a` all lie in `E`, and Theorem 1.1 at `a`
gives `E(X) >= cX` for every integer `X >= X0`. If `G` had upper density
one, some `X >= X0` would have `G(X) >= (1 - c/2)X`, while `G(X) + E(X)` is
at most `X`.

The paper's form of the hypothesis, the one its formal statement uses, is:
for every `ε > 0` and every integer `N` there is an integer `X >= N`,
`X > 0`, with `G(X) >= (1 - ε)X`. The premise is not proved, and the paper
notes that no finite computation can establish it; the converse holds
trivially. The invariance is what the argument needs: properties measured
against the starting value, such as descent below it or a time bound, are
not invariant along orbits and cannot replace convergence to 1 here
(page 6).

**Read status: claims checked.** The statement, the Section 5 argument and
the formal form of the hypothesis were read on pages 1 and 5–6 of the
[version 1.0 manuscript](https://www.proofatlas.ai/papers/positive-lower-density-collatz-predecessors/paper-v1.pdf);
this does not independently verify Theorem 1.1, on which both assertions
depend. The public formal declarations are
`CollatzPredecessorDensity.nonconvergence_positive_lower_density_of_counterexample`
and
`CollatzPredecessorDensity.universal_reaches_one_of_arbitrarily_dense_convergence`;
see the [[mazur_2026_positive_lower_density_predecessors/formalization|formalization
record]].

## Corpus use

The set `E` is the bad set `B` of
[[../wiki/theory/g2_divergence/b1/L9_bad_set_structure/_index|L9]]. The first
assertion is a linear form of
[[../wiki/theory/g2_divergence/b1/L83_asymptotic_size_floor/_index|L83]](b):
if `B` is nonempty, then for every real `x >= X0`, with `X` the integer
`floor(x) + 1`, the count `N_B(x)` equals `E(X)`, which by the corollary
is at least `cX` for `X >= X0`, and `cX > cx`. The threshold and `c` are
not effective, as
in L83(b), and the effective leg L83(c) is untouched. L83 keeps its
refereed x^0.84 import, since this source is unrefereed and only claims
checked here; its card records the comparison. The same invariance places
the predecessors of any orbit value in the orbit's fate, so that, by
Theorem 1.1, if some orbit diverges, the starts whose orbits diverge would
have positive lower natural density, and if a nontrivial cycle exists, so
would the starts that enter it, taking for `a` an orbit value not divisible
by 3.

The second assertion makes a zero-density statement about `B` as strong as
the conjecture: by the corollary, lower natural density zero for `B` already
forces `B` to be empty. The
[[../wiki/research/g2_divergence/b1/bad_set_structure_l9/doors/density_zero_via_tree_bounds/_index|density-zero
door of L9]] and the
[[../wiki/research/g2_divergence/b1/power_law_size_floor_l81/doors/density_clash/_index|density-clash
door of L81]] record what this changes for them.
