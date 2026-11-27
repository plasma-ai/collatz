---
name: theory/models_computation/pair_trace/L7752_tight_record_reduced_payment
desc: "Restricting reduced-center payments to consecutive tight records does not repair their monotonicity."
tags: []
sources: []
id: L7752
statement: |
  For every positive integer m, let 2^u*T^u(m)=P_u*m+B_u,
  P_u=3^o_u, lambda_u=P_u/2^u, and let J(m) consist of the
  strict record minima greater than one among the nonempty coefficient
  prefixes. Put g_u=gcd(P_u-2^u,B_u) and R_u=(T^u(m)-m)/g_u
  for u in J(m). The proposed assertion is R_v<=R_u whenever
  u<v are consecutive elements of J(m).
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T08:41:12Z
updated: 2026-10-27T08:41:12Z
---

# theory/models_computation/pair_trace/L7752_tight_record_reduced_payment

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7752_tight_record_reduced_payment/_refutation|_refutation]]: A single length-eleven parity cylinder gives an infinite family of rising payments at consecutive tight records.

***

The family $m=1087+2048k$, $k\ge0$, has consecutive tight records 9 and 11
with $R_9=66+124k$ and $R_{11}=75+139k$. The payment rises while the
actual endpoint falls.

This defeats the ordered-record repair of the monotonicity refuted by
[[theory/models_computation/pair_trace/L7503_reduced_center_payment_monotonicity/_index|L7503 on unrestricted consecutive prefixes]].
It does not rule out other ordered estimates that retain the gcd term.

## Verification

Author-recorded refutation, tier 0. The [refutation](_refutation.md) proves the
whole arithmetic progression. The
[[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|finite evidence]]
replays $k=0,1,10,1000$.

## Roadmap

The stated monotonicity is refuted. The
[[research/spine_potential/fixed_source_phase_discrepancy/repairs|repair analysis]]
retains the gcd contribution and identifies the unbounded height term that
remains.
