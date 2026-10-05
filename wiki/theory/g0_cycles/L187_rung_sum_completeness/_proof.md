---
name: theory/g0_cycles/L187_rung_sum_completeness/_proof
title: Proof of L187 (rung-sum completeness at the (19, 22) instance)
desc: |
  Proof of L187: window lemma (wrap branch dies against
  max E = beta_1 - beta_22 < 1/2), parity and depth forcing of the
  anchor into {19, 21} by telescoped stack bounds, additivity, the
  converse, and the exact sharpness witness q_21 - q_18.
tags: []
sources: []
created: 2026-07-23T16:45:13Z
updated: 2026-07-23T16:45:13Z
---

# Proof of L187 (rung-sum completeness at the (19, 22) instance)

***

Margin convention: delta(x) = ceil(x theta) - x theta, theta = log2 3.
Continued-fraction terms a_j of theta (a_1 = a_2 = 1), convergents
p_j/q_j, beta_j = |q_j theta - p_j|, eta_j = q_j theta - p_j =
(-1)^j beta_j, eps* = beta_18 + beta_21.

**Classical input (cited, not re-proved).** Ostrowski numeration
([[../library/ostrowski_1922_hamburg/ostrowski_numeration|Ostrowski 1922]]; see
Rockett-Szuesz, *Continued Fractions*, or Allouche-Shallit, *Automatic
Sequences*, ch. 3, Theorem 3.9.1): every integer
0 < b < q_{m+1} has a unique representation b = sum_{j=0}^{m} c_j q_j
with 0 <= c_0 <= a_1 - 1, 0 <= c_j <= a_{j+1} for j >= 1, and
c_j = a_{j+1} forcing c_{j-1} = 0. With that expansion,

E(b) := b theta - sum_j c_j p_j = sum_j c_j eta_j = sum_j c_j (-1)^j beta_j,

and the recurrence beta_{j+1} = beta_{j-1} - a_{j+1} beta_j holds (from
the integer recurrences on p_j, q_j once the sign alternation of eta_j
is fixed). The certified numeric legs consumed below: the tail
(a_19, a_20, a_21, a_22, a_23) = (1, 15, 1, 9, 2); the anchors
q_19 = 397,573,379, q_21 = 6,586,818,670, q_22 = 65,470,613,321; the
sign alternation of eta_j on the indices used; eps* > 2.44e-9; and the
per-hit ceil identities. All are re-certified by `evidence/main.py`.

Fix b in [1, q_22) with delta(b) < eps*, and its Ostrowski digits
c_0..c_21 (b < q_22 means no digit above index 21).

**Step 0 (window: E(b) lies in (-eps\*, 0)).** {b theta} = {E(b)}, and
delta(b) < eps* < 1/2 means E(b) is congruent to -delta(b) modulo 1. The
positive part of E is at most the full even stack, which starts at j = 2
because c_0 <= a_1 - 1 = 0, so E(b) <= sum over even j in [2, 20] of
a_{j+1} beta_j = beta_1 - beta_21 < beta_1 - beta_22 < 1/2 < 1 - eps*.
Hence the wrap branch E in (1 - eps*, 1) is empty and E(b) itself lies
in (-eps*, 0), with delta(b) = -E(b) = |E(b)|. (The bound |E| < 1 alone
would not exclude the wrap branch; the max-E bound is what does.)

Let m = min{ j : c_j != 0 }.

**Step 1 (telescopes).** For any index range of step 2 the recurrence
gives a_{j+1} beta_j = beta_{j-1} - beta_{j+1}, so a one-sided full
stack telescopes: sum over j = r, r+2, ..., s of a_{j+1} beta_j =
beta_{r-1} - beta_{s+1}.

