---
name: theory/models_computation/pair_trace/L9183_changing_center_resonance
desc: "Exact changing-center arithmetic and counterexamples to history deletion."
tags: []
sources: []
id: L9183
statement: |
  For two nonempty shortcut words w=(a,b,q), v=(a_prime,b_prime,q_prime),
  put D=q-a, D_prime=q_prime-a_prime and Delta=D_prime*b-D*b_prime.
  If an actual positive integer x follows w repeated integer r>=1 times to z, then
  h=(D*x-b)/q^r is an integer and D*(D_prime*z-b_prime)=D_prime*a^r*h+Delta.
  If h and Delta are nonzero with different 2-adic valuations, the new
  valuation is min(v2(h),v2(Delta)). Repetition of a nonzero fixed-point
  numerator has q^r<=abs(D*x-b)<=abs(D)*x+abs(b).
  Nevertheless E=10 sends 2^(h+2)-7 to 3*2^h-5<x for h>=3 while
  the W=110 fuel v2(x+5) rises from 1 to h. A single left source and time
  do not specify an arbitrary singleton pair: the guarded six-step paths
  from 19,56,18 in [1,64] all end at 26 but have different affine histories.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:30:52Z
---

# theory/models_computation/pair_trace/L9183_changing_center_resonance

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L9183_changing_center_resonance/_proof|_proof]]: Complete argument and precise scope for L9183.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent review or formal verification is claimed.

## Verification

Read the proof with its exact scope. The [[research/spine_potential/reachable_pair_potential/trace_laws/evidence/_index|shared evidence retains the complete reproduction command and witnesses]]. Finite diagnostics do not supply an asymptotic estimate.

## Roadmap

The stated result is closed at author standing. The [[research/spine_potential/reachable_pair_potential/trace_laws/_index|positive-law construction retains the open reachable weighted-excursion estimate]]. L529 remains open.
