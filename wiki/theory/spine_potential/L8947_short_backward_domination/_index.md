---
name: theory/spine_potential/L8947_short_backward_domination
desc: "Refuted domination by the square-summable short backward envelope, with an exact infinite all-odd counterfamily."
tags: []
sources: []
id: L8947
statement: |
  For K and u of L8945 define F_0(y)=sup_(T^t(n)=y,3^o_t(n)<=y)u(n)lambda_t(n)^(1/4). There exists a finite constant C such that K(y)<=C F_0(y) for every positive integer y.
status: refuted
tier: 0
depends_on: [L8945]
created: 2026-10-28T00:00:00Z
updated: 2026-10-31T20:24:32Z
---

# theory/spine_potential/L8947_short_backward_domination

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8947_short_backward_domination/_refutation|_refutation]]: Refuted domination by the square-summable short backward envelope, with an exact infinite all-odd counterfamily. Proof scope and boundary accounting.

***

The [[theory/spine_potential/L8945_dominant_stream_partition/_index|maximum of actual transported streams]] defines K. The short comparator is indeed square summable, but this does not make it a majorant. At y=3^J-1 its exact value is too small by an unbounded factor. This rules out every finite comparison constant for this cutoff, while the [[theory/spine_potential/L8948_eligible_packet_retirement/_index|larger eligible comparator]] retains the counterfamily.

## Roadmap

The counterfamily refutes the stated domination at author scope, and nothing remains open for this cutoff. The [[research/spine_potential/late_source_green/packet_envelope/failed_closures|failed closures]] record it beside the open PACKET norm, which it does not refute.

## Verification

Author-recorded, tier 0. The [refutation](_refutation.md) gives the complete argument at the stated scope. The [[research/spine_potential/late_source_green/packet_envelope/evidence/_index|exact evidence]] replays the finite controls and certificates; these do not prove any open global norm. No independent review or Lean warrant is asserted.
