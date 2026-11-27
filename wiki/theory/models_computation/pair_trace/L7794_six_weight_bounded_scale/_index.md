---
name: theory/models_computation/pair_trace/L7794_six_weight_bounded_scale
desc: "Exact original-source certificates and a cycle contraction prove the six-weight half budget for every horizon through scale 64."
tags: []
sources: []
id: L7794
statement: |
  For the positive shortcut Collatz map let o_n(m) count odd inputs and
  K_n(R)=sum_{m>=1}6^{o_n(m)}(R-T^n(m))_+.
  For every n>=1 and 0<=h<=n with U=3^h/2^n>1 and
  1<=j=ceil(log_2 U)<=64, set R=jU. Then K_n(R)<R6^h/2.
  Furthermore, the explicit source price Ucal of L7792 satisfies
  Ucal_{N,h}(j^3)+(5/16)j^{-1/5}<1/2
  for every child horizon N>=11 and 1<=j<=32.
  These all-horizon conclusions use exact finite computations on the
  fixed ordinary sources 1,...,32768 and an analytic infinite-horizon
  contraction; they assume neither L6000 nor L529.
status: proved
tier: 0
depends_on: [L7787, L7792]
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:52:04Z
---

# theory/models_computation/pair_trace/L7794_six_weight_bounded_scale

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7794_six_weight_bounded_scale/_proof|_proof]]: Proof of L7794, including the bridge to every horizon and the precise remaining scale boundary.

***

The [proof](_proof.md) combines a declared finite computation with an
eight-step contraction for all later horizons. It uses
[[theory/models_computation/pair_trace/L7792_ordered_source_slot_price/_index|the explicit source-slot majorant]]
and
[[theory/models_computation/pair_trace/L7787_six_weight_source_tail/_index|the analytic tail on every untested source]].
The standing is author-recorded, tier 0; neither the numerical reduction
nor the checker has independent verification.

## Verification

Run the
[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/evidence/_index|shared exact evidence entry point]].
It recomputes the trajectories of precisely $1,\ldots,32768$, their cycle
entrance times and coefficient maxima, all 3539 finite price windows,
eight infinite-tail bases, and the rational band payment. No cached
success or assumed convergence of a source outside that finite set is
used. The proof states how this finite evidence reaches every horizon.

## Roadmap

This declared sector is closed. The full
[[theory/models_computation/pair_trace/L7789_six_weight_window/_index|six-weight window conjecture]]
remains open at $j\ge65$, and the stronger source-price and matching
budgets remain open at $j\ge33$. The
[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/_index|ordered source-payment sketch]]
retains these boundaries.
