---
name: library/morse_hedlund_1940_sturmian_trajectories/theorem_7_2
title: "Theorem 7.2: irrational Sturmian trajectories are recurrent"
desc: |
  Theorem 7.2 (page 24): any Sturmian trajectory with irrational
  frequency is recurrent with a recurrency function R(n, alpha) uniquely
  determined by alpha; with Condition S (page 22), Theorem 7.1 and the
  definition of R(n) (pages 23-24). The clause that makes the recurrence
  window independent of the word.
tags: []
sources: []
created: 2026-09-09T20:49:41Z
updated: 2026-09-09T20:49:41Z
---

# Theorem 7.2: irrational Sturmian trajectories are recurrent

[[library/morse_hedlund_1940_sturmian_trajectories/_index|Source digest]]

***

## Statement

Setting (§ 7, pages 21–24). An I-trajectory is an indexed two-sided
sequence ⋯c_{−2}c_{−1}c_0c_1c_2⋯ in which each c_i is a or b (7.1);
the class of I-trajectories similar to (shifts of) Λ is the trajectory
Ω represented by Λ. For an m-block x of Ω, a(x) and b(x) are the
numbers of a's and b's in x. Condition S: the a-lengths (b-lengths) of
two m-blocks with the same m differ by at most one; a trajectory whose
blocks satisfy Condition S is a *Sturmian trajectory* (page 22).
Theorem 7.1 (page 22): the trajectories defined by Sturmian series
satisfy Condition S and include all such trajectories except the
b-trajectories ⋯bbbbb⋯ (7.2) and ⋯bbabb⋯ (7.3). A non-special
Sturmian trajectory has the frequency α of any Sturmian series
representing it; a trajectory defined by an irrational or skew series
is termed irrational or skew (page 23). A trajectory Ω is *recurrent*
if corresponding to any positive integer n there exists an integer m
such that each m-block of Ω contains a copy of every n-block of Ω; the
least such m is the n-th *recurrency index* R(n) of Ω and the function
R(n) is the *recurrency function* of Ω (pages 23–24, "cf. SD, p.
827"). A skew Sturmian trajectory is not recurrent; the periodic
Sturmian trajectory with frequency α is represented by T(0, α), is
recurrent, and its recurrency function depends only on α (page 24).
Lemma 7.1 (page 24): a limit trajectory of a Sturmian trajectory with
frequency α is a Sturmian trajectory with frequency α.

**Theorem 7.2** (page 24). Any Sturmian trajectory with irrational
frequency is recurrent with a recurrency function R(n, α) uniquely
determined by α.

Printed argument, as read (page 24): a limit trajectory Ω′ of an
irrational Sturmian trajectory Ω has the same frequency (Lemma 7.1),
so by Theorem 3.7 Ω and Ω′ contain the same chains and hence the same
blocks; the permutation number P(n) of Ω (SD § 6) equals that of Ω′,
so Ω is minimal, and a minimal trajectory is recurrent by Theorem 7.2
of SD; finally the chains and blocks of Ω are exactly those of T(0, α),
so the recurrency function of Ω is that of T(0, α).

## Proof and use

**Read status: claims checked; proof read for its dependencies, not
verified.** Pages 22–24 were read on the page images of the held
archive.org copy. The argument rests on Theorem 3.7 of this paper and
on SD's Theorem 7.2 (recurrent iff minimal, page 828 of the 1938
paper, on
[[library/morse_hedlund_1938_symbolic_dynamics/_index|the SD card]]);
neither is verified here.

Use. The theorem is what lets
[[library/morse_hedlund_1940_sturmian_trajectories/theorem_10_1|Theorem 10.1]]'s
window be quoted for "every word with the same angle":
[[theory/g2_divergence/z/L346_balanced_word_kill/lemma_package|L346's lemma package]]
and the intercept-absorbing step of
[[theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/_index|L583]]
and
[[theory/g2_divergence/z/L584_canonical_word_values_form_all_scale/_index|L584]]
use exactly this independence of the intercept. Cautions: R(n) is
defined on two-sided trajectories, and the corpus's one-sided mechanical
words are rays of the trajectories T(c, α) (Theorem 6.2, page 20); the
theorem asserts recurrence, not a growth rate — the rate is Theorem
10.1's.
