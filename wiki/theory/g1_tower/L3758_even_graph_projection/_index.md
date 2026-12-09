---
name: theory/g1_tower/L3758_even_graph_projection
desc: Prime stripping lowers graph mass, while an infinite even-row selector retains an integer rationality consumer and all post-even depths.
tags: []
sources: []
id: L3758
statement: |
  Fix one positive integer shortcut orbit with odd a>=3, c in {-1,1},
  and v_t=(a-2)x_t+c>0 at every time. Put Z_N=sum_(t<N)s^t chi(v_t).
  Radially contracting any prime coordinate cannot increase
  M(Z_N)=integral log(1+|Z_N|^2). In particular a fixed prime mask S
  gives M(Z_N^S)<=M(Z_N), where only S-coprime labels survive.
  For any fixed infinite subset I of even input times, bounded cofinal
  mass of sum_(t<N,t in I)s^t chi(v_t) implies boundedness of the orbit.
  For the full even selector G_N, bounded cofinal M(G_N), bounded cofinal
  M(Z_N), and boundedness of the orbit are equivalent. This asserts no
  matching-cut upper comparison. Consecutive even times i<j recover
  d=j-i-1=v2(v_i+c)-1 and satisfy 2^(d+1)v_j=a^d(v_i+c).
  With H_N=sum_(t<N,x_t even)s^t chi(v_t+c), w=s chi(a/2),
  (1-w)Z_N=chi(v_0)-s^N chi(v_N)+s chi(1/2)H_N-wG_N.
  For every time-analytic rational-character polynomial k with time-zero
  row identically one, h=(1-w)k has complete energy at most
  12||k||_2^2+4||kG_N||_2^2+4||kH_N||_2^2.
  No H1 upper bound, additive analytic transfer, or loss of depth data
  under prime stripping is asserted.
status: proved
tier: 0
depends_on: [L3710, L3752]
created: 2026-10-28T22:58:58Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3758_even_graph_projection

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3758_even_graph_projection/_proof|_proof]]: Subharmonic prime projection, the zero-row Hardy consumer, and the coupled graph identity retain the original integer source and both boundaries.

[[theory/g1_tower/L3758_even_graph_projection/evidence/_index|evidence/]]: Exact finite evidence with complete source prefixes and optimization-immune obligations; universal claims remain the written proofs.

***

Author-recorded, tier zero. The [proof](_proof.md) extends the integer-Hardy
argument to fixed zero rows and retains the complete coupled boundary.
The [exact evidence](evidence/_index.md) checks integer exits, full products,
growing paired corrections and periodic controls. No independent review
or cofinal H1 upper estimate is claimed.

**Dependency roles.**
[[theory/g1_tower/L3710_depth_multiplier_criterion/_index|L3710 supplies the filtered Hankel rationality argument]],
whose zero-row extension is justified in the proof.
[[theory/g1_tower/L3752_shifted_character_consumer/_index|L3752 supplies the shifted orbit chart and complete periodic control]].

The projection preserves enough data to recover all subsequent depths.
It therefore does not exclude the
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/multiplicative_returns/even_corrections|source-conditioned paired construction]].

## Roadmap

The stated prime-stripping mass bound and even-row rationality consumer are closed at author standing (tier 0; no independent review or Lean formalization). Proving a cofinal H1 upper estimate for [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/multiplicative_returns/even_corrections|the source-conditioned paired construction]] remains open.
