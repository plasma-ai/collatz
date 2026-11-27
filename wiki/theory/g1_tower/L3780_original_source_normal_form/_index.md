---
name: theory/g1_tower/L3780_original_source_normal_form
desc: |
  Complete positive reset chains admit a paid, strictly ordered ternary normal
  form after a prefix whose dyadic clock is bounded by the original outside bank.
tags: []
sources: []
id: L3780
statement: |
  Let k>=1 complete selected-anchor resets of one positive integer shortcut-T
  orbit have depths d_0,...,d_k, original odd bank M, and positive odd stretch
  tolls A_i, with D_i=d_i+o_i, K_i=G_i+d_(i+1), D=sum D_i and K=sum K_i.
  Write alpha_i=sum_(h>i)D_h, beta_i=sum_(h<i)K_h, a=log_2(3), and
  out(n)=n/(2^v2(n)3^v3(n)). Normalize the tolls
  2^beta_i 3^alpha_i A_i by merging adjacent blocks whenever the left exact
  ternary valuation is at most the right one. The normalized blocks with
  valuation at least D+v3(M) form a complete initial prefix J, whose reset
  clock q=sum_(i<J)K_i satisfies 3^q<=2^q out(M), and out(m_J)<=out(M).
  If all internal selected depths are at least s>=2, absorbing that prefix
  into the unsplit source and dividing by 2^q gives
  2^(K-q)m_k=3^p_0 C_0+sum_(j=1..m)2^b_j 3^p_j C_j, where m<=k,
  p_0>p_1>...>p_m>=0, all C_j are positive and coprime to 6,
  C_0<=out(M), and product C_j<=out(M) B_s^m product A_i,
  B_s=(1-2(2/3)^s)^(-1). If m>=1 then 0=b_1<b_2<...<b_m;
  if m=0 then K=q. Each toll block retains its consecutive original ancestry.
  Before absorption, every partition of the source and normalized toll blocks
  has total excess ternary valuation at most log_2(out(M))/(a(a-1)),
  where excess is measured above the least normalized phase in each group.
  After absorption that excess is zero. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:56:58Z
updated: 2026-10-27T09:56:58Z
---

# theory/g1_tower/L3780_original_source_normal_form

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3780_original_source_normal_form/_proof|_proof]]: Complete-toll normalization, original-prefix cutoff, and paid source absorption.

***

The [proof](_proof.md) retains one ordinary positive integer through the
entire eliminated chain. It charges each complete toll once and bounds the
absorbed prefix by the original outside bank. The clock bound and source
coefficient bound require no H1 assumption. The coefficient-product estimate
uses the stated lower bound on internal depths.

**Standing.** Author-recorded proof, tier 0. The finite executable checks
are controls of the algebra and constructions; they do not independently
verify the universal proof. The claim supplies no estimate uniform in the
number of remaining blocks and does not prove L527.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/_index|joint-clock
sketch]] explains how the normalization preserves the positive H1 loss
margin and isolates the remaining arithmetic estimate. Its
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/evidence/_index|shared
evidence]] includes actual finite words with several high-phase blocks,
large prescribed source cancellation, and the admissible seed-seven root.

The excess in the statement is measured over the normalized block phases.
It is not the raw charge in
[[theory/g1_tower/L3782_general_toll_grouping_charge/_index|L3782's arbitrary-group
inequality]], and does not apply to an expansion into many copies of the source.

## Roadmap

The stated normal form is closed at author standing. Controlling its growing
support, or compressing it while retaining both small coefficients and a
positive residual-clock ratio, remains open on the linked research sketch.
