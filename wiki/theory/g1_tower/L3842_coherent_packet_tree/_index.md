---
name: theory/g1_tower/L3842_coherent_packet_tree
desc: Exact coherent packet-tree norm identities, outside-gcd refunds and the signed height correction.
tags: []
sources: []
id: L3842
statement: |
  All logarithms are base two. For q=3 (or q=5 where explicitly
  stated), out_q(n) removes every factor of 2 and q from |n|. For nonzero
  integer inputs x_i of nonzero sum z, include -z, divide by the full gcd g,
  and set H=max |x_i/g| including the endpoint, W=product out_q(x_i/g)
  including the endpoint, R=H/W and Phi=log R. Nondegenerate means that
  the full zero relation has no nonempty proper zero subsum.

  For a primitive positive strict row z=2^N u=t_0+...+t_m,
  t_0=3^p0 C_0, t_i=2^bi 3^pi C_i, with positive C_i,u prime to six,
  0=b_1<...<b_m<N and p_0>...>p_m=0, let any binary tree have
  the original terms as leaves, each used once. At each internal node
  write a_v,b_v for the child sums, s_v=a_v+b_v and g_v=gcd(a_v,b_v).
  Use the complete primitive triple at every node. Define
  J=sum_proper_internal log out(s_v)-2 sum_internal log out(g_v),
  S=sum_internal log H_v, G=sum_internal log out(g_v), and
  V=sum_internal log(out(a_v)out(b_v)/out(g_v)^2).
  Then Phi_full=sum_v Phi_v+J, S=log H_full+J+G, and
  J=V-sum_i log C_i. These identities allow arbitrary subsets, not
  only contiguous packets. For signed strict rows with all subtotals
  nonzero, the Phi identity has the additional term
  log eta_full-sum_v log eta_v, where eta is maximum absolute raw
  coordinate divided by the absolute subtotal. The positive identities
  need not hold on arbitrary non-strict reassigned rows.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:50:00Z
updated: 2026-10-27T17:53:11Z
---

# theory/g1_tower/L3842_coherent_packet_tree

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3842_coherent_packet_tree/_proof|_proof]]: Proof, finite scope and open application of L3842.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
retains the construction, its hypotheses and its limits. No independent
verification or proof of L527 is asserted.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/_index|coherent transport sketch]] explains its role in
the remaining whole-target gap. The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/evidence/_index|exact evidence]]
regenerates the finite witnesses and checks both control charts.

## Roadmap

The stated result is complete at author standing. Cofinal preservation
with a useful upper consumer and a ranked source assignment remain open.
