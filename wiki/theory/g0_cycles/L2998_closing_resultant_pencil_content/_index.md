---
name: theory/g0_cycles/L2998_closing_resultant_pencil_content
desc: "Closing-preserving resultant pencils isolate closing primes, with an explicit ramified content bound."
tags: []
sources: []
id: L2998
statement: >-
  For P(T)=T^n-b in Z[T], n>=1, deg R<n, integer v with d=P(v)!=0 and s=R(v), the polynomial F(lambda)=Res(P,R+lambda(T-v)) has leading coefficient (-1)^n d and next coefficient (-1)^n n(d Q(0)-s v^(n-1)), where Q=(R-s)/(T-v). Its positive coefficient content C satisfies gcd(d,s)|C|d and rad C=rad gcd(d,s). For the two full closing orders of an odd word of length K and total A, at actual multiplier mu and forcing c, the joint content satisfies h|C_joint|gcd(D,g*cS), where D=2^A-mu^K, g=gcd(A,K) and h=gcd(D,cS). Hence C_joint=h if gcd(D,g)=1. A degree-n value gcd on 0,...,n lies between content and n! times content. These are exact divisibility statements, not height bounds.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T07:15:31Z
---

# theory/g0_cycles/L2998_closing_resultant_pencil_content

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2998_closing_resultant_pencil_content/_proof|_proof]]: Closing-preserving resultant pencils isolate closing primes, with an explicit ramified content bound.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
the exact statement in the frontmatter. The positive unit-cycle target remains open.

## How to verify

Read the proof and run:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/closing_norms/evidence/main.py
```

[[research/g0_cycles/cyclic_lag_minors/closing_norms/evidence/_index|The exact evidence declares its finite inputs and arithmetic]]. Finite controls test the construction; they do not prove the
uniform source-selection gap.

## Roadmap

The stated interface has no open mathematical obligation at author standing.
[[research/g0_cycles/cyclic_lag_minors/closing_norms/_index|The whole-cycle sketch separates this interface from its missing uniform supplier]].
