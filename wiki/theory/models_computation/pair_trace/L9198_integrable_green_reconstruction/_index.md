---
name: theory/models_computation/pair_trace/L9198_integrable_green_reconstruction
desc: "Every integrable nonnegative inverse-clock superaccount is exactly the Green account of its defect."
tags: []
sources: []
id: L9198
statement: |
  For S(y)=(3y+1)/2^v2(3y+1) on positive odd integers, put
  c_n(y)=3^n/2^A_n(y), L_n(y)=S^n(y)/c_n(y),
  (PV)(x)=sum_(z:Sz=x)c_1(z)^2 V(z), and
  T_2(y)=sum_(n>=0)L_n(y)^(-2). If V>=0, PV<=V and
  sum_x V(x)/x^2<infinity, then, for f=V-PV,
  V=sum_(n>=0)P^n f and sum_x V(x)/x^2=sum_y f(y)T_2(y).
  A zero f contributes zero to the latter nonnegative sum.
  Conversely, for every f>=0 with sum_y f(y)T_2(y)<infinity,
  its Green account is pointwise finite and is the unique nonnegative
  integrable account with defect f. All sums are over positive odd integers.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T05:10:30Z
---

# theory/models_computation/pair_trace/L9198_integrable_green_reconstruction

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L9198_integrable_green_reconstruction/_proof|_proof]]: Positive carry eliminates every integrable inverse-harmonic remainder and gives exact Green reconstruction.

***

The [complete proof](_proof.md) is author-recorded at tier 0. The
identity distinguishes the resulting defect from the original birth
reward of a history allocation. It does not prohibit choosing an
affordable defect by such an allocation.

The [[research/spine_potential/reachable_pair_potential/source_banks/green_accounts|Green-account construction keeps that distinction and the unpaid original-source estimate]].
The result supplies an exact cost identity for the
[[theory/models_computation/pair_trace/L9195_integrable_adjoint_certificate/_index|integrable-adjoint consumer of L9195]];
that consumer is context, not an input to this proof.

## Verification

The argument uses nonnegative series and the exact positive-carry loss.
It has no computational dependency. The
[[research/spine_potential/reachable_pair_potential/source_banks/evidence/_index|shared evidence checks the separately stated finite witnesses and controls]].
No independent verification or proof of L529 is claimed.

## Roadmap

The reconstruction theorem is proved at author standing. Constructing an
account with finite cost and sufficient positivity remains open.
