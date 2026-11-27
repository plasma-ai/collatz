---
name: theory/g2_divergence/L4680_original_center_transport
title: Exact original-center transport and the joint height identity
desc: Actual parity words retain the full ternary cancellation, binary contact quotient and whole-word sign surplus.
tags: []
sources: []
id: L4680
statement: |
  Let x_t=T^t(n)=(3^k*n+A)/2^t for an ordinary positive integer n,
  and let xi=-u/v be primitive, u,v>0, v odd, with x_t=xi modulo 2^K,
  K>=1. Put c=min(k,v3(x_t*v+u)). Its primitive original pullback is
  zeta=-U/V with U=(2^t*u+A*v)/3^c and V=3^(k-c)*v.
  The positive integer h=(x_t*v+u)/(2^K*3^c) satisfies n*V+U=2^(t+K)*h.
  Write beta_s=A_s/3^O_n(s), rho=P_n(t)*(beta_(t+K)-beta_t),
  C=(1+beta_(t+K))/(n+beta_(t+K)), and M=2^(t+K).
  All images of zeta through cut t+K are negative exactly when u>rho*v.
  Under that guard, U+V=C*M*h+(n-1)*2^t*(u-rho*v)/(3^c*(n+beta_(t+K))).
  In particular U+V<2*C*M forces h=1. For each c in 0,...,k, among
  h=1 centers the largest positive odd v<2^K*3^c/(x_t+rho), excluding
  multiples of three when c>0, minimizes both local and original height.
  Searching these c therefore decides the least local height under the
  strict original-height budget, or proves that no such center exists.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:43:51Z
---

# Exact original-center transport and the joint height identity

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4680_original_center_transport/_proof|_proof]]: Actual parity words retain the full ternary cancellation, binary contact quotient and whole-word sign surplus.

[[theory/g2_divergence/L4680_original_center_transport/evidence/_index|evidence/]]: Re-runnable exact checks for primitive center transport, whole-word signs, finite banks and predecessor floors.

***

The statement and [proof](_proof.md) are author-recorded, tier 0.
No independent verification or resolution of L528 is asserted.



**Area frame.** [[theory/g2_divergence/_index|The divergence chapter fixes ordinary positive originals and their complete futures]].

## How to verify

Read the proof, including its hypotheses and limitations. The
[[theory/g2_divergence/L4680_original_center_transport/evidence/_index|shared exact original-center evidence]]
checks finite instances, primitive factors, whole-word guards and native controls.
It does not evaluate any hypothetical divergent orbit.

## Roadmap

The stated result is complete at author standing.
[[research/g2_original_source_carry/center_accounting|The coupled original-source continuation charge remains open]].
