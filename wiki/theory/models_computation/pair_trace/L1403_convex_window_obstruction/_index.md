---
name: theory/models_computation/pair_trace/L1403_convex_window_obstruction
desc: "No fixed convex waiting penalty gives bounded upper drift for the adjacent discrepancy maximum over the current bit-length window."
tags: []
sources: []
id: L1403
statement: |
  For the shortcut 3x+1 map, let d_t=A_t(n)-A_t(n+1) at a positive
  integer adjacent start, h_t=bit_length(min(T^t(n),T^t(n+1))), and
  V_t=max_(0<=j<=h_t)(d_(t+j)^2-psi(j)). For every finite function
  psi:N_0->[0,infinity) with psi(0)=0 and nondecreasing increments,
  there is no finite C such that V_(t+1)-V_t<=C for all n>=1 and
  t>=0. Each such V is nevertheless finite and satisfies V_t>=d_t^2.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T19:10:00Z
updated: 2026-10-24T19:19:06Z
---

# theory/models_computation/pair_trace/L1403_convex_window_obstruction

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L1403_convex_window_obstruction/_proof|_proof]]: An explicit post-horizon record defeats bounded convex slopes; shifting a maximizing future point defeats unbounded slopes.

[[theory/models_computation/pair_trace/L1403_convex_window_obstruction/evidence/_index|evidence/]]: Exact finite modular and window certificates for L1403.

***

## Statement and standing

T(x)=x/2 for even x and (3x+1)/2 for odd x; A_t counts odd entries
before time t. For positive x, bit_length(x)=floor(log_2 x)+1. The
same fixed function psi is used at every time and every start. It need
not be a polynomial. Its nonnegative, nondecreasing increments either
are bounded or tend to infinity; [the proof](_proof.md) handles both.

Author-recorded proof, tier 0. [The finite evidence](evidence/_index.md)
recomputes the negative periods, modular certificate and four positive
members of the infinite record family. It does not independently verify
the limiting argument or establish a result about a divergent orbit.

This finite maximum was proposed as a concrete supplier in the
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/endpoint_payments|endpoint-payment route]].
The j=0 term proves coercivity, and every window is finite. Thus the
missing upper drift would have sufficed in the least-bad-pair argument.
Its failure identifies a terminal-record cost for bounded penalty slope
and a window-shift cost for unbounded slope.

The result does not cover larger or adaptive windows, penalties depending
on endpoints or time, or an original-annulus amortized comparison.

## Roadmap

The stated family is excluded. A wider finite-window construction needs
an arithmetic certificate paying for newly exposed records while keeping
the same original starts; the linked research page states this open input.
