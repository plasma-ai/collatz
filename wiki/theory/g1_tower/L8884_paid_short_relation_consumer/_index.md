---
name: theory/g1_tower/L8884_paid_short_relation_consumer
title: "Paid short relations exclude negative integer banks"
desc: "A finite positive-sign guard converts a cofinal integer contact relation with a paid nonzero constant into an original-bank contradiction."
tags: []
sources: []
id: L8884
statement: |
  Let f=sum f_i x^i have nonnegative integer coefficients, f_0=1,
  q=2/3, and F_L=sum_(i<=L) f_i q^i=2^{o(L)}.
  Let log2(3)<rho<2, 0<theta<2-rho, and
  0<sigma<min(theta log2(3/2),rho-log2(3)).
  If for unbounded integers L there are A in Z[x], deg A<=L,
  A_0>0, A_1=...=A_floor(theta L)=0,
  max |A_i|<=2^{sigma L}, and [Af]_n=0 for L<n<=floor(rho L),
  then the dyadic value f(2/3) is not a negative ordinary integer.
  For any finite such contact pair B=[Af]_(<=L), the sufficient guard
  E=sum_(i>=1)|A_i|q^i/A_0<1 implies A(q),B(q)>0 and bounds the
  full unprimitive coefficient cost by A_0(1+E)3^L(1+F_L).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:39:35Z
updated: 2026-10-28T02:52:42Z
---

# Paid short relations exclude negative integer banks

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8884_paid_short_relation_consumer/_proof|_proof]]: A finite positive-sign guard converts a cofinal integer contact relation with a paid nonzero constant into an original-bank contradiction.

***

Every coefficient of $A$ and $B$ is paid. The conclusion does not
identify the dyadic value with a finite real value, and no specialized
image gcd or oddness of $A_0$ is needed. The hypothesis is a cofinal
construction, not merely a dimension count.

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean proof is claimed. The [proof](_proof.md) contains the full argument.

The [[research/spine_potential/g1_tower_kill_l527/branching_specialization/_index|branching specialization sketch]] explains the
role of this statement and the gaps separating it from L527. The
[[research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/_index|portable evidence]] replays finite tests;
it does not prove an infinite assertion.

## How to verify

Read the argument and its stated scope. From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/main.py
```

## Roadmap

The stated proposition has no remaining proof gap at its recorded
standing. Its limitations and the remaining whole-target obligations are
explicit in the linked research sketch.
