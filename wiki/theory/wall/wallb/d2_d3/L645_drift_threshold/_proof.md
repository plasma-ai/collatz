---
name: theory/wall/wallb/d2_d3/L645_drift_threshold/_proof
desc: |
  Proof of the repaired drift-threshold lemma: the general
  transition law (GT) by direct subtraction of the normalized
  backstep rows with the drop ledger (no equal-drop assumption);
  the collision disproof of any head-free all-epoch law; the
  honest repairs to T4-T6; and the event-pair law T7-T9 — carrier
  identities, the pair structure P3-P6 with the event cost, the
  alternation theorem (M1 + P3), the exact persistence criterion,
  and the corrected head-free recurrence.
tags: []
sources: []
created: 2026-07-30T11:30:29Z
updated: 2026-10-07T20:42:02Z
---

# theory/wall/wallb/d2_d3/L645_drift_threshold/_proof

[[theory/wall/wallb/d2_d3/L645_drift_threshold/_index|..]]

***

Notation as in the statement; write `a = a_j`, `e' = e_{j+1}` where
unambiguous.

## The general law (T0)

**(Drop ledger.)** Both itineraries satisfy the backstep exactly:
`3 x_{j+1} = 2^(a_j+1) x_j - 1` and `3 y_{j+1} = 2^(b_j+1) y_j - 1`,
where `b_j` is the companion's gap. The bit-length ledger gives

    e_{j+1} = e_j + b_j - a_j + d^x_j - d^y_j = e_j + b_j - a_j - sigma_j,

hence `b_j + e_j - e_{j+1} = a_j + sigma_j`. Each drop `d^x_j, d^y_j`
lies in {0, 1} and is the deep indicator of its source state: with
`x_j = 3*2^t + m_j` (`t = beta_j - 2`), `x_{j+1} = (2^(a+1) x_j - 1)/3`
has bit length `beta_j + a_j - 1` exactly when `m_j <= 0` (integrality
puts `x_{j+1} < 2^(beta_j+a_j-1)` iff `x_j < B_j + 2^(-a-1)`, i.e.
iff `m_j <= 0` for integer odd `x_j`), and `beta_j + a_j` otherwise;
`2^(beta+a) >= 4` keeps the drop in {0, 1}. The degenerate
`beta_j = 1` case is benign (x = 1 is a backstep fixed point).

**(GT).** Directly subtract the normalized backstep rows:

    3 eta_{j+1} = 2^(-e_{j+1}) (2^(b_j+1) y_j - 1) - (2^(a_j+1) x_j - 1)
                = 2^(b_j+1+e_j-e_{j+1}) (x_j + eta_j) - 2^(a_j+1) x_j + 1 - 2^(-e_{j+1}),

using `y_j = 2^(e_j)(x_j + eta_j)`. Substituting the ledger identity
`b_j + 1 + e_j - e_{j+1} = a_j + 1 + sigma_j` is exactly (GT). No
equality of drops has been assumed: (GT) is an identity at every
epoch. The correction to old T1's right-hand side is
`2^(a_j+1)(2^(sigma_j) - 1)(x_j + eta_j)/3`, zero exactly when
`sigma_j = 0`; old T1 is the equal-drop specialization. If `J` is the
first margin event, the source rows `0, ..., J-1` are agreed rows, so
T1 computes `eta_j` head-freely for `0 <= j <= J`; it does not govern
`J -> J+1`. At the event source T2/T3 give `sigma_J = -1` on the
`eta_J > 0` arm (base deep, companion shallow) and `sigma_J = +1` on
the `eta_J < 0` arm.

**(No head-free all-epoch law.)** The realized first-event rows
`(head, level, epoch) = (77, 2, 8)` and `(137, 1, 6)` have states
`(x, y) = (191, 12289)` and `(47, 3073)`: both carry
`(a, e, e', eta, sigma, b) = (0, 6, 8, 65/64, -1, 1)`, but the next
drifts are `-16127/256` and `-3839/256` respectively. So no function
of `(a, e, e', eta)` — nor of that tuple augmented by `sigma, b` —
computes every next drift; the only missing datum is the base state,
precisely the variable whose nonzero coefficient appears in (GT).
The difference `-48 = -(191-47)/3` is exactly (GT)'s `-x/3`
coefficient on this arm. This is a disproof, not a failure to find a
convenient form.

