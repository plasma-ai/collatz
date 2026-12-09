---
name: theory/g0_cycles/L2495_anchored_stabilized_norm_consumer
desc: >-
  L2495: a finite stabilized norm gcd retains every true closure prime power and has a nonzero anchor.
tags: []
sources: []
id: L2495
statement: >-
  For a positive cyclic word of length K>=2 and sum E with
  D=2^E-3^K>0, rotate at a minimum of KS_i-Ei. With T, epsilon as in
  L2494 put f_i=2^(S_i-T_i), P_h(X)=sum_i h_i*2^T_i*X^(K-1-i),
  g=gcd(D,P_f(3)), and h_0=sigma(f), h_(t+1)=sigma(2h_t).
  Let core remove all factors two and three from the absolute value,
  with core(0)=0.
  The gcd C_stab of core Res(X^(K+1)-3*2^E,P_f) and
  core Res(X^K-2^E,P_(h_t)) over all distinct states before first
  repetition is positive and divisible by g. Thus an ordinary integer
  source forces D to divide C_stab. Every finite-prefix gcd is a
  positive multiple of C_stab and also of g.
status: proved
tier: 0
depends_on: [L2494]
created: 2026-10-27T15:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2495_anchored_stabilized_norm_consumer

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2495_anchored_stabilized_norm_consumer/_proof|_proof]]: Argument and scope for L2495.

***

The [proof](_proof.md) gives the argument.

**Dependency role.** [[theory/g0_cycles/L2494_balanced_closure_stabilization/_index|L2494]] supplies the terminating
reduction, integer odometers and finite stabilized orbit. The anchor
allows zero neutral norms at noncoprime counts. A strict positive
prefix bound already excludes the supplied source; waiting for the
whole orbit is unnecessary once such a bound is found.

**Standing.** Author-recorded, tier 0; no independent review is claimed.

The [[research/g0_cycles/shared_integer_values/balanced_returns/evidence/_index|exact evidence contract]] describes the
retained witnesses and finite checks. Computation does not prove
an unstated uniform supplier.

## Roadmap

The stated stabilized-norm gcd consumer is closed at author standing (tier 0; no independent review or Lean formalization). Proving the strict stabilized-norm bound on primitive minimum-three unit sources in [[theory/g0_cycles/L2500_strict_stabilized_norm_supplier/_index|the open supplier L2500]] remains open.
