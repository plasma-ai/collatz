---
name: khinchin_continued_fractions/theorem_17
title: "Theorem 17: convergents are best approximations of the second kind"
desc: |
  Theorem 17 (page 26): every convergent is a best approximation of the
  second kind (page 24: c/d != a/b and 0 < d <= b imply |d alpha - c| >
  |b alpha - a|), with one trivial exception, p_0/q_0 = a_0/1 when
  alpha = a_0 + 1/2; Theorem 16 (page 24) is its converse.
tags: []
sources: []
created: 2026-09-09T20:42:29Z
updated: 2026-10-07T19:32:56Z
---

# Theorem 17: convergents are best approximations of the second kind

[[khinchin_continued_fractions/_index|Source digest]]

***

## Statement

Definition (page 24). A rational fraction a/b (b > 0) is a best
approximation of the second kind of a number alpha if the inequalities
c/d != a/b and 0 < d <= b imply

    |d alpha - c| > |b alpha - a|.

(The best approximations of Theorem 15, called of the first kind on page
24, compare |alpha - c/d| with |alpha - a/b| instead; page 24 shows that
every best approximation of the second kind is one of the first kind and
that the converse fails.)

THEOREM 16 (page 24). A best approximation of the second kind is always
a convergent.

THEOREM 17 (page 26). Each convergent is a best approximation of the
second kind, with a single trivial exception: when

    alpha = a_0 + 1/2,    p_0/q_0 = a_0/1,

the convergent p_0/q_0 is not one. The print's preliminary remark (page
26) explains the exception: for alpha = a_0 + 1/2 the fractions a_0/1
and (a_0 + 1)/1 are equally close in the sense of the second kind,
|1 . alpha - (a_0 + 1)| = |1 . alpha - a_0|, so a_0/1 fails the strict
inequality.

## Proof and use

**Read status: claims checked; proof not read.** The definition and the
two theorems were read on the page images of pages 24-27 of the held
1964 Chicago copy (identified on the source digest); the proofs (pages 25-28)
were not read for verification. In the corpus's notation Theorem 17 says: for a
convergent p_n/q_n of alpha and integers c, d with 0 < d <= q_n and c/d !=
p_n/q_n,
|d alpha - c| > |q_n alpha - p_n|, outside the trivial exception.

[[../wiki/theory/g2_divergence/cyc/L235_theorem_ba_repaired_pin/_proof|L235's
Theorem BA]] states |q alpha - p| >= |q_n alpha - p_n| for all integers
p, q with 1 <= q < q_{n+1}, proves it on the page, and adds that Theorem
17 "is the textbook statement for 1 <= q <= q_n", that the range
q_n < q < q_{n+1} "follows from his Theorem 16 together with the strict
decrease of |q_k alpha - p_k| in k", and that "the proof is included so
this page stands alone";
[[../wiki/research/g2_divergence/cyc/theorem_ba_repaired_pin_l235/doors/attack_theorem_ba_repair/_index|attack_theorem_ba_repair]]
repeats the pin and notes the printed range. The printed Theorem 17 is
the range 0 < d <= q_n of Theorem BA (strict, with the trivial
exception); the range q_n < q < q_{n+1} is not in its statement, and
reaching it from the book needs Theorem 16 together with the decrease of
|q_k alpha - p_k|, which the print derives inside the proof of Theorem
17 (pages 27-28). The page's own proof, not the citation, carries the
claim.
