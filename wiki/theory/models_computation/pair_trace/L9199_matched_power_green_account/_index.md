---
name: theory/models_computation/pair_trace/L9199_matched_power_green_account
desc: "A matched-power Green function gives an unconditional pointwise finite strict superaccount whose original cost is the time sum of the source trace."
tags: []
sources: []
id: L9199
statement: |
  For the positive odd map S(y)=(3y+1)/2^v2(3y+1), let
  c_n(y)=3^n/2^A_n(y), L_n(y)=S^n(y)/c_n(y), and
  P V(x)=sum_(z:Sz=x)c_1(z)^2 V(z). For every 1<p<2 put
  beta=2-p, Q_p W(x)=sum_(z:Sz=x)c_1(z)^p W(z), and
  W_p=sum_(n>=0)Q_p^n 1. Then W_p is finite at each positive odd
  integer and V_beta(x)=x^beta W_p(x) satisfies
  V_beta-P V_beta>=x^beta>0. Its possibly infinite original cost is
  sum_x V_beta(x)/x^2=sum_(n>=0)sum_y L_n(y)^(-p).
  On Z_3, the same guarded operator has Haar mean multiplier
  Z_p=3^(p-1)/(2^p-1), so integral Q_p^n 1 dm=Z_p^n.
  No finiteness of the original cost is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T05:10:30Z
---

# theory/models_computation/pair_trace/L9199_matched_power_green_account

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L9199_matched_power_green_account/_proof|_proof]]: Positive inverse paths and cycle repeats prove pointwise finiteness; carry gives strict surplus and Tonelli exposes its unpaid cost.

***

The [complete proof](_proof.md) is author-recorded at tier 0. The
pointwise account allows ordinary positive cycles. Its original
inverse-square cost remains unpaid.

The inverse densities are the ones in
[[theory/models_computation/pair_trace/L9186_matched_power_trace_limits/_index|L9186's matched-power trace]].
Their time sum is a different pending estimate from rate-free trace
decay. The
[[research/spine_potential/reachable_pair_potential/source_banks/green_accounts|Green-account discussion keeps those obligations separate]].

## Verification

Positive inverse guards, first hits and geometric cycle repeats prove
pointwise finiteness. Tonelli proves the cost identity. No finite
computation certifies that cost is finite. The
[[research/spine_potential/reachable_pair_potential/source_banks/evidence/_index|shared evidence recomputes the finite sign and cycle controls]].
No independent review or proof of L529 is claimed.

## Roadmap

The pointwise construction and cost identity are proved at author
standing. Establishing its cost finiteness remains open; it is not a
requirement imposed on L9186's rate-free consumer.
