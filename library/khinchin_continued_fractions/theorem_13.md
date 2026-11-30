---
name: khinchin_continued_fractions/theorem_13
title: "Theorem 13: the lower error bound 1/(q_k (q_{k+1} + q_k))"
desc: |
  Theorem 13 (page 15): for all k >= 0, |alpha - p_k/q_k| >
  1/(q_k (q_{k+1} + q_k)), the lower bound that supplements Theorem 9,
  under the convention excluding a last element equal to 1.
tags: []
sources: []
created: 2026-09-09T20:42:29Z
updated: 2026-11-30T02:57:01Z
---

# Theorem 13: the lower error bound 1/(q_k (q_{k+1} + q_k))

[[khinchin_continued_fractions/_index|Source digest]]

***

## Statement

In the setting of section 4 (natural elements; finite fractions with last
element 1 excluded), Khinchin shows on page 15 that the intermediate
fraction (p_k + p_{k+1})/(q_k + q_{k+1}) lies between p_k/q_k and alpha,
with equality in the resulting bound impossible under that convention,
and concludes:

THEOREM 13 (page 15). For all k >= 0,

    |alpha - p_k/q_k| > 1/(q_k (q_{k+1} + q_k)).    (21)

The print adds that this lower bound "supplements the inequality
exhibited in Theorem 9, which provides an upper bound for the same
difference"; section 6 (page 20) restates the pair as
1/(q_n (q_n + q_{n+1})) < |alpha - p_n/q_n| <= 1/(q_n q_{n+1}), with a
non-strict upper sign although the sentence introducing the display
concerns an irrational alpha.

## Proof and use

**Read status: claims checked; proof not read.** Read on the page images
of page 15 and of the restatement on page 20 of the 1964 Chicago
copy (identified on the source digest). Multiplied by q_k it reads
|q_k alpha - p_k| > 1/(q_{k+1} + q_k).

[[../wiki/theory/g2_divergence/cyc/L235_theorem_ba_repaired_pin/_proof|L235]]
records the same bound, "|q_n alpha - p_n| > 1/(q_n + q_{n+1}) = 1/s_n is
the pair-sum bound the chaining uses", as a side statement proved on the
page without citing the book; that page's citation is to
[[khinchin_continued_fractions/theorem_17|Theorem 17]]. With
[[khinchin_continued_fractions/theorem_9|Theorem 9]] the bound
gives the strict decrease |q_{k+1} alpha - p_{k+1}| < 1/q_{k+2} <=
1/(q_{k+1} + q_k) < |q_k alpha - p_k| that
[[../wiki/theory/g0_cycles/L46_records_are_rungs/_proof|L46]] lists among its
standard facts; the print makes that inference only inside the proof of
Theorem 17 (pages 27-28), not as a numbered theorem.
[[../wiki/theory/g0_cycles/L13505_cycle_spread_five_halves/_proof|L13505's proof, Lemma 6.1]],
uses bound (21) as stated, for the convergents of log_2 3 with
denominator up to a cap.
