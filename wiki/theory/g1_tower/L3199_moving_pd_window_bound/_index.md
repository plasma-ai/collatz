---
name: theory/g1_tower/L3199_moving_pd_window_bound
desc: Fixed numbers of consecutive late pd exits lie within a uniform logarithmic state window, with a term-count-dependent additive constant.
tags: []
sources: []
id: L3199
statement: |
  On one divergent positive shortcut-T orbit with depths tending to
  infinity along pd times, enumerate sufficiently late consecutive pd
  anchors c_i, depths d_i, y_i=x_{c_i}+1=2^{d_i}m_i and exits e_i=c_i+d_i.
  For every fixed k>=1 there is kappa_k, independent of the orbit and
  anchor, such that e_{i+k}-e_i < 30.45 log2(y_i)+kappa_k.
  Also c_{i+k}-c_i < 30.45 log2(y_i)+kappa_k after increasing that
  constant if necessary. Consequently the number of pd anchors in
  (c_i,c_i+31 log2(y_i)] tends to infinity.
  For fixed k, log2(y_i)>=(k/30.45)min_{1<=j<=k}d_{i+j}-O_k(1).
  If the depths are eventually nondecreasing, log2(y_i)/d_{i+1}
  tends to infinity. If log2(y_i)<=gamma log2(c_i) eventually for a
  fixed gamma, then lim_{k->infinity} limsup_{i->infinity}
  min_{1<=j<=k}d_{i+j}/log2(c_i)=0.
status: proved
tier: 0
depends_on:
  - L1452
  - L1453
created: 2026-10-26T22:50:00Z
updated: 2026-10-26T22:55:56Z
---

# theory/g1_tower/L3199_moving_pd_window_bound

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3199_moving_pd_window_bound/_proof|_proof]]: The fixed-term arithmetic constant is applied at each actual moving bank; the window limits retain their quantifier order.

***

**Standing.** Author-recorded corollary of
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452's fixed-term inequality]]
and [[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453's complete pd-gap mass]].
L1452 consumes Evertse's published fixed-dimension theorem at its recorded
standing; no new source theorem is presumed or rederived here.

The [proof](_proof.md) keeps the additive constant dependent on $k$ and
derives the moving-start window separately from the exit window. Its
minimum-depth consequence does not give a depth comparison at every
irregular spike.

## Roadmap

The stated fixed-$k$ bounds are complete at author standing. A uniform
arithmetic estimate as $k$ grows remains open, as specified in the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/automatic_interpolation/moving_windows|growing-term comparison]].
