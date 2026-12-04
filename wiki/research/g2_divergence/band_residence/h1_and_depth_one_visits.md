---
name: research/g2_divergence/band_residence/h1_and_depth_one_visits
title: Width eight under H1, midpoints and depth-one visits
desc: |
  Pointers to the claim L13569 for three statements on bands of width
  eight: logarithmic residence under H1, two counts of the integers in
  the middle of a path, and the share of pd values of depth one in a
  witness. The page keeps as reports what that claim does not cover: an
  average over translations, and the count of midpoints of high
  disagreement that would exclude a witness, which is not proved.
tags: []
sources: []
created: 2026-12-04T02:40:55Z
updated: 2026-12-04T03:54:25Z
---

# Width eight under H1, midpoints and depth-one visits

[[research/g2_divergence/band_residence/_index|..]]

***

**The three statements of this page are a claim,
[[theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/_index|L13569 (tier 0), which proves them with quantifiers and says which parts rest on a published bound]].
This page points to the claim for each of them. It keeps as reports
what the claim does not cover: an average over translations, and the
count of midpoints that would exclude a witness, which is not
proved.**
[[research/g2_divergence/band_residence/_index|The index of this folder has the notation, what the corpus proves, and what a report is here]].

## Width eight under H1: residence is logarithmic

This is clause (a) of L13569, with its proof. On every orbit, a
stretch of N consecutive odd values, `D_0` of them outside a band
system of width 8 below X, satisfies
`2N <= 35 D_0 + 3 log2(X + 1) + 5K + 27`, where K is the number of its
values that are pd of depth at most 6. On an orbit with H1, K is at
most a finite number `K_0`, and `D_0 <= N/20` gives
`N <= 12 log2(X + 1) + 20 K_0 + 108`. So a divergent orbit with H1
carries no witness of eightfold square-root residence. No divergent
orbit is known, with or without H1.

## Width eight: two counts of midpoints

The statements of this section are clauses of L13569. The count at
one fixed difference is its clause (c1), and the count with few
disagreements, with the exponent `0.48518220...`, is its clause (c2).
The statement on an orbit, that all but a small share of the values of
a witness disagree at every offset, is the first part of its clause
(b2). The control over the rationals is its clause (c3). Clauses (c1),
(c2) and (b2), and clause (c3) from `n = 65` on, are conditional on a
published bound, through L328; the claim's card says how.

**Words of this folder.** The other pages of this folder name the
objects of the claim as follows. A **half** is a list of n advances,
and its **discrepancy** is the number E of the claim. A **passing
midpoint** of a pair of halves is an integer w that passes for the
past list and the future list, in the sense of clause (c); the labels
that show it are a witness. A value z of a path, with its clock n, is
**of high disagreement** when it disagrees at every offset: for every
integer k, more than `n/10` indices i have `S_i^+ - S_i^- != k`. The
two congruences of a passing midpoint are the two tests (N) of
[[research/g2_divergence/band_residence/count_of_l13504_at_width_eight|the section on a next lemma, on the page for the count of L13504 at width eight, which states the lemma that would exclude a witness]],
with the factor 4 cancelled: the number `B(a, b)` there is `4C`. The
paths of 120 steps of the control are the bridges of that page's
section on the limit of the four-piece collision count.

**Reported: the average over translations.** *Report, not derived
here.* This part is not in the claim. The first of the two second
readers of the working text judged it correct as written; the second
did not check it. It rests on two computed bounds, whose programs are
not in the repository. If the future residues
are translated by a residue t modulo `D_+` before the test, the mean
over t of the number of passing midpoints of two clean halves is
between `P^(0.39856095... - o(1))` and `P^(0.43010744... + o(1))`. A
half is **clean** when its advances are those of one phase. The
two exponents are `2 * 133/(120 alpha) - 1` and
`2 * 136/(120 alpha) - 1`; 136 comes from a second computed bound,
that a clean phase has fewer than `2^136` label strings on 120 sites.
So the translation 0, which the orbit uses, is not excluded from being
exceptional by an average. The argument is not restated here.

