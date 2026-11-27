---
name: stephan_2026_exponent_half_complexity
title: "Stephan (2026): the Evertse–Ferretti interval result for a set of weights, and the exponent 1/2"
desc: |
  Stephan (arXiv:2611.16536v1, 2026, unrefereed) claims that
  Evertse–Ferretti's interval result holds uniformly for a set of weights
  with the same forms (Theorem 2.1), giving limsup p(n)/(n(log n)^η) = ∞
  for every η < 1/2 for base-b expansions of algebraic irrationals,
  continued fractions of degree ≥ 3, and the (3/2)^n steering word
  (Theorems A–C); reported verified in Lean.
tags: []
sources: []
license: CC0-1.0
created: 2026-11-25T05:18:01Z
updated: 2026-11-25T14:39:13Z
---

# Stephan (2026): the Evertse–Ferretti interval result for a set of weights, and the exponent 1/2

[[_index|..]]

[[stephan_2026_exponent_half_complexity/theorem_2_1|theorem_2_1]]: For fixed forms L over a number field and any set C of normalized weight
tuples bounded by a common γ with support in a finite S_1, at most
J = (n + 1)2^(2^n #S_1) exceptional subspaces T(L, c) occur, and one family
of at most J n^(n #S_1) m(n, R, δ) intervals [Q_h, Q_h^ω_0) serves every
c ∈ C; page 4.

[[stephan_2026_exponent_half_complexity/theorem_c|theorem_c]]: With (3/2)^n = m_n + ε_n, m_n the nearest integer, and p_T(k) the subword
complexity of T = (2m_{n+1} − 3m_n), for every real η < 1/2 and every real
C, p_T(k) > Ck(log k)^η for infinitely many k; page 2. An infinitely-often
bound, incomparable with the all-large-k Theorem 1.1 of the steering paper.

***

## Source and access

Ralf Stephan, *The Evertse–Ferretti interval result for a set of weights, and
the exponent 1/2 in three complexity bounds*,
[arXiv:2611.16536](https://arxiv.org/abs/2611.16536) [math.NT]; v1 submitted
12 November 2026, the only version on the arXiv record read on 2026-11-25,
12 pages, date line "October 2026", no journal reference; unrefereed, the
author's affiliation IGDORE. The version read is v1
(`https://arxiv.org/pdf/2611.16536v1`). The arXiv record places it under the
CC0 1.0 Universal public domain dedication. No file of this source is held.

The paper supersedes the author's arXiv:2610.30937v1 (22 October 2026), whose
Theorems 1.1–1.3 state the same three complexity bounds for every exponent
below 1/4 and whose Theorem 1.3 claims to solve Problem 5.2 of the
steering-word paper; only that paper's abstract and the statements of its
Theorems 1.1–1.3 were read, and it is not carded.

## Digest and reading status

The interval result of Evertse and Ferretti (2013, Theorem 2.3) concerns one
tuple L of linear forms over a number field K and one tuple c of weights: the
parameters Q at which the twisted height H_{L,c,Q} has a small value outside an
exceptional subspace T(L, c) lie in O(δ^-2 log δ^-1) intervals [Q_i, Q_i^ω).
[[stephan_2026_exponent_half_complexity/theorem_2_1|Theorem 2.1 (p. 4)]] states
this for a whole set of weight tuples with the same forms, sharing a bound γ_v
at each place and a finite support S_1: at most J = (n + 1)2^(2^n #S_1)
exceptional subspaces occur, and one family of intervals, of a number
independent of the set, serves every weight tuple at once. The proof (§3)
follows Evertse–Ferretti through the three places where a single weight tuple
is used. §4 carries the result to systems of inequalities (Proposition 4.1,
Theorem 4.2) and to solutions of geometrically growing height (Corollary 4.4).

Consequences (p. 2): Theorem A, for an integer b ≥ 2 and a real algebraic
irrational ξ, the number p(n, ξ, b) of length-n blocks of its base-b expansion
exceeds Cn(log n)^η for infinitely many n, for every real C and every η < 1/2
(Bugeaud and Evertse had η < 1/11); Theorem B, the same for the continued
fraction of an algebraic number of degree at least three, for every δ with
0 ≤ δ < 1/2; and
[[stephan_2026_exponent_half_complexity/theorem_c|Theorem C (p. 2)]], the same
for the subword complexity of the steering word of (3/2)^n, for every η < 1/2.
Each is equivalent to limsup p(n)/(n(log n)^η) = ∞. Remark 8.2 (p. 10) argues
that 1/2 is the limit of the method: the intervals come from the δ^-2 blocks
of the auxiliary polynomial, as in the quantitative Roth theorem. The
exponents are ineffective in the sense of Theorem 2.1's last remark: the
number of intervals is explicit and their location is not.

**Formal record.** The paper reports Theorems 2.1 and A–C, the results of §4
and everything they use proved in Lean 4 with Mathlib using only `propext`,
`Classical.choice` and `Quot.sound`, in the repository
[rwst/Subspace-Theorems](https://github.com/rwst/Subspace-Theorems/tree/30cdebcd87e4d990b3f08e1b3828b3bda7883c06),
commit `30cdebc` (p. 3 and Appendix A, pp. 10–11), which the GitHub API dates
2026-10-24; Appendix A lists a declaration for each numbered statement,
Theorem C being `SteeringWord.frequently_lt_complexity_half` in the directory
`Stephan2026a/`. At that commit the repository's `lean-toolchain` file pins
`leanprover/lean4:v4.35.0-rc3`. The Lean kernel soundness
defect disclosed on 2026-08-02 in an
[oss-security advisory](https://openwall.com/lists/oss-security/2026/08/02/1)
affects, as the advisory states the range, all Lean 4 versions up to and
including v4.31.0 and the nightlies through 2026-07-27, fixed in
nightly-2026-07-29; v4.35.0-rc3 lies outside that range. The registry's record
of the repository, read on 2026-11-25, lists five Palomar entries, none for
this paper; the steering-word entry among them registers the qualitative
theorem, not Theorem C. The author's check is reported and not counted:
nothing was built here.

**Read status: claims checked.** Theorem 2.1 was read clause by clause on the
page image of p. 4, and Theorems A, B and C in the text layer of p. 2, with
Proposition 3.1, Lemma 3.2, Proposition 4.1, Theorem 4.2, Corollary 4.4,
Propositions 5.1, 5.2, 7.1 and 7.2, Remarks 8.1–8.3 and Appendix A in the
text layer. The proofs (§§3, 5–7) were read for their structure only; none is
verified here.

## Extracted results

- [[stephan_2026_exponent_half_complexity/theorem_2_1|Theorem 2.1: the interval result for a set of weights]].
- [[stephan_2026_exponent_half_complexity/theorem_c|Theorem C: the steering word's complexity exceeds Ck(log k)^η infinitely often]].

## Corpus hook

Theorem C is the quantitative companion of the superlinear complexity
theorem carded at
[[stephan_2026_steering_word_complexity/theorem_1_1|Stephan's steering-word
Theorem 1.1]]: if correct, it answers that paper's Problem 5.2 (v4, p. 13)
for every exponent below 1/2. The inputs are carded at
[[evertse_ferretti_2013_quantitative_subspace/_index|Evertse–Ferretti (2013)]]
and, for the integer-base line, at
[[adamczewski_bugeaud_2007_digit_complexity/_index|Adamczewski–Bugeaud
(2007)]].
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/novelty_pass_mn_family/_index|L527's
novelty_pass_mn_family lead]] cites the qualitative steering-word theorem as
the one above-κ complexity result it located; this paper is a later
quantitative result on the same word, not yet consumed there.
[[../wiki/problems/diophantine/mahler_three_halves_problem/_index|Mahler's 3/2
problem]] records it among its known results as context on the orbit of 1,
not on Z-numbers.
