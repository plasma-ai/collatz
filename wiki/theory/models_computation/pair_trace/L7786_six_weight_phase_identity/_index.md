---
name: theory/models_computation/pair_trace/L7786_six_weight_phase_identity
desc: "An exact Bernoulli expansion retains the ordered phase and positive lift of every six-weight Collatz source fibre."
tags: []
sources: []
id: L7786
statement: |
  For the positive shortcut map T, let o_n(m) be the odd-input count and
  K_n(R)=sum_{m>=1}6^{o_n(m)}(R-T^n(m))_+ for R>=0. For every length-n
  parity word w let r_w+q_w Z_{>=0} be its positive endpoint progression,
  q_w=3^{o_w}, 1<=r_w<=q_w. Put B_2(t)={t}^2-{t}+1/6,
  A_n=sum_w6^{o_w}(1/2-r_w/q_w), and
  Q_n(R)=(1/2)sum_w6^{o_w}q_w[B_2(r_w/q_w)-B_2((R-r_w)/q_w)].
  Then K_n(R)=(3^n/2)R^2+R A_n+Q_n(R) for every n>=0 and R>=0.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:29:02Z
updated: 2026-10-28T04:29:02Z
---

# theory/models_computation/pair_trace/L7786_six_weight_phase_identity

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7786_six_weight_phase_identity/_proof|_proof]]: Proof of L7786: An exact Bernoulli expansion retains the ordered phase and positive lift of every six-weight Collatz source fibre.

***

The [proof](_proof.md) is a finite progression identity, including the
positive representative of the zero residue and cuts before the first
endpoint. Author-recorded, tier 0; no independent review is asserted.
The [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/phase_formula|phase argument]]
derives the exact parity and first-moment updates. The signed error
still needs a bound to prove
[[theory/models_computation/pair_trace/L7789_six_weight_window/_index|S6]].

## Verification

Run the [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/evidence/_index|shared exact evidence entry point]]. It checks every
small-modulus progression cut in its declared domain, the phase formula
on every S6 window through depth nine, and ordinary-source reconstruction
through depth seven. The all-depth warrant is the algebraic proof.

## Roadmap

The identity is closed. The sufficient signed initial-window inequality
remains open in the research argument.
