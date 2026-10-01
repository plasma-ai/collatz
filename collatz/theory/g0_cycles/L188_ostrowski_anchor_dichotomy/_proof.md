---
name: theory/g0_cycles/L188_ostrowski_anchor_dichotomy/_proof
title: Proof of L188 (Ostrowski anchor dichotomy and support forcing)
desc: |
  Proof of L188 in five parts: window lemma W, two-case even-anchor
  exclusion A, anchor floors F with convergent-difference witnesses,
  even-site floors Ev (cases CA/CB), and the support theorem S with
  the exactly sharp bar eps5(mLo, Mc); the (19, 22) instance
  re-proves L187.
tags: []
sources: []
created: 2026-07-23T16:45:13Z
updated: 2026-07-23T16:45:13Z
---

# Proof of L188 (Ostrowski anchor dichotomy and support forcing)

***

Setup: theta = log2 3 with continued-fraction terms a_j
(a_1 = a_2 = 1), convergents p_j/q_j, beta_j = |q_j theta - p_j|,
eta_j = q_j theta - p_j = (-1)^j beta_j. Margin convention
delta(x) = ceil(x theta) - x theta. Fix a cap Mc; every 1 <= b < q_Mc
carries unique Ostrowski digits c_0..c_{Mc-1} (0 <= c_0 <= a_1 - 1 = 0,
0 <= c_j <= a_{j+1}, c_j = a_{j+1} forcing c_{j-1} = 0), and
E(b) := b theta - sum_j c_j p_j = sum_j c_j (-1)^j beta_j. Write M1 for
the largest odd index <= Mc - 1 and M2 for the largest even index
<= Mc - 1, so {M1, M2} = {Mc - 1, Mc - 2}. Classical input as on
[[theory/g0_cycles/L187_rung_sum_completeness/_index|L187]] (Ostrowski
numeration and the recurrence beta_{j-1} = a_{j+1} beta_j + beta_{j+1},
signs certified per index). The one-sided stack telescope is used
throughout: sum over j = r, r+2, ..., s of a_{j+1} beta_j =
beta_{r-1} - beta_{s+1}, with q-side twin a_{j+1} q_j = q_{j+1} -
q_{j-1} (p likewise).

**Linear-form discipline.** Every floor and witness margin below is an
exact form P + Q theta with integer P, Q (odd-index beta_j =
p_j - q_j theta, even-index beta_j = q_j theta - p_j). Equality of
forms is an integer identity; strict order is certified by enclosure
separation. Nothing numeric enters besides the certified
continued-fraction terms and signs.

## W (window lemma)

For every b < q_Mc: -(beta_0 - beta_{M1+1}) <= E(b) <=
beta_1 - beta_{M2+1}.

*Proof.* The positive part of E is at most the full even stack; since
c_0 <= a_1 - 1 = 0 it starts at j = 2: sum over even j in [2, M2] of
a_{j+1} beta_j = beta_1 - beta_{M2+1}. The negative part is at least
minus the full odd stack, sum over odd j in [1, M1] of a_{j+1} beta_j
= beta_0 - beta_{M1+1}. QED.

Certified numerics: beta_1 = 2 - theta in (0.4150, 0.4151), so
max E < 1/2; beta_0 = theta - 1 < 0.585. Hence for any eps <= 1/2,
delta(b) < eps forces E(b) = -delta(b) exactly: E is congruent to
-delta mod 1, and the wrap branch E = 1 - delta > 1/2 exceeds max E.
(This is also the correct justification of the corresponding window
step in L187's proof; "|E| < 1" alone would not exclude the wrap
branch.)

## A (even anchor excluded)

If the lowest nonzero digit sits at even m <= M1 - 1, then
E(b) >= beta_{m+1} + beta_{M1+1} > 0; if the even anchor is
m = M2 > M1 (odd caps: no odd site above m exists), then
E(b) >= c_m beta_m >= beta_{M2} > 0. In every case delta(b) =
1 - E(b) > 1 - (beta_1 - beta_{M2+1}) > 1/2, which is all that parts
F/Ev/S and the exhaustive legs consume.

*Proof (m <= M1 - 1).* Negative part N = sum over odd j > m of
c_j beta_j. Adjacency at the anchor gives c_{m+1} <= a_{m+2} - 1, and
the odd stack above m+3 telescopes: N <= (a_{m+2} - 1) beta_{m+1} +
(beta_{m+2} - beta_{M1+1}) = beta_m - beta_{m+1} - beta_{M1+1}, so
E >= c_m beta_m - N >= beta_{m+1} + beta_{M1+1}. For the empty m+3
stack at m = M1 - 1 the formula self-corrects (sharpens). QED.

