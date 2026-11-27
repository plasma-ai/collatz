---
name: theory/models_computation/pair_trace/L7787_six_weight_source_tail
desc: "Ordinary-source positivity bounds every six-weight window tail and proves all first-bit windows at every horizon."
tags: []
sources: []
id: L7787
statement: |
  Let T be the positive shortcut Collatz map, and o_n(m) its odd-input
  count in the first n steps from m. For n>=1, 0<=h<=n and U=3^h/2^n>1,
  put j=ceil(log_2 U), R=jU, alpha=log_3 6 and K_n(R)=
  sum_{m>=1}6^{o_n(m)}(R-T^n(m))_+. For every integer M>=1,
  sum_{m>M}6^{o_n(m)}(R-T^n(m))_+/(R6^h)
  < (5/16) j^alpha M^{1-alpha}.
  In particular M=j^3 gives a tail less than (5/16)j^{-1/5}.
  If j=1, then K_n(R)<R6^h/2 for every n and h in this domain.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:29:02Z
updated: 2026-10-28T06:52:04Z
---

# theory/models_computation/pair_trace/L7787_six_weight_source_tail

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7787_six_weight_source_tail/_proof|_proof]]: Proof of L7787: Ordinary-source positivity bounds every six-weight window tail and proves all first-bit windows at every horizon.

***

The [proof](_proof.md) uses the realizer of each same ordinary positive
integer, not a density statement. It is author-recorded, tier 0.
The [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_tail|head reduction]]
retains sources $m\le j^3$ with their actual preceding heights and carry.
The head bound is still open at growing scale; the first-bit theorem is a
declared class, not the full window conjecture. The separate
[[theory/models_computation/pair_trace/L7794_six_weight_bounded_scale/_index|bounded-scale certificate]]
uses this tail to pay all actual windows through scale 64.

## Verification

The [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/evidence/_index|shared exact evidence entry point]] checks the integer
constant comparisons and three exact head-cut certificates with these
infinite tails attached. The tail and first-bit conclusions use the
analytic proof for all horizons.

## Roadmap

The stated tail and first-bit class are closed. Bound the finite head
uniformly at the remaining scales $j\ge65$ in the
[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/_index|source-payment sketch]].
