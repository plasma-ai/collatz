---
name: research/g2_divergence/zeta/ef_reduction_window_landing_l270/doors
desc: |
  Doors on L270: the two open bounds the T-EF decomposition does
  not prove -- the sharp G-collapse at j ~ A + L (equidistribution
  of the fixed-point family) and any F bound once near-critical
  cells activate (Diophantine input on the cell inventory, consumed
  through L270's interface, where the cell condition binds).
tags: []
sources: []
created: 2026-07-23T23:25:00Z
updated: 2026-10-07T21:25:56Z
---

# research/g2_divergence/zeta/ef_reduction_window_landing_l270/doors

[[research/g2_divergence/zeta/ef_reduction_window_landing_l270/_index|..]]

[[research/g2_divergence/zeta/ef_reduction_window_landing_l270/doors/f_bound_deep_regime/_index|f_bound_deep_regime/]]: Open door on L270: any bound on the far term F_d in the A >> L
regime, where near-critical cells |2^A - 3^k| < 3^k 2^{A-L-1}
activate. The support is exactly the convergent cells of log2 3,
so the honest route is to consume a Diophantine convergent-gap
bound on the cell inventory through L270's interface; proving one
inside this lane would be linear-forms-in-logarithms creep.

[[research/g2_divergence/zeta/ef_reduction_window_landing_l270/doors/sharp_g_collapse/_index|sharp_g_collapse/]]: Open door on L270: prove the sharp G-collapse -- measured, the
survivor count S_d(j) reaches the atom count N_d^{win} already by
j ~ A + L, while the proved per-word cutoff only kills G by
j ~ L + A log2 3. Closing the gap is an equidistribution theorem
with power savings for the fixed-point family {x_d(V) mod 2^j},
A < j <= A log2 3; no recorded input of the lane reaches it.

***

Two doors, one per open bound of the T-EF decomposition:
[[research/g2_divergence/zeta/ef_reduction_window_landing_l270/doors/sharp_g_collapse/_index|sharp_g_collapse]]
(open) -- turn the measured collapse of S_d(j) to the atom count by j ~ A + L
into an equidistribution theorem with power savings; and
[[research/g2_divergence/zeta/ef_reduction_window_landing_l270/doors/f_bound_deep_regime/_index|f_bound_deep_regime]]
(open) -- any bound on the far term when near-critical cells activate, to be
consumed from a Diophantine lane through L270's interface rather than proved
here. That route reaches only the range where the cell condition
|2^A - 3^k| < 3^k 2^{A-L-1} binds (A - L - 1 negative enough, per L270's
_proof.md); for A >= L + 1 the condition holds at every k with
3^k (1 + 2^{A-L-1}) > 2^A and no longer selects convergent cells.
