---
name: theory/spine_potential/L8949_first_defect_packet_identity
desc: "The full maximum equals its eligible comparator plus the maximum of whole first-defect packets; two complete post-birth renewals are paid."
tags: []
sources: []
id: L8949
statement: |
  With K,F,f,D,r_x,z_x and w from L8948, K(y)^4=max(f(y),sup_(x in D,t>=0:T^t(z_x)=y)r_x lambda_t(z_x)), with the empty supremum zero. Put A(z)=sup_(t>=0)lambda_t(z)w(z)/w(T^t(z)). The condition P=sup_(x in D)(r_x/w(z_x))A(z_x)<infinity is equivalent to sup_y K(y)^4/w(y)<infinity and implies L529 by L8946 at beta=1/5. The stronger condition A(z_x)<=C(z_x+1)^(7/20) for all x in D suffices, since r_x<=4*13^4(z_x+1)^(9/20). For every z>=1 and t<=T_2(z), lambda_t(z)w(z)/w(T^t(z))<4z^(39/125)<=4(z+1)^(7/20)z^(-19/500). Neither P nor the all-time sufficient amplification bound is proved finite.
status: proved
tier: 0
depends_on: [L8948, L8946, L8933]
created: 2026-10-28T00:00:00Z
updated: 2026-12-04T02:10:50Z
---

# theory/spine_potential/L8949_first_defect_packet_identity

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8949_first_defect_packet_identity/_proof|_proof]]: The full maximum equals its eligible comparator plus the maximum of whole first-defect packets; two complete post-birth renewals are paid. Proof scope and boundary accounting.

***

The [[theory/spine_potential/L8948_eligible_packet_retirement/_index|eligible comparator and exact frozen packet births]] supply f and r_x. The identity uses a maximum of complete packets and retains every actual continuation. The [[theory/spine_potential/L8946_subcritical_maximum_consumer/_index|distinct-integer consumer]] turns its open subcritical bound into L529. The [[theory/spine_potential/L8933_exact_size_renewal_kernel/_index|size-renewal definition]] specifies the paid two-renewal head. The [[research/spine_potential/late_source_green/packet_envelope/_index|editable packet sketch]] isolates the unbounded remainder.

## Roadmap

The maximum identity, the equivalence with bounded K^4/w and the two-renewal head bound are proved at author scope. Finiteness of P and the sufficient amplification bound are not established; the [[research/spine_potential/late_source_green/packet_envelope/_index|packet sketch]] states the remaining PACKET gap.

- [ ] The two-renewal head bound cites "the complete-segment height bound
  proved in L8946". That bound says that every state through tau(x) steps from
  x is below 3x^d, with d=log_2 3. It is a step of L8946's proof and no clause
  of L8946's statement. A proof of the bound here, or a clause for it in
  L8946's statement, would close this.

## Verification

Author-recorded, tier 0. The [proof](_proof.md) gives the complete argument at the stated scope. The [[research/spine_potential/late_source_green/packet_envelope/evidence/_index|exact evidence]] replays the finite controls and certificates; these do not prove any open global norm. No independent review or Lean warrant is asserted.
