---
name: mazur_2026_positive_lower_density_predecessors/theorem_1_1
title: 'Theorem 1.1: positive lower density of the predecessors of a fixed target'
desc: |
  For each positive a with 3 not dividing a there are c_a > 0 and X_a such that
  at least c_a X positive starts below every integer X >= X_a reach a under the
  ordinary map. The constants depend on a and are not effective.
tags: []
sources:
- Lech Mazur, Positive Lower Density of Collatz Predecessors, manuscript
  version 1.0, Theorem 1.1, display (1.3), Section 4 and Remark 4.3.
created: 2026-10-13T12:01:07Z
updated: 2026-12-04T02:04:50Z
---

# Theorem 1.1: positive lower density of the predecessors of a fixed target

[[mazur_2026_positive_lower_density_predecessors/_index|Source digest]]

***

## Statement

Use the **ordinary** Collatz map `C(n) = n/2` for even `n` and
`C(n) = 3n + 1` for odd `n` (the paper's display (1.1); the corpus's `C`,
implemented as `Collatz.collatzC`). Write `x ⇝ a` when `C^t(x) = a` for some
integer `t >= 0`, so every positive integer reaches itself, and let
`P(a) = {x >= 1 : x ⇝ a}`. For a set `A` of positive integers,
`A(X) = #{x in A : 1 <= x < X}`.

For every positive integer `a` with `3 ∤ a` there are a real `c_a > 0` and
an integer `X_a` such that

    P(a)(X) >= c_a X    for every integer X >= X_a.

In particular `P(a)` has positive lower natural density. Each starting
integer is counted once, however many paths lead from it to `a`. The target
may be even, need not be known to reach 1, and may lie on a cycle; no
classification of cycles is assumed. The bound is stated at every integer cutoff
from `X_a` on, not only along a sequence of cutoffs. The constants depend on
`a`: the theorem gives no constant uniform in the target, no density limit
and no time bound.

The hypothesis `3 ∤ a` cannot be dropped: an odd step outputs `3n + 1`,
which is congruent to 1 modulo 3, so every predecessor of a multiple of 3 is
reached by halvings alone and `P(a) = {2^j a : j >= 0}`, a set of density
zero (page 1).

**Effectivity.** The proof takes `c_a = 3/(256 R 3^m)` and `X_a = 32(H + 1)`
(display (4.6)), where the seed `R` is an odd predecessor of `a` with no
positive return under the Syracuse map, `m = 132 R C* + 1` (display (4.3))
with `C*` the mixing constant of the inherited input, and `H` is an integer
at least that input's height `H(R, m)`. Remark 4.3 states that the choice of
`R` is existential, because Lemma 2.1 bounds it by distinguishing whether a
fixed endpoint is periodic; (4.3) and (4.6) therefore give no effective
recipe from the target to the constants and no bound uniform in `a`. If
either of these claims is right, the ineffectivity is not intrinsic to the
statement:
[[lau_2026_explicit_positive_lower_density/theorem_1_3|Lau's Theorem 1.3]] and
[[shaik_2026_positive_density_every_rate/theorem_i_2|Shaik's Theorem I.2]] claim
effective constants for every such target, with a logarithmic clock (each claims
checked; proof not verified); Lau's seed is chosen between two candidates with
the same Syracuse image, at most one of which is periodic, so it needs no case
split on whether the target lies on a cycle.

**The shortcut map.** For `T(n) = n/2` for even `n` and `(3n + 1)/2` for odd
`n`, with predecessor set `P_T(a)`, the paper's display (1.3) is
`P(2a) ⊆ P_T(a) ⊆ P(a)`: a T-orbit is a C-orbit with the even value after
each odd step removed. Applied to `2a`, the theorem therefore gives positive
lower density for T-predecessors as well. Display (1.3) is argued in the text
and is not one of the formal statements (Section 6).

## Proof and read status

**Read status: claims checked; proof not independently verified here.** The
statement, the map, reaching, counting and density conventions, the
necessity remark, display (1.3), the constants (4.3) and (4.6) and Remark 4.3
were read against pages 1–5 of the
[version 1.0 manuscript](https://www.proofatlas.ai/papers/positive-lower-density-collatz-predecessors/paper-v1.pdf).
The proof is assembled on page 5 from Lemma 2.3, Proposition 3.1 and Lemmas
4.1–4.2; the [[mazur_2026_positive_lower_density_predecessors/_index|source
digest]] maps its steps. Proposition 3.1 is the input inherited from the
[[mazur_2026_positive_density_log_time/_index|preceding paper]]; its
derivation in Appendix A (pages 6–8) was read clause by clause and its
citations compared with that paper, as the source digest records, but it is
not verified as a proof.

The public formal declaration is
`CollatzPredecessorDensity.predecessors_positive_lower_density`; the
[[mazur_2026_positive_lower_density_predecessors/formalization|formalization
record]] gives its statement and the reported checks.

## Corpus use

No claim card consumes this theorem; the
[[../wiki/problems/collatz/collatz_conjecture/claims/2026_09_06_mazur|claim
page on the Collatz conjecture]] records it as claimed. Its consequence for
the bad set of starts that never reach 1 is recorded on the
[[mazur_2026_positive_lower_density_predecessors/corollary_1_2|Corollary 1.2
page]]. [[../wiki/research/g2_divergence/growth_ceiling_l984/counting_methods|The
page on counting methods for the growth ceiling]] uses the theorem conditionally: the starts whose
orbit has upper odd density one form an empty set or one of positive lower
natural density, and
[[../wiki/theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984]]
restates that law.
[[el_jaouhari_2026_applegate_lagarias_conjecture_a/theorem_a|El Jaouhari's
Theorem A]] imports the theorem, in its formal form, as the positive-target
half of Applegate and Lagarias's Conjecture A.
