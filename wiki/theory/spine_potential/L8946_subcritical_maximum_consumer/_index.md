---
name: theory/spine_potential/L8946_subcritical_maximum_consumer
desc: "A subcritical polynomial bound on the transported maximum implies no divergence by a distinct-integer carry argument."
tags: []
sources: []
id: L8946
statement: |
  For K of L8945, if K(y)<=A(y+1)^beta for every positive integer y, with finite A and 0<=beta<5/24, every positive shortcut Collatz orbit is eventually periodic (L529). This implication uses no L6000 premise. If beta=0, every distinct prefix x_0,...,x_H from m satisfies (H+1)^5<=6m^6(A/v(m))^24. Independently of this open hypothesis, for every n>=1 and 0<=t<=T_7(n), where T_7 is the cumulative time of seven size renewals tau(x)=max(1,floor(log_2 x)), one has u(n)lambda_t(n)^(1/4)/(T^t(n)+1)^(1/5)<156n^(-102571/3125000). No all-time growth bound is claimed.
status: proved
tier: 0
depends_on: [L8945, L8943, L8933]
created: 2026-10-28T00:00:00Z
updated: 2026-12-04T02:10:50Z
---

# theory/spine_potential/L8946_subcritical_maximum_consumer

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8946_subcritical_maximum_consumer/_proof|_proof]]: A subcritical polynomial bound on the transported maximum implies no divergence by a distinct-integer carry argument. Proof scope and boundary accounting.

***

The [[theory/spine_potential/L8945_dominant_stream_partition/_index|transported maximum K]] is combined with distinct positive integers, not an averaged orbit law. [[theory/spine_potential/L8943_all_odd_source_transport/_index|L8943 supplies the price u and its majorant]]: through each source's all-odd predecessor, u pays the fixed original price v(m) at every horizon, and the majorant bounds the seven-renewal stream. The [[theory/spine_potential/L8933_exact_size_renewal_kernel/_index|size-renewal convention and positive carry]] supply the finite initial bound. The consequence is [[theory/spine_potential/L529_no_divergent_orbit/_index|absence of divergent orbits]], conditional on the stated global maximum bound. It neither classifies positive cycles nor changes the standing of L6000 or L6001.

## Roadmap

The conditional implication, the beta=0 prefix count and the seven-renewal bound are proved at author scope. The maximum bound K(y)<=A(y+1)^beta with beta<5/24 is not established, and no all-time growth bound is claimed. The [[research/spine_potential/late_source_green/packet_envelope/_index|packet-envelope sketch]] and the [[research/spine_potential/late_source_green/remaining_gap|remaining gap]] keep that obligation explicit.

- [ ] This page says the size-renewal convention and positive carry of L8933
  supply the finite initial bound. L8933's statement does not assert positive
  carry; the proof derives the carry identity itself, as its display (1). What
  `depends_on` then takes from L8933 is the renewal clock alone, and this
  statement defines that clock in full. Rewording the sentence, and deciding
  whether a definition that the statement restates warrants the edge, would
  close this.

## Verification

Author-recorded, tier 0. The [proof](_proof.md) gives the complete argument at the stated scope. The [[research/spine_potential/late_source_green/packet_envelope/evidence/_index|exact evidence]] replays the finite controls and certificates; these do not prove any open global norm. No independent review or Lean warrant is asserted.
