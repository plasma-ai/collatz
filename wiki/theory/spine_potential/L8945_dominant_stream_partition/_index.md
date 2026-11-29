---
name: theory/spine_potential/L8945_dominant_stream_partition
desc: "The transported maximum has attained owners, an exact owned-segment partition, and explicit descent and coefficient consequences."
tags: []
sources: []
id: L8945
statement: |
  For the positive shortcut T, lambda_t(n)=3^o_t(n)/2^t and the transported price u of L8943, let K(y)=sup_(T^t(n)=y)u(n)lambda_t(n)^(1/4). Then K is finite, K>=v, and every endpoint has finitely many maximizing pairs. Choosing least n then least t, each source owns an initial segment [0,sigma*(n)) with distinct endpoints, and sum_y K(y)^2=sum_n u(n)^2 sum_(t<sigma*(n))lambda_t(n)^(1/2), as an extended nonnegative equality. With delta(n)=min{t:T^t(n)+1<(n+1)^(11/12)/(2^(1/6)13^(2/3))} and rho(n) the first repeat time, each infinite when no such t exists, sigma*(n)<=min(delta(n),rho(n)). Finiteness of DESC=sum_n 169(n+1)^(-9/4)sum_(t<min(delta,rho)(n))(T^t(n)/n)^(1/2) implies square summability of K and eventual periodicity of every orbit. If S=sum_y K(y)^2 is finite, lambda_t(m)<=S^2(m+1)^5/2^(4v_3(m+1)) for all m,t. No displayed infinite norm is asserted finite.
status: proved
tier: 0
lean: Collatz.L8945.claim
depends_on: [L8943]
created: 2026-10-28T00:00:00Z
updated: 2026-11-24T18:27:42Z
---

# theory/spine_potential/L8945_dominant_stream_partition

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8945_dominant_stream_partition/_proof|_proof]]: The transported maximum has attained owners, an exact owned-segment partition, and explicit descent and coefficient consequences. Proof scope and boundary accounting.

***

The [[theory/spine_potential/L8943_all_odd_source_transport/_index|actual predecessor transport and its source majorant]] supply u and pay the same original v(m) at every horizon. The partition assigns one payment per actual endpoint; it supplies no bound on the total payment. The [[research/spine_potential/late_source_green/packet_envelope/ownership|ownership analysis]] records the surviving-source obstruction and complete finite witnesses.

## Verification

Author-recorded, tier 0. The [proof](_proof.md) gives the complete argument at the stated scope. The [[research/spine_potential/late_source_green/packet_envelope/evidence/_index|exact evidence]] replays the finite controls and certificates; these do not prove any open global norm. The declaration named in the `lean:` field,
`Collatz.L8945.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide); its proof uses the Lean proof of
[[theory/spine_potential/L8943_all_odd_source_transport/_index|L8943]]. No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained, and no independent review
is asserted, so the tier stays as recorded.

## Roadmap

No mathematical obligation remains for the stated scoped result. Finiteness of DESC and finiteness of S=sum_y K(y)^2 are unproved sufficient conditions for L529, and neither is known to be necessary; the [[research/spine_potential/late_source_green/packet_envelope/ownership|ownership analysis]] reduces finiteness of S to the owned mass after T_3(n), the open SQPACK alternative.
