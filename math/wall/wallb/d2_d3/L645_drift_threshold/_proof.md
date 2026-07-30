---
name: wall/wallb/d2_d3/L645_drift_threshold/_proof
desc: |
  Proof of the drift-threshold lemma T1-T6 and the sign
  consequence: the steered backstep telescoped on both itineraries
  gives the drift recurrence (T1); the cut identity gives the
  companion margin (T2); T3-T5 are exact interval and envelope
  reads; T6 evaluates the envelope on gap-0 words.
tags: []
sources: []
created: 2026-07-30T11:30:29Z
updated: 2026-07-30T11:30:29Z
---

# wall/wallb/d2_d3/L645_drift_threshold/_proof

[[wall/wallb/d2_d3/L645_drift_threshold/_index|..]]

***

Notation as in the statement.

**(T1)** Both itineraries satisfy the backstep exactly:
`3 x_{j+1} = 2^(a_j+1) x_j - 1` and `3 y_{j+1} = 2^(b_j+1) y_j - 1`,
where `b_j` is the companion's gap. Write `y_j = 2^(e_j) x_j +
delta_j`. Then

    3 y_{j+1} = 2^(b_j+1+e_j) x_j + 2^(b_j+1) delta_j - 1,
    3 * 2^(e_j + b_j - a_j) x_{j+1} = 2^(b_j+1+e_j) x_j - 2^(e_j+b_j-a_j),

so with `e_{j+1} := e_j + b_j - a_j` (which is `bitlen(y_{j+1}) -
bitlen(x_{j+1})`, since `beta_{i+1} = beta_i + a_i - drop_i` on both
sides and the drops agree while the branches agree),

    3 delta_{j+1} = 2^(b_j+1) delta_j + 2^(e_{j+1}) - 1.

Dividing by `3 * 2^(e_{j+1})` and using `2^(b_j+1+e_j) =
2^(e_{j+1}+a_j+1)` gives the stated recurrence. `delta_0 = 0`
because `y_0 = 2^(2l) x_0` exactly.

**(T2)** `3 * 2^(bitlen(y_j)-2) = 2^(e_j) * 3 * 2^(beta_j-2) =
2^(e_j) B_j`, so `m(y_j) = y_j - 2^(e_j) B_j = 2^(e_j)(x_j - B_j) +
delta_j = 2^(e_j)(m_j + eta_j)`.

**(T3)** By the cut, `deep(x_j)` iff `m_j <= 0` and `deep(y_j)` iff
`m(y_j) <= 0`, which by T2 is `m_j + eta_j <= 0`. Exactly one of the
two holds iff `m_j` lies strictly between `-eta_j` and 0 on the
appropriate side, which is the stated interval condition.

**(T4)** `B_j` is divisible by 3 and `x_j` is a unit mod 3 (the
backstep's steering is chosen precisely so that
`(2^(a_j+1) x_j - 1)/3` is again a unit mod 3 — L247's backward-step
algebra), so `m_j` is a unit mod 3 and in particular nonzero. By T3
an event forces `|m_j| < |eta_j|`, hence `|eta_j| > 1`.

**(T5)** `1 - 2^(-e) < 1` for every integer `e`, so T1 gives
`eta_{j+1} < (2^(a_j+1) eta_j + 1)/3`. Define `zeta_0 = 0`,
`zeta_{j+1} = (2^(a_j+1) zeta_j + 1)/3`; then `eta_j < zeta_j` for
`j >= 1` by induction. Unrolling,
`zeta_j = sum_{k=0}^{j-1} 2^(A_j - A_{j-k})/3^(k+1)` with
`A_j = sum_{i<j}(a_i+1)`, and `A_j - A_{j-k} = k + G_k`, giving the
closed form. Combining with T4 gives `zeta_j > 1`.

**(T6)** With every `a_i = 0`, `G_k = 0` and
`zeta_j = sum_{k=0}^{j-1}(2/3)^(k+1) = 1 - (2/3)^j < 1`; apply T4.
For the crossing statement, `eta_j < 1` and T1 give
`eta_{j+1} < (2^(a_j+1) + 1)/3`, and `(2^(a+1)+1)/3 <= 1` iff
`2^(a+1) <= 2` iff `a = 0`.

**(Sign consequence)** If `e_i >= 1` for every `i <= j` then every
term `1 - 2^(-e_{i})` in the recurrence is `>= 1/2 > 0`, so
`eta_j > 0` by induction from `eta_1 = (1 - 2^(-e_1))/3 > 0`; apply
T3. The hypothesis is necessary: the unconditional sign form is
refuted by the measured positive-margin events, all of which carry
deep e-drops (see
[[wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/_index|L644]]'s
P1, which is the exact form of this consequence). QED
