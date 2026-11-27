---
name: theory/models_computation/pair_trace/L7792_ordered_source_slot_price
desc: "An explicit four-choice price on each unchanged source dominates both the literal two-step head and the height-compatible matching payment."
tags: []
sources: []
id: L7792
statement: |
  For a positive shortcut Collatz child window with integer N>=11 and
  0<=h<=N, let U=3^h/2^N>1, j=ceil(log_2 U), R=jU, M=j^3, t=N-2.
  For each fixed integer 1<=m<=M set y=T^t(m), p=o_t(m). For a,eta in {0,1},
  let r be the least positive integer of parity eta with
  r>=(3^a y+a)/2 and, if p+a>0, r not divisible by three.
  Discard the choice if r>3^{p+a}; its value otherwise is
  6^{p+a+eta}(R-(3^eta r+eta)/2)_+.
  Let P_m(R) be the maximum of these values and zero, and let
  Ucal_{N,h}(M)=sum_{m<=M}P_m(R)/(R6^h).
  Then the literal head contribution is at most Ucal, and the cubic-head
  height-compatible matching payment of L7788, divided by R6^h, is at most
  Ucal. Each normalized price is at most c_alpha(j/m)^alpha,
  where alpha=log_3 6 and c_alpha=alpha^alpha/(alpha+1)^{alpha+1}<3/16.
  Consequently Ucal_{N,h}(1)+5/16<1/2 for every window with j=1.
status: proved
tier: 0
depends_on: [L7787, L7788]
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:59:05Z
---

# theory/models_computation/pair_trace/L7792_ordered_source_slot_price

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7792_ordered_source_slot_price/_proof|_proof]]: Proof of L7792 with the exact quantifiers and source qualifications retained.

***

The [proof](_proof.md) keeps each source's actual preceding endpoint and
odd count. The candidate price relaxes its next branch and endpoint, but
the source is unchanged at every horizon. The consumed matching is
[[theory/models_computation/pair_trace/L7788_height_compatible_matching/_index|height-compatible ordinary-source assignment]];
the sourcewise maximum uses the argument of
[[theory/models_computation/pair_trace/L7787_six_weight_source_tail/_index|the summable source tail]].
This is author-recorded, tier 0.

## Verification

The [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/evidence/_index|exact checker]] verifies literal
domination and the continuous three-hinge upper price on the stated
finite domains. The proof supplies domination for every admissible
window; finite tests do not establish a uniform numerical payment.

## Roadmap

The domination theorem is closed. The proposed stronger supplier is
$\mathcal U_{N,h}(j^3)+(5/16)j^{-1/5}<1/2$.
It is proved for $j\le32$ by
[[theory/models_computation/pair_trace/L7794_six_weight_bounded_scale/_index|the certified sector]],
and remains open for larger $j$ in the
[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/_index|source-payment sketch]].
