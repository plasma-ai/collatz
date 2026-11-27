---
name: theory/models_computation/pair_trace/L7789_six_weight_window
desc: "An open six-weight initial-window bound would give a uniform ordinary-source half-bit estimate and exclude divergence at the qualified reciprocal premise."
tags: []
sources: []
id: L7789
statement: |
  Let T(m)=m/2 for even positive integers and (3m+1)/2 for odd ones.
  Let o_n(m) be the number of odd inputs in the first n steps and
  K_n(R)=sum_{m>=1}6^{o_n(m)}(R-T^n(m))_+.
  For every integer n>=1 and 0<=h<=n with U=3^h/2^n>1, put
  j=ceil(log_2 U) and R=jU. Then K_n(R)<R6^h/2.
status: open
depends_on: []
created: 2026-10-28T04:29:02Z
updated: 2026-10-28T06:52:04Z
---

# theory/models_computation/pair_trace/L7789_six_weight_window

[[theory/models_computation/pair_trace/_index|..]]

***

The [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/_index|complete conditional sketch]]
shows that this would imply $\theta_n>\lceil\log_2\lambda_n\rceil/2$
when $\lambda_n>1$, hence $\lambda_n\le4^{\theta_n}$ and a uniform
one-scale original-source moment. At
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000's author standing]],
that excludes divergence. No converse, strict weakening, or independent
verification is claimed.

The [[theory/models_computation/pair_trace/L7786_six_weight_phase_identity/_index|exact signed expansion]]
and [[theory/models_computation/pair_trace/L7788_height_compatible_matching/_index|matching payment]]
are available. [[theory/models_computation/pair_trace/L7787_six_weight_source_tail/_index|L7787]]
proves all first-bit windows and the uniform large-source tail.
[[theory/models_computation/pair_trace/L7794_six_weight_bounded_scale/_index|The certified bounded-scale theorem]]
proves the stated inequality at every horizon for $j\le64$.
The finite-source head payment remains missing at growing scale.

## Verification

The [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/evidence/_index|shared exact evidence entry point]] checks all windows
through depth 22, with largest ratio $47/162$ at $(n,h)=(2,2)$.
Direct positive-source enumeration independently checks the endpoint
profiles through depth seven. Three larger exact head-plus-tail
certificates pass. None of these finite checks proves the stated
all-depth inequality or changes its open standing. The separate
[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/evidence/_index|source-payment evidence]]
checks the finite obligations used by L7794's analytic infinite-horizon
reduction. That theorem is restricted to $j\le64$.

## Roadmap

Bound the adjacent-height matching payment on sources $m\le j^3$
uniformly in depth for $j\ge65$, retaining all actual source slots and the
positive carry shift. The
[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/_index|source-payment sketch]]
keeps this remaining scale boundary explicit.
