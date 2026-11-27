---
name: theory/g1_tower/L1463_actual_grouping_gain
desc: |
  The primitive common divisor of reset groups is an endpoint-bank gcd.
  Every divisor of the tape-only cap occurs among finite realizers.
tags: []
sources: []
id: L1463
statement: |
  For k>=1 actual positive odd-bank g=1 resets with depths d_0,...,d_k,
  put D=sum_(a<k)d_a, K=sum_(a<k)(d_(a+1)+1),
   t_l=3^(sum_(l<a<k)d_a)*2^(sum_(a<l)(d_(a+1)+1)), 0<=l<k.
  Partition 3^D M and these carries into positive group sums y_G with
  at least one carry-only group. Let out remove all factors 2 and 3,
  and I_*=gcd_(carry-only G) out(sum_(l in G)t_l). Then
   out(gcd_G y_G)=gcd(m_k,I_*).
  Every positive divisor of I_* occurs as this gain among positive odd
  realizers M_t=M_0+t2^(K+1) of the same finite tape. In particular two
  carry-only groups do not make the gain independent of M: for d=(4,4,4,4,4)
  and groups {bank},{c_0,c_1},{c_2,c_3}, I_*=113, while M=42799 and
  M=169912111 give gains 1 and 113. If the bank group consists exactly
  of bank and carries 0,...,b (b<=k-2), it is a restart at m_(b+1):
  B_prim(P)=beta_(b+1)+B_prim(P'), K=beta_(b+1)+K', where
  beta_j=sum_(a<j)(d_(a+1)+1), C=gcd_G y_G, and
  B_prim=v2(C)+sum_G log2 out(y_G/C). No condition 3 does not divide M
  is needed. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-25T01:12:06Z
updated: 2026-10-25T01:19:08Z
---

# theory/g1_tower/L1463_actual_grouping_gain

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L1463_actual_grouping_gain/_proof|_proof]]: Replacing the bank group by the total preserves the outside gcd; a
unit endpoint increment realizes every permitted finite gain.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
the exact gain, all its attainable finite values, and the restart identity.
The [shared exact evidence](../L1462_joint_carry_evaluation/evidence/_index.md)
checks direct shortcut realizations and all prime multiplicities.

[[theory/g1_tower/L1459_primitive_grouped_budget/_index|L1459 gives the
primitive-budget context]]; the identities here are re-derived directly.
The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_grouping|fixed-integer grouping problem]] remains
open because finite variation of M gives no gain along one infinite orbit.

## Roadmap

The stated identities and counterexample are closed at author standing.
A global useful-partition supplier must control these endpoint gains and
the primitive height at the same M.