## T2-T6 and the sign consequence

**(T2)** `3 * 2^(bitlen(y_j)-2) = 2^(e_j) * 3 * 2^(beta_j-2) =
2^(e_j) B_j`, so `m(y_j) = y_j - 2^(e_j) B_j = 2^(e_j)(x_j - B_j) +
2^(e_j) eta_j = 2^(e_j)(m_j + eta_j)`. Valid at every epoch.

**(T3)** By the cut, `deep(x_j)` iff `m_j <= 0` and `deep(y_j)` iff
`m(y_j) <= 0`, which by T2 is `m_j + eta_j <= 0`. Exactly one of the
two holds iff `m_j` lies strictly between `-eta_j` and 0 on the
appropriate side, which is the stated interval condition. Valid at
every epoch.

**(T4)** `B_j` is divisible by 3 and `x_j` is a unit mod 3 (L247's
backward-step algebra, reproved locally: the steering keeps
`(2^(a_j+1) x_j - 1)/3` a unit mod 3), so `m_j` is odd and nonzero.
On the `eta_j > 0` arm T3 gives `-eta_j < m_j <= 0` with `m_j` odd,
so `m_j <= -1` and `eta_j > -m_j >= 1`: strict. On the `eta_j < 0`
arm T3's interval `0 < m_j <= -eta_j` is closed at its right
endpoint: `|eta_j| >= m_j >= 1` only, and `|eta_j| = 1` is not
excluded. The abstract pair `(a_0, e_1) = (0, -2)` gives
`eta_1 = -1` with `m = 1` and shows T1 + T3 alone cannot force
strictness there; no realized negative-arm event with `|eta| = 1` is
known (swept minimum 485).

**(T5)** `1 - 2^(-e) < 1` for every integer `e`, so on an agreed
transition T1 gives `eta_{j+1} < (2^(a_j+1) eta_j + 1)/3`. Define
`zeta_0 = 0`, `zeta_{j+1} = (2^(a_j+1) zeta_j + 1)/3`; then
`eta_j < zeta_j` by induction from any agreed prefix. Unrolling,
`zeta_j = sum_{k=0}^{j-1} 2^(A_j - A_{j-k})/3^(k+1)` with
`A_j = sum_{i<j}(a_i+1)` and `A_j - A_{j-k} = k + G_k`, giving the
closed form. The exact scope: T1 is increasing in `eta` and
`zeta_{j+1} >= T1(zeta_j)`, so the envelope propagates through every
`sigma = 0` row; at a positive-arm pair, `eta_{J+1} < 0 < zeta_{J+1}`
by T8(a), and `eta_{J+2} = T1^2(eta_J) - (positive)` by T8(d), so
`eta_{J+2} < T1^2(eta_J) < zeta_{J+2}` — the envelope survives
through and past every eta > 0 event pair. It is REFUTED after a
`sigma = +1` row: exact witness head 911, l = 1, epoch 27, with
`eta = 60219` against `zeta < 497` (violation by two orders of
magnitude, not a boundary artifact). Combining the envelope with T4
on the positive arm gives `zeta_J > 1` at a positive-arm event; on
the negative arm no `zeta > 1` consequence is proved — there L644(I)
gives `zeta'_J 2^(-e_J) - zeta_J = -eta_J >= 1` instead.

**(T6)** With every `a_i = 0`: at a hypothetical first event the
equal-drop exponent ledger on the agreed prefix gives
`e_{i+1} = e_i + b_i >= e_i`, and `e_0 = 2l >= 2`, so every
recurrence term `1 - 2^(-e_i)` is positive and `eta_i > 0`
throughout; but `G_k = 0` gives
`zeta_j = sum_{k=0}^{j-1} 2^k/3^(k+1) = 1 - (2/3)^j < 1`,
contradicting the positive-arm strict threshold (T4 + T5). For the
crossing statement: on an agreed transition `eta_j < 1` gives
`eta_{j+1} < (2^(a_j+1) + 1)/3`, and `(2^(a+1)+1)/3 <= 1` iff
`a = 0` — so the positive level +1 can first be crossed only after a
base gap `a_j >= 1`. No negative-threshold crossing claim is made
without exponent information.

