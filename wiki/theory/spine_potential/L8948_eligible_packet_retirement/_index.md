---
name: theory/spine_potential/L8948_eligible_packet_retirement
desc: "Eligible backward streams have a finite first exit, injective defect ownership, and a summable complete packet-birth budget."
tags: []
sources: []
id: L8948
statement: |
  For u,K of L8945 set F(y)=sup_(T^t(n)=y,3^(5o_t(n))<=(y+1)^12)u(n)lambda_t(n)^(1/4), f=F^4, a(x)=3/2 for odd x and 1/2 for even x, and D={x:a(x)f(x)>f(Tx)}. Then v<=F<=K and F(y)<=13*2^(1/4)(y+1)^(9/80). Every source has a first eligibility exit sigma(n)<=15log_2(n+1)+1; z_n=T^sigma(n)(n) satisfies z_n+1<=(3/2)(n+1)^10. For x in D, choose the least source and then least time attaining F(x). Different x have different chosen sources n, x is their first-exit edge, and r_x=a(x)f(x)=u(n)^4lambda_sigma(n)(n). With z_x=Tx and w(y)=(y+1)^(4/5), sum_(x in D, chosen n>=N)r_x/w(z_x)<=(6/5)13^4N^(-5/2), and the same sum with factor (z_x+1)^(1/8) is at most (16/5)13^4N^(-5/4), for N>=1. These are birth budgets only; no bound on subsequent amplification is asserted.
status: proved
tier: 0
lean: Collatz.L8948.claim
depends_on: [L8943, L8945]
created: 2026-10-28T00:00:00Z
updated: 2026-11-25T01:24:40Z
---

# theory/spine_potential/L8948_eligible_packet_retirement

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8948_eligible_packet_retirement/_proof|_proof]]: Eligible backward streams have a finite first exit, injective defect ownership, and a summable complete packet-birth budget. Proof scope and boundary accounting.

***

The [[theory/spine_potential/L8945_dominant_stream_partition/_index|attained transported streams and positive carry]] supply the source price and maximization argument. The larger comparator includes the all-odd predecessors excluded by the refuted short cutoff. Each positive defect is assigned a complete actual exiting packet. The [[theory/spine_potential/L8949_first_defect_packet_identity/_index|first-defect maximum identity]] retains its full future; summability at birth does not pay that future.

## Roadmap

The birth budgets are proved at author scope. No bound on the later amplification of a packet is established; the PACKET gap of the [[research/spine_potential/late_source_green/packet_envelope/_index|packet sketch]] keeps that obligation explicit.

## Verification

Author-recorded, tier 0. The [proof](_proof.md) gives the complete argument at the stated scope. The [[research/spine_potential/late_source_green/packet_envelope/evidence/_index|exact evidence]] replays the finite controls and certificates; these do not prove any open global norm. The declaration named in the `lean:` field,
`Collatz.L8948.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide); its proof uses the Lean proofs of
[[theory/spine_potential/L8943_all_odd_source_transport/_index|L8943]] and
[[theory/spine_potential/L8945_dominant_stream_partition/_index|L8945]]. No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained, and no independent review
is asserted, so the tier stays as recorded.