*The two-case split is forced.* At m = M2 > M1 the single-case floor
is false as stated: N = 0 and the derivation would reference a
nonexistent digit c_{m+1}; counterexample at cap 9, b = q_8 = 665,
where E = beta_8 < beta_9 + beta_8. There E = sum over even j of
c_j beta_j >= beta_{M2} directly, since every term is positive, and
beta_{M2} is exactly attained by b = q_{M2}. The dichotomy conclusion
(delta > 1/2) is unaffected by the split.

Consequently every b in the delta < 1/2 regime has an ODD anchor,
unconditionally -- no bar hypothesis at all.

## F (anchor floors, exactly sharp)

Let delta(b) < 1/2 with (odd) anchor m. Then delta(b) >= F(m), where
F(m) := beta_{m+1} + beta_{M2+1} for m <= M2 - 1 and F(M1) := beta_{M1}
when M1 > M2; and F(m) is EXACTLY attained. For m <= M2 - 1 the
attaining admissible witness is b_F(m): c_m = 1, c_{m+1} = a_{m+2} - 1,
c_j = a_{j+1} for even j in [m+3, M2], which satisfies the integer
identities b_F(m) = q_{M2+1} - q_{m+1} and ceil(b_F theta) =
p_{M2+1} - p_{m+1}. At the band top m = M1 > M2 (even caps) the digit
pattern above is out of range; there the floor is F(M1) = beta_{M1},
attained by the bare convergent witness b = q_{M1} (single digit
c_{M1} = 1, delta = beta_{M1}).

*Proof (floor).* delta = A - B with A = sum over odd j of c_j beta_j
>= c_m beta_m >= beta_m, and B = sum over even j of c_j beta_j bounded
via c_{m+1} <= a_{m+2} - 1 (anchor adjacency) plus the even stack above
m+3: B <= (a_{m+2} - 1) beta_{m+1} + (beta_{m+2} - beta_{M2+1}) =
beta_m - beta_{m+1} - beta_{M2+1}, so delta >= beta_{m+1} +
beta_{M2+1}; at m = M1 > M2 there is no even site above and
delta >= beta_{M1} directly.

*Proof (witness).* Admissibility: each capped even digit c_j = a_{j+1}
has odd left-neighbor zero; c_{m+1} = a_{m+2} - 1 is under its cap
(when a_{m+2} = 1 the site is simply empty and the identity below
still telescopes). The q-telescope gives b_F(m) = q_m + (q_{m+2} -
q_m - q_{m+1}) + sum over even j in [m+3, M2] of (q_{j+1} - q_{j-1})
= (q_{m+2} - q_{m+1}) + (q_{M2+1} - q_{m+2}) = q_{M2+1} - q_{m+1},
identically on the p side, so delta(b_F) = (p_{M2+1} - p_{m+1}) -
(q_{M2+1} - q_{m+1}) theta = beta_{M2+1} + beta_{m+1} = F(m) (the
p-difference is the true ceil because 0 < F(m) < 1). QED.

The floors strictly decrease in m, so {(m, F(m))} is the certified
bar-vs-depth curve: forcing the anchor above rung m costs exactly a
bar below F(m), of order beta_{m+1} ~ 1/q_{m+2}.

## Ev (even-site floors, exactly sharp)

Let delta(b) < 1/2, anchor odd m >= mLo, and suppose the LOWEST even
nonzero digit sits at i. Exactly one of two cases holds by b's own
digit c_i, and each is exactly attained:

- **CA: c_i <= a_{i+1} - 1** (so a_{i+1} >= 2; some odd digit sits at
  or below i - 1, namely the anchor). Floor: B <= (a_{i+1} - 1) beta_i
  + (beta_{i+1} - beta_{M2+1}) = beta_{i-1} - beta_i - beta_{M2+1} and
  A >= beta_{i-1} (anchor index <= i - 1), so delta = A - B >=
  beta_i + beta_{M2+1}. Witness b_A(i) = q_{M2+1} - q_i: digits
  c_{i-1} = 1, c_i = a_{i+1} - 1, then capped even sites above -- the
  same telescope as b_F.
- **CB: c_i = a_{i+1}** (adjacency kills c_{i-1}, so the anchor sits
  at some odd index <= i - 3; live only when i - 3 >= mLo). Floor:
  B <= beta_{i-1} - beta_{M2+1} (full even stack from i) and
  A >= beta_{i-3}, so delta >= beta_{i-3} - beta_{i-1} + beta_{M2+1}
  = a_{i-1} beta_{i-2} + beta_{M2+1}. Witness b_B(i) = q_{M2+1} -
  a_{i-1} q_{i-2}: digits c_{i-3} = 1, c_i = a_{i+1}, capped even
  sites above.

phi(i) := the minimum over the live cases (a dead site -- no live
case -- means no b in the class exists at i). All witness values are
integer-form identities.

## S (support theorem)

