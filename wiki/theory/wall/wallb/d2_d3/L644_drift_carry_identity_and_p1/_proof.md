---
name: theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/_proof
desc: |
  Proofs of the defect identity (unroll both carries), P1/C1 (term
  positivity, the ledger, S-monotonicity), the H2-conditional epoch
  corridor with the grade-of-record threshold corrections, the
  offset-is-log-ratio division with per-arm delta bounds,
  valuation-1 run rigidity (2-adic induction, both directions), and
  the valuation budget (telescoped excess plus pigeonhole).
tags: []
sources: []
created: 2026-07-30T11:30:29Z
updated: 2026-07-30T11:30:29Z
---

# theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/_proof

[[theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/_index|..]]

***

Notation as in the statement.

**(I)** The deep/shallow patterns agree for epochs `< j`, so the two
chains take the same bit-length drops and `e_j = 2l + S'_j - S_j`,
i.e. `A'_j = A_j + e_j - 2l`. The companion carry identity
`3^j y_j = 2^(A'_j) 4^l h - c'_j` then gives
`Y_j = y_j 2^(-e_j) = (2^(A_j) h - c'_j 2^(-e_j))/3^j`, and
subtracting `x_j = (2^(A_j) h - c_j)/3^j` gives the closed form.
Unrolling both carries and using
`2^(-e_j) 2^(A'_j - A'_{k+1}) = 2^(A_j - A_{k+1}) 2^(-e_{k+1})`
gives the term-by-term form. `zeta'_j > 0` for `j >= 1`, so
`eta_j < zeta_j`. QED

**(P1)** In the term-by-term form every geometric weight is
positive and `1 - 2^(-e) >= 1/2` when `e >= 1`, so
`eta_j >= zeta_j/2 > 0`. A margin event has
`m(y_j) = 2^(e_j)(m_j + eta_j)` (L645 T2) with the event criterion
(L645 T3) placing `m_j` strictly between `-eta_j` and 0 when
`eta_j > 0`; and `m_j != 0` (`3 | 3*2^(beta-2)` on legal unit
states), so `eta_j > 0` forces `m_j < 0`. Note `j >= 1` always:
deep is invariant under `x -> 4x`, so epoch 0 can never disagree.
QED

**(C1)** The bit-length ledger `e_k = 2l + S'_k - S_k` holds at
every agreed epoch `k <= j` (the patterns agree below the event),
so `e_k <= 0` gives `S_k = 2l + S'_k - e_k >= 2l + S'_k >= 2l`. By
P1 some `1 <= k <= j` has `e_k <= 0`, and `S` is non-decreasing
(gaps `a_i >= 0`), so `S_j >= S_k >= 2l`. If `e_j < 0` at the event
epoch itself, `S_j = 2l + S'_j - e_j >= 2l + 1` directly. QED

**(K)** H2 gives `j + D_j + 2 > (j+1) log2 3`; the ledger
`d_j = j + D_j - b + 2` gives `j + D_j + 2 = d_j + b`, so
`d_j > (j+1) log2 3 - b` — the first display. `D_j <= j` with the
same ledger (`D_j = b - j - 2 + d_j`) gives
`b - j - 2 + d_j <= j`, i.e. `2j >= b + d_j - 2` — the second
display. Setting `d_j <= 2` in the first display gives
`(j+1) log2 3 < b + 2`, the corridor's upper end; the second
display is its lower end, `j >= (b + d_j - 2)/2`. For the density,
H2 rearranged is `D_j > (j+1) log2 3 - j - 2`, and `D_j <= j` is
the ceiling. THRESHOLD CORRECTIONS (grade of record): a prior
draft stated the second display as `2j >= b + 2 - d_j` via the
sign-flipped ledger `D_j = b - j + 2 - d_j`; the correct ledger
forces `2j >= b + d_j - 2`, which coincides with the draft form
only at `d_j = 2` and is weaker below it — so the clean floor
`j >= b/2` holds exactly at the window boundary and the statement
carries the floor through `d_j`. Likewise the draft's closed
density interval `D_j/j >= log2 3 - 1` drops the negative
`(log2 3 - 2)/j` boundary term; the statement keeps it. QED
(conditional on H2)

**(L)** The margin_events door's published event-center identity
reads, signed, `2^(A_j) h = 3^(j+1) 2^t + 3^j m_j + c_j`. Divide by
`2^t` and use `A_j - t = A_j - beta_j + 2 = d_j`:
`2^(d_j) h - 3^(j+1) = 3^j (zeta_j + m_j)/2^t`, so
`2^(d_j) h = 3^(j+1)(1 + delta)` with
`delta = (zeta_j + m_j)/(3*2^t)` exactly. Per-arm bounds at an
event: on the `m_j < 0` arm the event criterion gives
`|m_j| < eta_j` and (I) gives `eta_j < zeta_j`, so
`0 < zeta_j + m_j < zeta_j`; on the `m_j > 0` arm the criterion
gives `m_j <= -eta_j = zeta'_j 2^(-e_j) - zeta_j`, so
`0 < zeta_j < zeta_j + m_j <= zeta'_j 2^(-e_j)`. Divide by
`3*2^t`. (Attribution: the identity is a division of the door's
published identity, not a new theorem; the per-arm bounds replace
a drafted uniform `2 zeta_j` bound that was unproved on the
`m > 0` arm.) QED

**(V)** `v2(3m + 1) = 1` iff `3m + 1 == 2 (mod 4)` iff
`m == -1 (mod 4)`. For the induction both ways:
`m = -1 + c 2^(s+1)` gives `(3m + 1)/2 = -1 + 3c 2^s`, and 3 is a
unit mod 2^s, so the run of valuation-1 steps from `m` has length
`>= r` iff `m == -1 (mod 2^(r+1))`, read in both directions. For
`m != -1` this forces `|m + 1| >= 2^(r+1)`, so an initial run of
length `r` needs `|m| >= 2^(r+1) - 1`, i.e.
`r <= log2(|m| + 1) - 1`, with equality exactly at
`m = 2^(r+1) - 1`. QED

**(B)** For an odd head the event chain's valuations are the gap
word shifted by one, `v_k = a_{j-1-k} + 1` (L646 S), so
`sum_{k<j}(v_k - 1) = A_j - j = S_j`; an even head `2^(e0) h'` adds
`e0` at the final step only. Each step with valuation `>= 2`
contributes at least 1 to that excess, so at most `S_j` steps have
valuation `>= 2`; they cut the `j` steps into at most `S_j + 1`
maximal valuation-1 runs of total length `>= j - S_j`, so some run
has length `>= (j - S_j)/(S_j + 1)`, hence
`>= ceil((j - S_j)/(S_j + 1))` by integrality. QED