**Step 2 (m even is impossible).** Suppose m even, c_m >= 1. The
negative part of E(b) is N = sum over odd j > m of c_j beta_j. By
admissibility c_{m+1} = a_{m+2} would force c_m = 0, so
c_{m+1} <= a_{m+2} - 1, and by Step 1 (odd stack from m+3 to 21),
N <= (a_{m+2} - 1) beta_{m+1} + (beta_{m+2} - beta_22) =
beta_m - beta_{m+1} - beta_22, using a_{m+2} beta_{m+1} =
beta_m - beta_{m+2}. Hence E(b) >= c_m beta_m - N >=
beta_{m+1} + beta_22 > 0, contradicting E(b) < 0. (Edge m = 20:
N = c_21 beta_21 <= (a_22 - 1) beta_21 directly, so E >=
beta_20 - 8 beta_21 = beta_21 + beta_22 > 0, same conclusion.) So m is
odd.

**Step 3 (odd m <= 17 is impossible).** Suppose m odd, m <= 17. The
positive part of E(b) is R = sum over even j > m of c_j beta_j; the odd
digits above m only make E(b) more negative, i.e. increase |E(b)|, so
for a lower bound on |E(b)| take them zero. As in Step 2,
c_{m+1} <= a_{m+2} - 1, and by Step 1 (even stack from m+3 to 20),
R <= (a_{m+2} - 1) beta_{m+1} + (beta_{m+2} - beta_21) =
beta_m - beta_{m+1} - beta_21. Hence |E(b)| >= c_m beta_m - R >=
beta_{m+1} + beta_21 >= beta_18 + beta_21 = eps*, using that beta is
decreasing and m + 1 <= 18. This contradicts |E(b)| = delta(b) < eps*.
So m is in {19, 21}.

**Step 4 (support is {19, 21} and the margin is additive).** If m = 21
then b = c_21 q_21 and delta(b) = c_21 beta_21. If m = 19, the only
even index above 19 is 20, and c_20 = a_21 = 1 would force c_19 = 0,
contradicting m = 19; since a_21 = 1 this means c_20 = 0 outright -- by
admissibility alone, no numeric input. So the support is a subset of
{19, 21} and E(b) = -(c_19 beta_19 + c_21 beta_21). In both cases
delta(b) = c_19 beta_19 + c_21 beta_21 with the Ostrowski bounds
c_19 <= a_20 = 15 and c_21 <= a_22 = 9, and b = c_19 q_19 + c_21 q_21.
Substituting beta_19 = p_19 - q_19 theta and beta_21 =
p_21 - q_21 theta (both above-side) this is the integer identity
ceil(b theta) = c_19 p_19 + c_21 p_21.

**Step 5 (converse).** For any admissible pair with
S = c_19 beta_19 + c_21 beta_21 in (0, 1): E = -S lies in (-1, 0), so
delta(b) = S exactly. And b < q_22 already forces c_21 <= 9 on its own,
by the integer identity 10 q_21 = q_22 + q_19. So below any bar <= eps*
the hit set is exactly the admissible-pair set below the bar. QED.

**Sharpness (exact).** The witness b* = q_21 - q_18 = q_17 + q_20 has
E(b*) = eta_21 - eta_18 = -(beta_21 + beta_18) = -eps* -- equivalently,
through its Ostrowski digits c_17 = c_20 = 1,
E(b*) = eta_17 + eta_20 = -beta_17 + beta_20, and the recurrences
beta_17 = beta_18 + beta_19 and beta_20 = beta_19 - beta_21 reduce it
to the same value. So delta(b*) = eps* exactly, with the integer
identity ceil(b* theta) = p_21 - p_18. The threshold
therefore cannot be raised by any amount: b* has support {17, 20},
outside the pair set, and enters the moment the strict bar reaches
eps*. This exact form supersedes the weaker sharpness note "the bar
cannot be raised past beta_17" (beta_17 > eps*, the single-rung gap):
the general anchor-floor theory of
[[theory/g0_cycles/L188_ostrowski_anchor_dichotomy/_index|L188]] identifies b*
as the attaining witness of the floor F(17) at cap 22, and its
(19, 22) support-theorem instance re-proves this whole claim with the
bar identified as exactly attained.