**(Sign consequence)** If `J` is the first event and `e_i >= 1` for
`1 <= i <= J`, every agreed-prefix recurrence term `1 - 2^(-e_i)` is
`>= 1/2 > 0`, so `eta_J > 0` by induction from
`eta_1 = (1 - 2^(-e_1))/3 > 0`; by T3 the base is deep and the
companion shallow, and the strict `eta_J > 1` threshold applies. The
hypothesis is necessary: the unconditional sign form is refuted by
the measured positive-margin events (see
[[theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/_index|L644]]'s
P1, the exact form of this consequence).

## The event pair (T7-T9)

**(T7 = C1/C2, the carrier identities.)**
If `sigma_j = -1` then (GT) reads
`3 eta_{j+1} = 2^a (eta_j - x_j) + 1 - 2^(-e')`, so

    2 eta_{j+1} + x_{j+1} = (2^(a+1) eta_j + 1 - 2^(1-e'))/3:

indeed `3(2 eta_{j+1} + x_{j+1}) = 2[2^a(eta_j - x_j) + 1 - 2^(-e')]
+ [2^(a+1) x_j - 1] = 2^(a+1) eta_j + 1 - 2^(1-e')` — the `x_j` terms
cancel identically. If `sigma_j = +1` then
`3 eta_{j+1} = 2^(a+1)(2 eta_j + x_j) + 1 - 2^(-e')`, and subtracting
the backstep row cancels `2^(a+1) x_j`:

    eta_{j+1} - x_{j+1} = (2^(a+2) eta_j + 2 - 2^(-e'))/3.

So with `PSI_j = 2 eta_j + x_j`, `CHI_j = eta_j - x_j`: a `sigma = -1`
row consumes `CHI` and leaves `PSI` head-free; a `sigma = +1` row
consumes `PSI` and leaves `CHI` head-free — each mismatch row leaves
exactly the functional the opposite-sign mismatch row consumes.

**(T8(a) = P3.)** Let `j` be a mismatch row with `eta_j > 0`, so
`m_j <= -1` odd, `x_j` deep, `y_j` shallow, `sigma_j = -1`; put
`t = beta_j - 2`. From T2 and `m(y_j) < 2^(gamma-2)` with
`gamma = bitlen(y_j) = t + 2 + e_j`: `2^(e_j)(m_j + eta_j) <
2^(t+e_j)`, so `eta_j < 2^t + |m_j|`. Since `x_j` is odd,
`m_j != -2^t`, hence `|m_j| <= 2^t - 1` and
`x_j - eta_j > (3*2^t - |m_j|) - (2^t + |m_j|) = 2^(t+1) - 2|m_j|
>= 2`. Therefore `3 eta_{j+1} = 2^a (eta_j - x_j) + 1 - 2^(-e')
<= -2^(a+1) + 1 < 0`. For the companion: `beta_{j+1} = t + a + 1`
(the deep drop), `x_{j+1} = 2^(a+t+1) - c` with
`c = (2^(a+1)|m_j| + 1)/3`, so `m_{j+1} = 2^(a+t-1) - c`, and

    3(m_{j+1} + eta_{j+1}) = 2^a (eta_j - |m_j|) - 3*2^(a+t-1) - 2^(-e')
                           < 2^(a+t) - 3*2^(a+t-1) = -2^(a+t-1) < 0,

using `eta_j - |m_j| < 2^t`. By T2, `m(y_{j+1}) < 0`: the companion
is deep. Both conclusions are unconditional.

**(T8(b) = P4.)** `y_{j+1}` is deep by (a), so the mismatch persists
at `j+1` iff `x_{j+1}` is shallow, i.e. `m_{j+1} = 2^(a+t-1) - c > 0`,
which is exactly `2^(a+1)|m_j| + 1 < 3*2^(a+t-1)`; in particular it
holds whenever `|m_j| < 3*2^(t-2)`, hence (T3 + T5) whenever
`zeta_j <= 3*2^(t-2)`.

**(T8(c) = P5.)** On that branch `sigma_{j+1} = +1`, so (GT) at the
`j+1` row consumes `PSI_{j+1}`, which (C1) computed head-freely:

    eta_{j+2} = (2^(a_{j+1}+1) PSI_{j+1} + 1 - 2^(-e_{j+2}))/3,

a function of `(a_j, a_{j+1}, e_{j+1}, e_{j+2}, eta_j)` alone.
Symmetrically on the negative arm with `CHI`; the following row then
has `sigma = -1`, so its (GT) coefficient is `2^(a+1+sigma) = 2^a`,
not `2^(a+1)`.

**(T8(d) = COST.)** `PSI_{j+1} = T1(eta_j) - 2^(-e_{j+1})/3` by (C1);
substituting into (c) gives

    eta_{j+2} = T1^2(eta_j) - 2^(a_{j+1}+1-e_{j+1})/9.

An event costs the drift ledger one explicit 2-adic subtraction and
one skipped epoch.

**(T8(e) = P6.)** If `eta_j > 1` and `e_{j+1}, e_{j+2} >= 0` then
`2^(a+1) eta_j > 2` gives `PSI_{j+1} > 0`, and (c) gives
`eta_{j+2} > 0`: the event is a one-epoch negative spike, not a
change of regime.

**(T8'(i), alternation = M1 + P3.)** After a `sigma_j = -1` row the
companion is deep by (a). After a `sigma_j = +1` row (base shallow,
companion deep): `x_j` shallow gives `d^x_j = 0`, so
`beta_{j+1} = beta_j + a_j`, and with `x_j = 3*2^t + m_j`
(`m_j >= 1`), `x_{j+1} = 2^(a+t+1) + c'` with
`c' = (2^(a+1) m_j - 1)/3`, hence `m_{j+1} = c' - 2^(a+t) <= 0` iff
`m_j <= 3*2^(t-1) + 2^(-a-1)`; but `m_j < 2^t < 3*2^(t-1)` always
(bit length of `x_j` is `t+2`), so the base `x_{j+1}` is deep —
unconditionally. One side is therefore forced deep after every
mismatch row; if the mismatch persists, the other side must be
shallow, i.e. `sigma_{j+1} = -sigma_j`. Mismatch rows alternate in
sign, and the (T7) carrier a row leaves is exactly the one the next
mismatch row consumes: the head-cancellation is structural.

**(T8'(ii), the persistence criterion.)** At any mismatch row the
deep side's next margin is the exact computation above: base-deep
rows give `m_{j+1} = 2^(a+t-1) - (2^(a+1) D_j + 1)/3` (persistence
iff `2^(a+1) D_j + 1 < 3*2^(a+t-1)`), companion-deep rows give
`3(m_{j+1} + eta_{j+1}) = -2^(a+2) D_j + 3*2^(a+t) - 2^(-e_{j+1})`
via T2 (persistence iff `2^(a+2) D_j + 2^(-e_{j+1}) < 3*2^(a+t)`).
Up to the displayed 2-adic terms: the mismatch persists exactly
while the deep side's margin stays below three quarters of its
range.

**(T8'(iii)/(iv).)** A run continues while (ii) holds and heals when
it fails. Case-A fence: `zeta_j < 2` with T3/T4 forces `|m_j| = 1`,
and (ii) holds at once. For (iv): T3 gives `D_j < |eta_j|` on both
arms, L644(I) gives `|eta_j| <= max(zeta_j, zeta'_j 2^(-e_j))` on
the agreed prefix, and (ii) needs exactly `D_j < B_j/4`; so both
envelopes below `B_j/4` force the pairing. Sharpness: the swept
worst base ratio is `zeta_j/(B_j/4) = 0.9734`, so `B_j/2` would not
suffice. Evenness of run lengths is NOT claimed as a theorem — it
is decided row-by-row by (ii) and holds in every swept trace.

**(T9.)** `sigma_j = e_j + b_j - a_j - e_{j+1}` is exponent data.
Define `eta~` as in the statement. On agreed rows T1 applies; at a
mismatch row the next epoch's value is head-dependent (the (GT)
state term), but by alternation the following mismatch row consumes
exactly the carrier (C1)/(C2) left head-free, so the two-step
composite (c) computes `eta~_{j+2}` from word/exponent data alone.
Hence `eta~_j = eta_j` at every epoch outside
`{j+1 : sigma_j != 0}`, exactly when every mismatch run has even
length (an odd run would leave `eta` head-dependent from its last
row on). Alternation is proved; evenness holds in every swept trace
and is stated as the open hypothesis. QED
