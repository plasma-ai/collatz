---
name: theory/wall/wallb/d2_d3/L646_spine_window_family/_proof
desc: |
  Proof of the spine (forced descent, segment/gate legality by
  residues, the even-variant law), the window law (deficit ledger),
  the l=1 kill for m = -1 (forced gap contributions), and the
  family (window equality, integrality, fixed-residue legality, and
  the closed firing lemma via the companion's closed-form orbit).
tags: []
sources: []
created: 2026-07-30T11:30:29Z
updated: 2026-10-07T20:45:39Z
---

# theory/wall/wallb/d2_d3/L646_spine_window_family/_proof

[[theory/wall/wallb/d2_d3/L646_spine_window_family/_index|..]]

***

Notation as in the statement; every step below is additionally
machine-asserted by the evidence legs.

**(S)** A backward state is an odd unit mod 3, and the backstep
inverts the forward odd map: `3 x_{i+1} = 2^(a_i+1) x_i - 1` reads
forward as `x_i = (3 x_{i+1} + 1)/2^(a_i+1)`. So the states between
head and event are the forward Syracuse orbit of the event state
`z_0 = x_j = 3*2^t + m`, one deterministic chain per `(t, m)`, and
the head's backward orbit retraces it iff the steering choice
reproduces each realized gap: `steer(z_{k+1}) = g_k` at every step.
The even-variant law is `h 2^(steer(h)+1) = 2^(g_{j-1}+1) z_j`
solved for `h`: a shift `r` is legal exactly when
`r + steer(2^r z_j) = g_{j-1}`, which caps `r` at one depth past the
odd chain's death. For `m = -1`: (S1) is the identity
`3 z_k + 1 = 3(3^(k+1) 2^(t-k) - 1) + 1 = 3^(k+2) 2^(t-k) - 2`,
whose 2-adic valuation is 1 for `k <= t-2`, giving gap `g_k = 0` and
the next segment state; at `k = t-1` it is `2(3^(t+1) - 1)`, so
`g_{t-1} = V` below. `z_k == -1 == 8 (mod 9)` since
`9 | 3^(k+1) 2^(t-k)` for `1 <= k <= t-1`, and
`steer(8 mod 9) = 0 = g_{k-1}` — legal. (S2) at `k = t` the power of
two is exhausted: `z_t = (3^(t+1) - 1)/2^V` with
`V = v2(3^(t+1) - 1) = g_{t-1}`; retrace legality needs
`steer(z_t) = g_{t-1} = V`. As `9 | 3^(t+1)`,
`z_t == -2^(-V) (mod 9)`, so `steer(z_t)` is the least `a >= 0` with
`a == V` or `a == V+4 (mod 6)`: it is 1 at `V = 1`, it is 0, 1, 2, 3
at `V = 2, ..., 5`, and it is at most 5 < `V` for `V >= 6`. So
legality holds iff `V = 1`, and `v2(3^(t+1) - 1) = 1` iff `t+1` is
odd iff `t` is even.
(S3) by L645 T3, `m_j = -1 <= 0` puts the event on the `eta_j > 0`
arm, where L645 T5 requires `zeta_j > 1`. On the spine
`a_{j-1-k} = g_k`, so `G_k = g_0 + ... + g_{k-1}` is 0 for
`k <= t-1` and `V` at `k = t`. For `j <= t` this gives
`zeta_j = 1 - (2/3)^j < 1`. An odd head at depth `j >= t+1` retraces
the gate, so `V = 1` and `t` is even (S2); then
`zeta_{t+1} = 1 - (2/3)^t + 2^(t+1)/3^(t+1) = 1 - (2/3)^t/3 < 1`.
So no event fires at `j <= t+1`, every `m = -1` event has `t` even,
and `j >= t+2`. (S4) is the lifting-the-exponent
valuation `v2(3^(t+2) - 1) = v2(t+2) + 2` for even `t`, read on
`(3^(t+2)-1)/2`.

**(W)** Row `j` of the level-`l` comparison exists iff the burned
deficit stays below the companion's: `sum_{i<j}(1 + deep_i) <
bitlen(4^l h) - 1 = bitlen(h) + 2l - 1`. Substitute the bit-length
ledger `bitlen(h) = beta_j - S_j + #deep` (each backstep adds its
gap to the bit length and each deep step drops one): the deep counts
cancel exactly, leaving `j + S_j <= beta_j + 2l - 2`.

**(F1)** Sum the forced gap contributions on the `m = -1` chain:
the event epoch is `j >= t+2` (S3), the gate contributes `V >= 1`
(S2) and the post-gate row contributes `g_t = v2(t+2) >= 1` (S4), so
`j + S_j >= (t+2) + V + g_t >= t + 4 = beta_j + 2 > beta_j` — the
`l = 1` window bound `j + S_j <= beta_j` (W at `l = 1`) fails. An
even-variant head shifts `r <= g_{j-1}` into the head row without
removing the gate or `g_t` contributions, so the bound survives
every variant.

**(F2)** *Upper bound:* an in-window `m = -1` event at `l = 2` needs
`j + S_j <= beta_j + 2 = t + 4`, and F1's count gives
`j + S_j >= (t+2) + V + g_t`; so `V = g_t = 1` — `t` even and
`t == 0 (mod 4)` (S2, S4) — with equality throughout: the event sits
on the window's last row, `j = t+2`, `S_j = 2`. *Existence and
completeness:* the head is then forced along the spine —
`head_t = (3^(t+3) + 5)/16`, integral iff `t == 0 (mod 4)` (compute
`3^(t+3) + 5 mod 16`), with `head_t == 2 (mod 9)` and
`z_{t+1} == 1 (mod 9)` making every retrace step legal by fixed
residues, and the base word `(0,1,1,0^(t-1))`. *The firing:* the
`l = 2` companion `y_0 = 3^(t+3) + 5` satisfies the closed form
`y_j = 2^(c_j) 3^(t+3-j) + r_j` for `3 <= j <= t+2`, where `r_j` is
the steered backward orbit of 5 (`5 -> 13 -> 17 -> 11 -> ...`),
`c_3 = 6`, `c_{j+1} = c_j + steer(r_j) + 1`: the companion's
steering equals the residual's while the 3-part is `>= 9`
(t-independent). The ratio `q_j = r_j/2^(c_j)` contracts,
`q_{j+1} < q_j/3` from `q_3 = 11/64`, so `r_j < 2^(c_j)` throughout
and `bitlen(y_{t+2}) = c_{t+2} + 2`; hence
`m(y_{t+2}) = r_{t+2} > 0` (companion SHALLOW) against the base
state `x_{t+2} = 3*2^t - 1` with `m = -1` (DEEP): the event fires,
with `eta_{t+2} > 1` as L645 T4 requires. `x_2`'s retrace legality
(`v2(t+2) = 1`) IS the `t == 0 (mod 4)` condition, so the family is
exactly the stated set. The per-member firing inequalities are
asserted by the evidence for all members `t <= 400`; the closed-form
and contraction steps are uniform in `t`. QED (candidate proof)
