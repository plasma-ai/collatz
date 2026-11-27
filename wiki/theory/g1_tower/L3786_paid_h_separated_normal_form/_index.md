---
name: theory/g1_tower/L3786_paid_h_separated_normal_form
desc: Paid separation of both phase meshes with a bounded original-source prefix and vanishing proportional cost on deep tails.
tags: []
sources: []
id: L3786
statement: |
  Let k complete selected-anchor resets of one positive integer shortcut-T orbit
  have depths d_0,...,d_k, original odd bank M, stretch lengths G_i, odd counts o_i
  and positive odd tolls A_i (0<=i<k). Put D_i=d_i+o_i, K_i=G_i+d_(i+1),
  D=sum D_i, K=sum K_i, alpha_i=sum_(j>i)D_j, beta_i=sum_(j<i)K_j,
  a=log_2(3), c=out(M), where out removes all factors 2 and 3. Fix h>=1,
  z=h-1, s>=2 with d_1,...,d_k>=s and gamma=a-1-a z/s>0.
  Merge adjacent complete toll blocks whenever their exact ternary phases differ
  by less than h in decreasing order. A block [l,r] has binary phase beta_l,
  ternary phase at least alpha_l-z(r-l), and outside coefficient at most
  3^(z(r-l)) B_s product_(i=l..r)A_i, where B_s=(1-2(2/3)^s)^(-1).
  Absorb a complete initial segment into the original source until the source
  phase exceeds the next phase by at least h. Its clock q satisfies gamma q<=log_2 c.
  After division by 2^q the row is X=2^N m_k=3^p_0 C_0+sum_(j=1..t)2^b_j 3^p_j C_j,
  N=K-q, with t<=k, C_j positive and prime to 6, C_0<=c,
  product_(j=0..t) C_j<=c B_s^k 3^(zk) product_i A_i,
  p_(j-1)-p_j>=h, and, if t>0, b_1=0 and every successive binary gap,
  including N-b_t, at least s. Every complete prefix has the next binary valuation.
  If t=0 then K=q. On any fixed infinite actual chain whose depths tend to
  infinity, after fixing an original anchor with all later depths >=max(2,h),
  the same construction has q=O(1), bounded C_0, k=o(K), and total logarithmic
  coefficient overhead O_h(k)+O(1)=o(K), even without the initial gamma condition.
  For 0<epsilon<1 this preserves the fully charged raw loss up to o(K).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L3780]
created: 2026-10-27T17:48:59Z
updated: 2026-10-27T17:48:59Z
---

# theory/g1_tower/L3786_paid_h_separated_normal_form

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3786_paid_h_separated_normal_form/_proof|_proof]]: Paid separation of both phase meshes with a bounded original-source prefix and vanishing proportional cost on deep tails.

***

The result constructs separated phases from complete actual words. It bounds
the discarded clock by the original integer, rather than treating a joining
bank as a free source. It supplies no arithmetic estimate uniform in support.

**Dependency roles.** [[theory/g1_tower/L3780_original_source_normal_form/_index|L3780 supplies
the complete positive-toll identity and the positive correction account]];
the proof below pays the extra phase deficit needed for gap h.


**Standing.** Author-recorded proof, tier 0. No independent review or formal verification is claimed.

**How to verify.** Read the [proof](_proof.md) and replay the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/evidence/_index|exact controls with their stated finite scope]].

## Roadmap

The stated proposition is closed at author standing; the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/_index|uniform cycle-loss supplier]] remains open.
