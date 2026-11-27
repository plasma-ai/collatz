---
name: theory/g0_cycles/L2507_opposite_anchor_consumer
desc: >-
  L2507: the lower-degree anchor is nonzero and keeps every true closure prime power in paired certificates.
tags: []
sources: []
id: L2507
statement: >-
  Let K>=2, E>=1, Q=2^E and D=Q-3^K>0. Put T_i=ceil(Ei/K),
  epsilon_i=T_(i+1)-T_i, (Mx)_i=2^epsilon_i*x_(i+1)-3*x_i,
  and P_a(X)=sum_i a_i*2^T_i*X^(K-1-i). For nonzero integral f>=0,
  let g=gcd(D,P_f(3)), h_t=sigma(2^t*f), F_0=X^K-Q,
  F_+=X^(K+1)-3Q and F_-=3X^(K-1)-Q. Let core remove factors
  2 and 3 from the absolute resultant, with core(0)=0; write
  B(a)=core Res(F_0,P_a), A_+(a)=core Res(F_+,P_a), A_-(a)=core Res(F_-,P_a).
  Both A_+(a) and A_-(a) are positive for every nonzero integral a>=0.
  For a=f or h_t, all three cores are divisible by g. Hence C_2,
  C_pm and C_pm0 defined on the card are positive multiples of g.
  If M^(-1)f is integral, any of these certificates is at least D.
status: proved
tier: 0
lean: Collatz.L2507.claim
depends_on: [L2494]
created: 2026-10-27T17:23:50Z
updated: 2026-11-23T20:33:20Z
---

# theory/g0_cycles/L2507_opposite_anchor_consumer

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2507_opposite_anchor_consumer/_proof|_proof]]: Argument and exact scope for L2507.

***

The certificates are

```text
C_2=gcd(A_+(f),B(h_0),A_+(h_0),B(h_1),A_+(h_1)),
C_pm=gcd(A_+(f),A_-(f)),
C_pm0=gcd(C_pm,B(h_0),A_+(h_0),A_-(h_0)).
```

The [proof](_proof.md) uses exact resultant identities, including full
prime powers. It extends the one-anchor consumer by keeping an anchor
of degree K-1 as well as degree K+1. No strict upper bound is claimed.
The dependence on
[[theory/g0_cycles/L2494_balanced_closure_stabilization/_index|L2494]]
is its integral odometer and exact closed quotient, not an assumption
that a stable vector is itself a literal unit source.


**Standing.** Author-recorded, tier 0; no independent verification is claimed. The
declaration named in the `lean:` field, `Collatz.L2507.claim`, exists in the
Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound;
no sorry, no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the tier
stays as recorded. The Lean proof uses the integral odometer and exact closed
quotient of [[theory/g0_cycles/L2494_balanced_closure_stabilization/_index|L2494]].

## How to verify

The [[research/g0_cycles/shared_integer_values/paired_anchors/evidence/_index|exact evidence contract]] supplies the retained witnesses, full command and finite scope. Computation does not prove an unstated uniform bound.

## Roadmap

No mathematical gap remains in this stated result. The [[research/g0_cycles/shared_integer_values/paired_anchors/_index|whole-target sketch]] retains its open strict supplier.
