---
name: theory/models_computation/pair_trace/L9184_squared_clock_affine_law
desc: "The exact squared-clock law and its adjacent-digit entropy obstruction."
tags: []
sources: []
id: L9184
statement: |
  For the odd Collatz map, let nu_k modulo q=3^k be the chronological
  affine-offset law with independent exponents P(a)=3/4^a, a>=1.
  Then for every positive odd endpoint x, the sum of squared clocks over
  its complete k-step positive odd inverse words is q*nu_k(x mod q).
  These laws are projectively consistent. With h=(4/3)log(4)-log(3), and
  d_k=sum_r abs(nu_k(r)-nu_(k-1)(r mod 3^(k-1))/3),
  limsup d_k >= (log(3)-h)/2 > 0. Thus this precise adjacent-digit
  oscillation cannot vanish. This does not assert absence of primitive
  Fourier decay or failure of a positive weighted trace estimate.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:30:52Z
---

# theory/models_computation/pair_trace/L9184_squared_clock_affine_law

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L9184_squared_clock_affine_law/_proof|_proof]]: Complete argument and precise scope for L9184.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent review or formal verification is claimed.

## Verification

Read the proof with its exact scope. The [[research/spine_potential/reachable_pair_potential/trace_laws/evidence/_index|shared evidence retains the complete reproduction command and witnesses]]. Finite diagnostics do not supply an asymptotic estimate.

## Roadmap

The stated result is closed at author standing. The [[research/spine_potential/reachable_pair_potential/trace_laws/_index|positive-law construction retains the open reachable weighted-excursion estimate]]. L529 remains open.
