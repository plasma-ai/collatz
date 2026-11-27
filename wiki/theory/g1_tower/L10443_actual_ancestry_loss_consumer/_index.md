---
name: theory/g1_tower/L10443_actual_ancestry_loss_consumer
title: A logarithmic actual-ancestry loss bound would exclude H1
desc: A conditional L527 consumer with bounded original-source absorption, full endpoint phase and affordable integer-companion corrections.
id: L10443
statement: |
  Put a=log2(3), epsilon=1/100. Fix integers h>=1 and s>=2 with
  gamma=a-1-a(h-1)/s>0. Use the complete actual reset rows and h-merge
  normalization of L10441, selecting only anchors of depth at least s.
  For each fixed initial positive-integer anchor 2^d0 M-1, suppose there
  are finite nonnegative constants A_source,B_source such that every
  normalized finite prefix of that same orbit satisfies
  R_norm<=A_source sum_j log2(2+K'_j)+B_source,
  where R_norm=N-log2 C0-sum_j log2 C_j-epsilon log2(2^N m_k),
  q is the clock absorbed into the original source, N=K-q,
  C0=out(m_J), and the sum is over the surviving blocks.
  Then no positive-integer shortcut orbit satisfies H1, hence L527.
  The displayed source-dependent estimate is a hypothesis, not asserted.
  Equivalently up to changing A_source, it may be replaced by
  sum_j(d_end(j)+a e_j-T_j)<=log2 C0+epsilon log2(2^N m_k)
  +A_source sum_j log2(2+K'_j)+B_source, with e_j and T_j from
  L10441 and L10442. The equivalence is between these two suppliers,
  not between either supplier and L527.
status: proved
tier: 0
depends_on: [L577, L1453, L10441, L10442]
created: 2026-10-28T15:31:21Z
updated: 2026-10-28T15:31:21Z
---

# A logarithmic actual-ancestry loss bound would exclude H1

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10443_actual_ancestry_loss_consumer/_proof|_proof]]: Positive raw depth mass survives paid merging and bounded absorption; Jensen's inequality makes logarithmic block costs sublinear.

***

H1 retains the full tending quantifier: for every depth bound, every
sufficiently late present-dominated time exceeds it. A time $t$ is
present-dominated when $3v_2(x_t+1)-2t$ is at least the score at every
later time. The target is
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]].

In the hypothesis the constants depend on the fixed initial anchor, $h$
and $s$, but not on the endpoint, eligible anchor selection, merge history,
or absorbed prefix. Every word and bank comes from the same ordinary
positive integer. An empty normalized tail has $N=0$. The endpoint
$2^Nm_k$ keeps its entire ternary factor.

The [[theory/g1_tower/L10443_actual_ancestry_loss_consumer/_proof|proof]]
is author-recorded, tier 0. It includes the elementary coefficient and
source-absorption estimates needed for the implication; it requires no
unavailable normalization premise or external uniform S-unit constant.
The source-dependent supplier remains open. No assertion that it is
strictly weaker than L527 has been established or independently reviewed.

## Roadmap

The conditional implication and equivalence of suppliers are proved at
author standing. The
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/_index|research sketch]]
states the remaining original-source charge and the tested failed repairs.