**What the counts do not give.** Count 1 leaves room for `sqrt(P)`
differences, each with few midpoints: the differences range over an
interval of length `P^(1 + o(1))`. Count 2 needs the two halves to
agree, up to one shift, at nine tenths of the indices, and nothing
forces that on an orbit. The working text gives labels with high
disagreement that pass every finite test once the ceiling `w <= P` is
dropped: past labels all 1, future labels 1 on the first half and 0 on
the second. So the ceiling must be used. The next section says what
is left.

## Width eight on any orbit: depth-one pd visits

A **depth-one pd visit** is a value of a stretch that is pd of depth
one. Clause (b1) of L13569 is the statement on their share: in a
witness more than `lambda N` values are depth-one pd visits, for each
`lambda` below `lambda_0 = (alpha/2 - 67/120)/4 = 0.05853697...`. The
second part of its clause (b2) is the consequence: at least `N/20`
values of a witness lie in U, are depth-one pd visits and are of high
disagreement. So eightfold square-root residence holds if and only if
there is a witness with at least `N/20` such values. Clause (b1) rests
on an exact finite computation, which the claim's evidence reruns; the
consequence is conditional on a published bound, through L328.

**Where this stops.** The corpus has no proof that a witness with at
least `N/20` depth-one pd visits of high disagreement does not exist;
the nearest claims are L13504 (b), which excludes a witness only with
`X^sigma`, `sigma > 0.62041...`, in place of `sqrt(X)`, and L13569,
whose card records the search behind this sentence. The working text
reduces the exclusion to a count of midpoints, which it leaves
unproved.

*Report, not derived here.* The rest of this section is not in the
claim. Both second readers of the working text judged the reduction
below, and the equivalent form by differences, correct; the first
also checked the equivalent form by enumeration on small cases. The
count itself is not proved.

*Open statement (midpoints of high disagreement).* There is
`delta > 0` such that, along the pairs of halves that arise in the
windows of a witness, at most `P^(1/2 - delta + o(1))` passing
midpoints have labels that are of high disagreement and pass the
**depth-one tests**:
the odd part z of w is 1 modulo 4; `e_0^+ >= 2`; and for `0 <= j < n`,
`3 d_j^* <= 3 + 2 S_j^+`, where `d_j^*` is one plus the number of
leading ones in the list `e_j^+, ..., e_(n-1)^+`. The pairs of halves are those
with discrepancies `o(n)` that, outside `o(n)` indices, consist of
`o(n)` runs, each with the advances of one phase.

*Why it suffices.* At a depth-one pd visit z the odd part is 1 modulo
4, the first halving exponent after z is at least 2, and the depth of
the j-th odd value after z is at least `d_j^*`, at `S_j^+` steps of T
after z; present dominance at z then gives each inequality. So the
values counted in the consequence give passing midpoints of this kind,
and summing the open statement over `2^(o(n))` pairs of halves and
over the powers of 2 up to X, as in the proof of clause (b2) of
L13569, would give
`o(sqrt(X))` such values, against `N/20`. A bound `o(sqrt(X))` for the
number of distinct such values of one stretch, with no saving for each
pair of halves, would suffice as well.

*An equivalent form by differences.* For labels with a common middle
label b put `m = D_+ / gcd(D_-, D_+)`, `K = m D_- - P` and
`Delta = C^+ - m C^-`. The working text shows that w is a passing
midpoint
with these labels if and only if `w = (P x + m C^-)/K` for an integer
x with

    x ≡ P^(-1) Delta  (mod D_+),      C^- ≡ -m^(-1) P x  (mod |K|),
    1 <= (P x + m C^-)/K <= P,        v2((P x + m C^-)/K) = 2 - b,

taking `x = m (D_- w - C^-)/P - w` in one direction and reducing
`K w = P x + m C^-` modulo P and modulo `D_+` in the other. Each
`Delta` has `P^(o(1))` such x and then `P^(o(1))` charts, and each
midpoint has `P^(o(1))` differences. So the open statement is the same,
at the level of exponents, as a bound `P^(1/2 - delta + o(1))` on the
number of differences `Delta` that hit their prescribed residue. What
is missing is a count of how often the class of `C^-` modulo `|K|`
meets both lists of charts at the given difference.

**What it does not give.** It excludes nothing by itself: it says what
a witness must contain.
[[research/g2_divergence/band_residence/count_of_centers|The page on where the count of centers stops reports what later counts give for this open statement]].
