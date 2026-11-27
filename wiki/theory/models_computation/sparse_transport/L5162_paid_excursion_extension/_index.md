---
name: theory/models_computation/sparse_transport/L5162_paid_excursion_extension
title: "L5162: full excursions with an eighth-power record budget"
desc: "The exact excursion formula extends below s=d, and the larger domain 4s>=3d pays its full correction against original source records."
tags: []
sources: []
id: L5162
statement: "Use the core D, quotient Q and killed pushforward L of L5150, and H(j,v)=2^j*v-1. For x in D put t=H(x)+1, d=v3(t-2)>=1, u=(t-2)/3^d, s=v3(2+4^d*u)>=0, P=(s+1,(1+2^(2d-1)*u)/3^s) and rho=2^(2d+s)/3^(d+s). Then Q^d(P)=x, and H(P)+1=rho*t+2*(2/3)^s*(1-(4/3)^d)<rho*t. If s>=1, P is core and the correction k=-sum_(i<d)L^i delta_P has norm d. The map x to P is injective with the reconstruction in the proof, and every prescribed d,s>=1 occurs for infinitely many sources (r,1). If 2^(13d+8s)<=3^(6d+8s), in particular if 4s>=3d, then 9^d*(H(P)+1)^8<8^d*t^8. More generally, keep every original label and weight, follow actual killed Q between resets z to p satisfying delta_z-delta_p=(I-L)k, assign a positive integer charge g with ||k||_1<=g, and admit a reset only when 9^g*R_new^8<=8^g*R_old^8 for R_new=H(p)+1. This transport has total weighted correction at most 8J(a)/log(9/8) and uniform occupation error at most 16J(a)/log(9/8), where J(a)=sum_x a(x)log(H(x)+1)<=4log(2)+2 for a(j,v)=2^(-j)*v^(-2). Each record starts at the original H(x)+1 and does not increase between resets. Multiplying L5157 charges by eight permits the old rules and this family in one transport."
status: proved
tier: 0
lean: Collatz.L5162.claim
depends_on: [L5150, L5155, L5156, L5157]
created: 2026-10-26T19:30:00Z
updated: 2026-11-23T20:33:20Z
---

# L5162: full excursions with an eighth-power record budget

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5162_paid_excursion_extension/_proof|_proof]]: The exact excursion formula extends below s=d, and the larger domain 4s>=3d pays its full correction against original source records.

***

This extends the sufficient domain of
[[theory/models_computation/sparse_transport/L5156_excursion_head_family/_index|L5156's excursion formula]]
without changing that claim's s>=d hypothesis. It also replaces the charge
scale explicitly: the original source record is tested to its eighth power.
The bounded occupation comparison uses the labelled coboundary interface of
[[theory/models_computation/sparse_transport/L5157_record_charged_transport/_index|L5157]].

For example x=(2,1175) has (d,s)=(4,3), P=(4,275), and heights
4699 and 4399. It passes the new guard but fails the old charge-d guard.
The sparse source (919,1) has the same d,s. Neither example was in the
old s>=d domain. The entire qualitative domain rho<1 is larger still
and is not paid by this charge rule.

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. The declaration named in
the `lean:` field, `Collatz.L5162.claim`, exists in the Lean corpus and passes
the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and the tier stays as
recorded. The Lean proof uses L5150, L5155, L5156 and L5157. The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/inverse/_index|exact finite checks]]
state their inputs, command and limitations; they do not replace the proof.

## Roadmap

The stated result is proved. The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/inverse_constructor|production sketch]]
still lacks a universal smaller-record producer and a positive residual
occupation estimate.
