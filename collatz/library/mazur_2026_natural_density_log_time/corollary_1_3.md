---
name: library/mazur_2026_natural_density_log_time/corollary_1_3
title: "Corollary 1.3: raw-time order optimality"
desc: |
  For a natural-density-one set of positive N some m satisfies
  log N/(2 log 2) < m <= C_Coll log N <= 436 log N and Col^m(N) < sqrt(N);
  for every positive N every m with Col^m(N) < sqrt(N) obeys the lower
  inequality, so the log N raw budget is optimal up to a constant. Claims
  checked; proof read, not verified; the lower clock holds for the raw map
  and the square-root target only.
tags: []
sources: []
created: 2026-09-09T23:13:06Z
updated: 2026-09-09T23:13:06Z
---

# Corollary 1.3: raw-time order optimality

[[library/mazur_2026_natural_density_log_time/_index|Source digest]]

***

## Statement

**Corollary 1.3** (Raw-time order optimality; page 4). For a
natural-density-one set of positive integers N, there is an m ∈ N satisfying

    log N/(2 log 2) < m ≤ C_Coll log N ≤ 436 log N,    Col^m(N) < √N.    (6)

For every positive N, whether or not it lies in this density-one set, every
m ∈ N for which Col^m(N) < √N automatically satisfies the first inequality in
(6). Consequently the log N order of the raw time budget in Theorem 1.1 is
optimal up to a multiplicative constant.

Here Col is the raw map of display (1), C_Coll = 1509503/(5000 log 2) from
display (3), and log is natural. The paper adds (page 4): this is an
order-of-growth statement, not a claim that the constant 436 is sharp; for
comparison, Inselmann's fixed-power trajectory results use the much smaller
horizons 3/log(4/3) raw steps and 1/log(4/3) Syracuse steps per log N, the
tradeoff being that one clock here works for every diverging target; and
there is no comparable pointwise lower bound for the Syracuse clock, since
one Syracuse step can remove an arbitrarily large power of two.

## Proof and use

**Read status: claims checked; proof read, not verified.** The statement and
remarks were read clause by clause on the page image of page 4, and the
deduction in Section 7 on the page image of page 16. Lemma 7.1 states
n ≤ 2^m Col^m(n) for all n, m ∈ N (display (62)), because one raw step never
shrinks its input by more than a factor of two; Proposition 7.2 (Pointwise
raw-time lower bound) states that for N > 0, m ∈ N and real b with
Col^m(N) < b one has b > 0 and (log N − log b)/log 2 < m (display (63)).
Applying [[library/mazur_2026_natural_density_log_time/theorem_1_1|Theorem 1.1]]
(ii) to f(N) = √N gives the upper clock on a density-one set, and Proposition
7.2 with log √N = (1/2) log N gives the lower inequality for every raw
witness. Nothing here is verified beyond reading.

Use and cautions. The lower clock is deterministic and pointwise; the upper
clock and the density-one set come from Theorem 1.1 and inherit its
non-claims, including that descent below √N is not arrival at 1. The paper
(page 4) and the publisher's boundary record both confine the lower clock to
this corollary and its square-root target: it says nothing about the general
growing-threshold theorem and nothing about Syracuse time, where equality in
Lemma 7.1 along a chain of halvings has no analog. The formal counterpart
`ndRhinRawCollatzSqrtLogTimeBracket` records natural density one of the set
of positive N having a witness with all four conditions of (6), the pointwise
clause being the separate theorem `Tao.collatz_sqrt_hit_time_lower`; see the
[[library/mazur_2026_natural_density_log_time/formalization|formalization page]].
No corpus page consumes this corollary.
