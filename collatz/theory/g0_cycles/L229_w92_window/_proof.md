---
name: theory/g0_cycles/L229_w92_window/_proof
desc: |
  Proof of L229 (Theorem 6): the two-sided window lemma proved
  self-contained, the lower end from the corner margin, the upper end
  by the width-test contradiction at floor X*, and the certified
  second-window closure (m2 = 91 premise margin, the m2 = 90 branch,
  the Cor-5 cap).
tags: []
sources: []
created: 2026-07-23T17:05:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/g0_cycles/L229_w92_window/_proof

***

## Setting

Notation as in
[[theory/g0_cycles/L227_w92_cor5_population/_proof|L227's proof]]: the
shortcut map C, exponent data (K, A = K + L), delta = log2(3),
Lambda = A ln2 - K ln3, the verified floor X0 = 2^71 - 1, and the
corner cell (q', p') = (q_43, p_43) with Lambda(q') = eps_43 ln2 in
[8.900755224e-23, 8.900755225e-23]. Stated hypotheses: C2, C7, C8 (as
in L227) and Theorem 21' (claim L183; the width test as restated in
[[theory/g0_cycles/L228_w92_width_kill/_proof|L228's proof]]).

## The exponent pair

By [[theory/g0_cycles/L227_w92_cor5_population/_index|L227]], every
nontrivial 92-cycle at the verified floor sits at one of nine
exponent pairs; by [[theory/g0_cycles/L228_w92_width_kill/_index|L228]], the
width test at floor X0 kills all but candidate 1. Hence
(K, K + L) = (q', p'), and L = p' - q' = 120287136981023372109
exactly.

## Lemma 2 (two-sided window; self-contained)

Any m-cycle with margin Lambda and minimal element x_min satisfies

    (1 - (2/3)^{k_{i0}})/Lambda - 1 < x_min < m/Lambda,

where k_{i0} is the climb length at the minimal minimum; in
particular x_min > 1/(3 Lambda) - 1 unconditionally.

*Proof.* By Lemma 1 (the block ledger, proved in L227's _proof.md),
Lambda = Sum_i lambda_i with every lambda_i > 0 and
lambda_i = ln(1 + c_i/n_i), c_i = 1 - (2/3)^{k_i} in [1/3, 1).

Lower bound: with i0 the index of the minimal minimum and
u = c_{i0}/x_min, positivity of the other terms gives
Lambda > ln(1 + u) > u/(1 + u); multiplying by (1 + u) > 0 yields
Lambda (1 + u) > u, i.e. u (1 - Lambda) < Lambda. For every
Lambda > 0 this gives
x_min > c_{i0} (1 - Lambda)/Lambda = c_{i0}/Lambda - c_{i0} >
c_{i0}/Lambda - 1 (for Lambda >= 1 the right side is nonpositive and
the bound is trivial; for 0 < Lambda < 1 divide by (1 - Lambda) > 0
and use x_min = c_{i0}/u). Since c_{i0} >= 1/3, also
x_min > 1/(3 Lambda) - 1.

Upper bound: every n_i >= x_min, so
lambda_i < ln(1 + 1/n_i) <= ln(1 + 1/x_min) < 1/x_min, and summing
the m blocks gives Lambda < m/x_min, i.e. x_min < m/Lambda. QED

(The upper bound re-derives the Cor-5 cap self-containedly at the
minima-only level; at the corner cell it reads
x_min < 92/Lambda(q') = 1.033620e24.)

## The window lower end

At the corner cell Lemma 2 gives x_min > 1/(3 Lambda(q')) - 1, whose
certified enclosure is pinned both ways:

    3.745000e21 < 1/(3 Lambda(q')) - 1 < 3.745001e21,

with 8-digit value 3.74500056e21 = 1.586 X0 -- a floor lift strictly
above the verified floor, from the margin alone. As a strict lower
bound the 7-digit print rounds DOWN: x_min > 3.745000e21. (The
half-up print 3.745001e21 of earlier records over-claims by ~4.4e14;
the certified two-sided enclosure above is the reconciliation, and
the corrected direction is part of the statement of record.)

## The window upper end

Let X* := ceil(1/(Lambda(q') - wsum(q', 91))) =
17233559145553948757361, the width-equals-margin point of the
surviving cell (the ceil-enclosure is exact: both enclosure endpoints
yield the same integer; this is the closing price of L230, derived
independently here). Suppose a 92-cycle had x_min - 1 >= X*. Then all
its elements exceed X*, and Theorem 21' applies at floor xbar = X*
with m2 = 91 (premise certified at X* itself):

    Lambda(q') < 1/X* + wsum(q', 91).

But X* >= 1/(Lambda(q') - wsum(q', 91)) gives
1/X* <= Lambda(q') - wsum(q', 91), i.e.
1/X* + wsum(q', 91) <= Lambda(q') -- contradiction. Hence
x_min - 1 < X*, i.e. x_min <= X* < 1.723356e22 (exact integer
comparison); the boundary value x_min = X* itself is NOT excluded
by this test (the kill fires only when every element exceeds X*).
QED

## Single window (the second-window caveat, closed)

Under the any-floor reading of Theorem 21' used above -- the test
invoked at the fixed floor X* -- the upper end already follows with
no case analysis. The stronger claim certified here is that even the
maximal-floor framing (running the test only at xbar = x_min - 1,
whose premise degrades as x_min grows) admits no second window above
the premise's ceiling:

- The m2 = 91 premise S(91) log2((162/97) xbar) <= (91/92) q' fails
  only above xbar_max(91) = (97/162) 2^{v_91(q')} = 1.9326714e22,
  which exceeds X* by a certified 12.15 percent (enclosure inside
  (12.1458, 12.1459) percent).
- For floors xbar in (X*, xbar_max(91)]: the m2 = 91 test kills --
  xbar >= X* is exactly the kill condition.
- For floors above xbar_max(91): the m2 = 90 branch applies
  (B1/3 = (97(92-90) + 73)/(162 xbar) = 267/(162 xbar); premise valid
  up to xbar_max(90) = (97/162) 2^{v_90(q')} = 1.15e35, certified at
  the integer floor 10^25). Its kill threshold is
  X*(90) = (267/162)/(Lambda(q') - wsum(q', 90)) = 1.8516947e22
  < xbar_max(91) (certified separation) -- so every such floor
  already kills.
- No hypothetical corner cycle escapes upward: Lemma 2's cap
  x_min < 92/Lambda(q') = 1.033620e24 < xbar_max(90) (certified), so
  the m2 = 90 branch covers every floor the cap allows.

Hence x_min is confined to the single interval
(3.745000e21, 1.723356e22). QED

## Remarks

The premise margin history is part of this theorem's record: an
earlier print gave the m2 = 91 margin as 0.12 percent with
xbar_max ~ 1.7255e22; the certified values are 12.15 percent and
1.9326714e22, and together with the closure chain above the
correction STRENGTHENS the theorem -- the "razor-thin union-window"
subtlety of the earlier framing is retired, not repaired around.

The twin gate for the window machinery lives on its inputs: the
pinning leg on [[theory/g0_cycles/L227_w92_cor5_population/_index|L227]]
(mirrored pinning admits all three realized 3n-1 cycles) and the kill
leg on [[theory/g0_cycles/L228_w92_width_kill/_index|L228]] (the mirrored
width test admits them at factors 2.5x-4.2x). The window statement
itself quantifies over hypothetical 92-cycles of the 3n+1 map only.
