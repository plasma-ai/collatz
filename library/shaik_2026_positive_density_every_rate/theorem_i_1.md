---
name: shaik_2026_positive_density_every_rate/theorem_i_1
title: 'Theorem I.1: positive density of convergence at every clock above 3/log(4/3)'
desc: |
  There is a computable c_* > 0 such that for every real c > 3/log(4/3) the
  starts x reaching 1 within c log x ordinary steps have lower natural density
  at least c_*; the constant does not depend on c, and the endpoint clock is
  open.
tags: []
sources:
- Idris Ali Shaik, Positive density of Collatz convergence at every rate above
  3/log(4/3), Hexagon preprint hexagon:2610.00523, version 1, Theorem I.1,
  (I.qualitative), (D.vanishingclock) and the endpoint remark of Section 11.
created: 2026-11-02T19:52:09Z
updated: 2026-11-02T19:52:09Z
---

# Theorem I.1: positive density of convergence at every clock above 3/log(4/3)

[[shaik_2026_positive_density_every_rate/_index|Source digest]]

***

## Statement

Let Col be the ordinary map (x/2 for even x, 3x + 1 for odd x; the corpus's
C), let τ_1(x) be the least j ≥ 0 with Col^j(x) = 1, counting the odd step
and every halving, infinite when there is none, and let log be natural. Put
c_0 = 3/log(4/3). There is an explicitly computable constant c_* > 0 such
that for every real c > c_0,

    liminf_{Y → ∞} (1/Y) #{x ≤ Y : τ_1(x) ≤ c log x} ≥ c_*

(page 2). The constant c_* does not depend on c. For each c > c_0 and each
0 < d < c_*, the proportion is at least d at every sufficiently large cutoff,
the cutoff depending on c and d. Even and odd starts are both counted. The
finite certificates and the effective search that define c_* are given in
(D.densityrecipe).

Two consequences are stated beside it on page 2. An elementary maximum
estimate, without the large moment tables, gives the same conclusion with a
smaller constant d_qual > 0 (I.qualitative). Because one constant serves
every clock, there is one set of positive lower density on which
τ_1(x) ≤ (c_0 + η(x)) log x for a nonincreasing η(x) → 0
(D.vanishingclock).

## Scope

The threshold c_0 ≈ 10.428 is the typical ordinary stopping time per log x
in the random model: one Syracuse step costs 3 ordinary steps on average and
shrinks log x by log(4/3) on average. The clock exactly c_0 is not proved,
and the paper notes that the model's mean does not show that smaller clocks
fail (page 63). The theorem asserts neither density one nor the existence of
a natural density. The specialization 10431/1000 = 10.431 compares with
[[mazur_2026_positive_density_log_time/theorem_1_1|Mazur's Theorem 1.1]] at
523/50 = 10.46; the constants are compared on
[[shaik_2026_positive_density_every_rate/proposition_11_4|the Proposition
11.4 page]].

## Proof and read status

The construction is summarized on the
[[shaik_2026_positive_density_every_rate/_index|source digest]]; the source
families are built in Sections 1–8, the counting is in Section 10, and the
clock is varied in (N.everyclock)–(D.everyclock). The Lean development proves
an existence form of the theorem, one positive lower-density constant for
every clock above the threshold (page 98), without the optimized formulas.
Claims checked against the print; proof not verified here.

## Corpus use

[[../wiki/theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715,
the corpus's adaptation of Mazur's Theorem 1.1]], fixes the clock 523/50; this
theorem would extend the conclusion to every clock above c_0, a prospective
strengthening that no corpus page consumes.
