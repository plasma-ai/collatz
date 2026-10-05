---
name: theory/wall/wallb/d2_d3/L643_margin_gate_theorem/_proof
desc: |
  Proof of the gate theorem G1-G4: induction on the backstep
  identity read event-side (G1), the valuation-mirroring division
  recursion below the gate with the mod-9 reduction (G2),
  orbit-sign preservation against the event's forced sign flip
  (G3), and the gate-step valuation consumption plus the exact
  offset ledger (G4).
tags: []
sources: []
created: 2026-07-30T11:30:29Z
updated: 2026-07-30T11:30:29Z
---

# theory/wall/wallb/d2_d3/L643_margin_gate_theorem/_proof

[[theory/wall/wallb/d2_d3/L643_margin_gate_theorem/_index|..]]

***

Notation as in the statement.

**(G1)** Induction on the backstep identity read event-side: the
carry recursion is `C_{k+1} = 3 C_k + 2^(Q_k)` with `C_0 = 0`, and
`3^k x_j = 2^(Q_k) x_{j-k} - C_k` is the standing carry identity
applied to the sub-chain from `x_{j-k}` down to the event. Dividing
by `2^(Q_k)` and writing `x_j = 3*2^t + m` gives
`x_{j-k} = 3^(k+1) 2^(t-Q_k) + N_k/2^(Q_k)` with
`N_k = 3^k m + C_k = 3^k (m + zeta_k)`.

**(G2)** Under G1's form,
`3 x_{j-k} + 1 = 3^(k+2) 2^(t-Q_k) + (3 m_k + 1)` whenever
`N_k = m_k 2^(Q_k)` and `Q_k = Qm_k` (true at `k = 0`). While
`w_k = v2(3 m_k + 1) < t - Q_k`, the second summand carries the
whole valuation: the chain's true valuation at step `k` is `w_k`,
and dividing by `2^(w_k)` mirrors the orbit's division recursion,
so `N_{k+1} = m_{k+1} 2^(Q_{k+1})` with `Q_{k+1} = Qm_{k+1}` — the
induction runs to the gate; note `N_{k+1}` depends only on
valuations below `k+1`, so the deviation identity holds through
`k = min(k*, j)`. For the mod-9 reduction:
`9 | 3^(k+1) 2^(t-Q_k)` for `k >= 1` with `t - Q_k >= 0`, so
`x_{j-k} == m_k (mod 9)` on the governed prefix (odd rows), and the
chain's realized steering gap at that row is the margin's own:
`steer(m_k mod 9) = v_{k-1} - 1`.

**(G3)** `3z + 1 < 0` for odd `z <= -1`, so `m_k < 0` for all `k`
when `m < 0`; governed `N_k = m_k 2^(Q_k) < 0`, equivalently
`zeta_k = |m| - |m_k| 2^(Q_k)/3^k < |m|`. At the event the
inherited chain gives `eta_j > |m|` with the base deep (L645 T3,
the exact event criterion at `m <= 0`), and `eta_j < zeta_j`
(L644 (I)); so `zeta_j > |m|`, i.e.
`N_j = 3^j (m + zeta_j) > 0` — the first sign flip of `N`, which
governance forbids below the gate. Hence `k* < j`.

**(G4)** At the gate step `k*` both summands of G2's form have
`v2 >= t - Q_{k*}` (`w_{k*} >= t - Qm_{k*} = t - Q_{k*}` by the
gate's definition, and the power-of-two summand has exactly
`t - Q_{k*}`), so the step consumes the whole remaining tail:
`Q_{k*+1} >= t`. Each later step adds `v >= 1`, and
`Q_j = A_j = t + d` is the offset's definition; so
`j - (k* + 1) <= Q_j - Q_{k*+1} <= d`, giving
`k* + 1 <= j <= k* + 1 + d` (the lower end is G3's `k* < j`). An
even head `2^(e0) h'` shifts only the final step's valuation, by
exactly `e0`, adding `e0` to the upper end. QED (candidate proof)

The consequence for the door is arithmetic on G4: `d <= 2`
(in-window at l = 1, per L646 W) gives `j - k* <= 3`, and every
post-gate row has `Q in [t, t+d] c [t, t+2]`; the head's algebraic
locus is L644 (L)'s division of the door's event-center identity.
