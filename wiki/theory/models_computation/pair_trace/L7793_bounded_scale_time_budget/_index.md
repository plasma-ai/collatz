---
name: theory/models_computation/pair_trace/L7793_bounded_scale_time_budget
desc: "The true six-weight mass and the explicit source price have finite total over time in every bounded scale sector, without a no-divergence premise."
tags: []
sources: []
id: L7793
statement: |
  Let alpha=log_3 6. For the positive shortcut Collatz windows with
  integers n>=1 and 0<=h<=n, write
  N_n(h)=sum_{m>=1}6^{o_n(m)-h}(1-T^n(m)/(j3^h/2^n))_+,
  j=ceil(log_2(3^h/2^n))>=1, fix an integer J>=1 and X=J2^J.
  Taking a supremum over an empty set of heights to be zero,
  sum_{n>=1} sup_{h:1<=j<=J} N_n(h)
  <= zeta(alpha) X^{alpha+1}(3X+2) < 3X^3(3X+2).
  For the explicit source price Ucal of L7792,
  sum_{N>=11} sup_{h:1<=j<=J} Ucal_{N,h}(j^3)
  <=144 zeta(alpha) X^{alpha+1}(12X+2) <432X^3(12X+2).
  In particular both sector suprema tend to zero with the horizon.
  Neither assertion assumes that every orbit is bounded.
status: proved
tier: 0
depends_on: [L7792]
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:59:05Z
---

# theory/models_computation/pair_trace/L7793_bounded_scale_time_budget

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7793_bounded_scale_time_budget/_proof|_proof]]: Proof of L7793, including the bridge to every horizon and the precise remaining scale boundary.

***

The [proof](_proof.md) separates a nonrepeating integer orbit from a
transient followed by a positive cycle. It uses the exact contraction of
a positive cycle and counts visits to a finite set of integer endpoints.
It consumes only the explicit price in
[[theory/models_computation/pair_trace/L7792_ordered_source_slot_price/_index|L7792]],
not L6000 or L529. The standing is author-recorded, tier 0.

## Verification

The proof is analytic. The
[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/evidence/_index|control checks]]
show that the expanding $3x-1$ cycle defeats this positive-map bound.
Finite positive-source checks supplement the argument but do not replace
the cycle/nonrepetition dichotomy.

## Roadmap

The bounded-sector time budget is closed. It gives eventual smallness,
without an effective last exceptional horizon. Its exponential dependence
on $J$ leaves the
[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/failures|growing-scale diagonal]] unpaid.