Fix odd mLo with 3 <= mLo <= M1. Put gamma_anchor(mLo, Mc) =
F(mLo - 2) = beta_{mLo-1} + beta_{M2+1}, gamma_even(mLo, Mc) =
min over even i in (mLo, M2] of phi(i) (+infinity when every site is
dead), and eps5(mLo, Mc) = min(gamma_anchor, gamma_even). Then every
1 <= b < q_Mc with delta(b) < eps5 has Ostrowski support inside the
ODD BAND {mLo, mLo+2, ..., M1}, with the margin EXACTLY additive:
delta(b) = sum_j c_j beta_j and ceil(b theta) = sum_j c_j p_j;
conversely EVERY admissible odd-band vector realizes its beta-sum as
its exact margin (the sum is < beta_{mLo-1} < 1, so no wrap), so below
any bar <= eps5 the hit set is exactly the admissible-vector set below
the bar. The bar is EXACTLY SHARP: the witness of the attaining side
(b_F(mLo - 2), or b_A/b_B at the arg-min site) has delta = eps5 and
violates the band (anchor below mLo, resp. an even digit).

*Proof.* delta < eps5 <= 1/2, so W gives E = -delta and A gives an odd
anchor m. If m <= mLo - 2 then F gives delta >= F(m) >= F(mLo - 2) =
gamma_anchor >= eps5 (F decreasing), contradiction; so m >= mLo. If
some even digit exists, its lowest index i lies in (m, M2] which is a
subset of (mLo, M2]; b falls into case CA or CB at i (CB forces anchor
<= i - 3, and anchor >= mLo makes the case live), so delta >= phi(i)
>= gamma_even >= eps5, contradiction; so the support is pure odd in
[mLo, M1]. Additivity: E = -sum c_j beta_j with all terms odd-index,
so delta = -E = sum c_j beta_j, and the ceil identity is the same
equation rearranged over integers. Converse: an admissible odd-band
vector has S = sum c_j beta_j <= beta_{mLo-1} - beta_{M1+1} < 1 (full
odd stack from mLo), so E = -S lies in (-1, 0) and delta = S exactly.
QED.

## R (left-reflection identity)

For integers 1 <= c < k0 the margin of the difference obeys a two-case
closed form: when delta(c) > delta(k0), delta(k0 - c) = 1 + delta(k0) -
delta(c), equivalently in integer form ceil((k0 - c) theta) =
ceil(k0 theta) - ceil(c theta) + 1; when delta(c) < delta(k0) both
formulas hold with the wrap term dropped (delta(k0 - c) = delta(k0) -
delta(c) and no +1). Equality delta(c) = delta(k0) is impossible for
c < k0 (it would make (k0 - c) theta an integer, contradicting theta
irrational).

*Proof.* ceil(k0 theta) - ceil(c theta) - (k0 - c) theta =
delta(k0) - delta(c), which lies in (-1, 0) exactly when delta(c) >
delta(k0) and in (0, 1) otherwise; the ceiling of (k0 - c) theta is
therefore ceil(k0 theta) - ceil(c theta) + 1 in the first case and
ceil(k0 theta) - ceil(c theta) in the second, and each margin identity
is the same equation rearranged. QED.

Consequence: left near-misses of a rung k0 are its offsets by
below-side best approximations -- delta(k0 - c) is small exactly when
delta(c) sits just above delta(k0) + (1 - bar) -- the mirror of
right-side additivity, and the closed form behind the below-side
offset ladders of rung-window censuses (the evidence here checks the
ladder at rung 15601), complementing the above-side completeness of
[[theory/g0_cycles/L187_rung_sum_completeness/_index|L187]], the
rung-sum completeness claim. Chained down a below-side denominator b0
({b0 theta} = 1 - delta(b0) small), every step wraps once, so for
m >= 1 with delta(k0) + m (1 - delta(b0)) < 1 the margins
delta(k0 - m b0) = delta(k0) + m (1 - delta(b0)) form an exact
arithmetic progression with difference 1 - delta(b0) = {b0 theta};
in integer form ceil((k0 - m b0) theta) = ceil(k0 theta) -
m (ceil(b0 theta) - 1).

## The (19, 22) instance

At mLo = 19, Mc = 22 the single band even site i = 20 is dead in both
cases (CA: a_21 = 1; CB: 20 - 3 = 17 < 19), so gamma_even = +infinity
and eps5 = gamma_anchor = beta_18 + beta_21 -- exactly L187's
threshold eps*, and the hit-set conclusion is L187's. Sharpening: eps*
is exactly attained by b_F(17) = q_17 + q_20 = q_21 - q_18 (margin
beta_18 + beta_21, anchor 17), so the threshold cannot be raised by
any amount. The witness shape uses a_19 = 1 only through
c_18 = a_19 - 1 = 0, giving b_F(17) = q_17 + q_20; the site's death is
by a_21 = 1 (case CA) and band geometry (case CB).
