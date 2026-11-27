---
name: theory/models_computation/sparse_transport/L5167_logarithmic_cost_transport
title: "L5167: logarithmic-cost original-record transport"
desc: "A finite log-square source moment pays logarithmic local corrections whenever each reset gives a constant record decrease."
tags: []
sources: []
id: L5167
statement: "Use the killed pushforward L, source a(j,v)=2^(-j)*v^(-2), and labelled positive transport of L5157. Each label starts with record R0=2^j*v, and actual Q steps leave its record unchanged. A reset z to p has delta_z-delta_p=(I-L)k and new record Rnew=2^(p_j)*p_v. Permit two rule types with fixed constants c,d>=0: A has a positive integer charge g>=||k||_1 and 9^g*Rnew^8<=8^g*Rold^8; B has Rnew<=(8/9)*Rold and ||k||_1<=c*ln(Rold)+d. Then every label makes finitely many resets. With J=sum a ln R0<=4ln2+2 and J2=sum a(1+ln R0)^2<=66, the total weighted correction is at most [8J+(c+d)J2]/ln(9/8). For w_N=sum_(t<N)L^t a and the resulting positive distributions f_t, sup_N||w_N-sum_(t<N)f_t||_2 is at most [16J+2(c+d)J2]/ln(9/8). All labels and unequal-time mergers are retained. This bounds signed correction cost, not the surviving positive occupation."
status: proved
tier: 0
lean: Collatz.L5167.claim
depends_on: [L5157, L5162, L5150, L5155]
created: 2026-10-26T21:30:00Z
updated: 2026-11-23T20:33:20Z
---

# L5167: logarithmic-cost original-record transport

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5167_logarithmic_cost_transport/_proof|_proof]]: Record telescoping, a finite log-square source moment and the full-vector occupation comparison.

***

This cost interface allows a literal macro whose length grows logarithmically
with the stored rank even when its fixed contraction cannot pay a charge
proportional to that length under L5162's eighth-power rule.
The local macro must still prove its own literal identity and logarithmic
cost bound. No such bound is inferred from contraction alone.

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. It uses the labelled
coboundary identity of
[[theory/models_computation/sparse_transport/L5157_record_charged_transport/_index|L5157]]
and a directly evaluated source moment; no numerical summability premise
or outside source theorem is consumed. The declaration named in the
`lean:` field, `Collatz.L5167.claim`, exists in the Lean corpus and passes
the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide); its proof uses the Lean proofs of L5157, L5150 and L5155. No `Fidelity.lean`
pins and no independent whole-statement fidelity audit of that declaration
are retained, so the tier stays as recorded (tier 0).

## Roadmap

The correction bound is proved. Producing admissible resets for all
original atoms and estimating their remaining occupation are still open
in the [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/_index|full proof sketch]].
