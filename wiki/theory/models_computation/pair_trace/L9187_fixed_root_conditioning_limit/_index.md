---
name: theory/models_computation/pair_trace/L9187_fixed_root_conditioning_limit
desc: "Fixed-root offsets and original-source Fourier laws cannot be replaced by unconditional mixing."
tags: []
sources: []
id: L9187
statement: |
  For a complete affine Collatz path A*y+B=Q*e with at least j odd
  steps, B/Q equals e modulo 3^j, so conditioning on e makes that offset
  law a point mass. For a finite or summable family of first hits of a
  positive root e containing one original source n, normalize squared
  clocks to probabilities p_y. If L_t(n) is its completion, then
  p_y<=L_t(n)^2/y^2 and for integer q>=2,
  abs(1-sum_y p_y*exp(2*pi*i*y/q))
  <=L_t(n)^2*(2*pi*(1+log(q))+2)/q.
  Changing only the clock exponent to p<2 omits the unbounded correction
  c^(2-p); actual all-odd sources 2^k-1 have c=(3/2)^k.
  These statements do not refute a source-conditioned absolute bound.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:30:52Z
---

# theory/models_computation/pair_trace/L9187_fixed_root_conditioning_limit

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L9187_fixed_root_conditioning_limit/_proof|_proof]]: Complete argument and precise scope for L9187.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent review or formal verification is claimed.

## Verification

Read the proof with its exact scope. The [[research/spine_potential/reachable_pair_potential/trace_laws/evidence/_index|shared evidence retains the complete reproduction command and witnesses]]. Finite diagnostics do not supply an asymptotic estimate.

## Roadmap

The stated result is closed at author standing. The [[research/spine_potential/reachable_pair_potential/trace_laws/_index|positive-law construction retains the open reachable weighted-excursion estimate]]. L529 remains open.
