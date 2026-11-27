---
name: theory/models_computation/L5835_nested_cofactor_precision
desc: "Exact cofactor precision and arbitrary second runs."
tags: []
sources: []
id: L5835
statement: |
  For h>=1 put A_h=(9^(2^h)-1)/2^(h+3) and Z_h=3^(h+2)A_h-1.
  A_(h+1)=A_h+2^(h+2)A_h^2; the odd 2-adic limit L satisfies v2(L-A_h)=h+2.
  If g>h, g-h is even and v2(g-h)!=h, then v2(Z_g-Z_h)=2+min(h,v2(g-h)).
  In particular h -> Z_h has no continuous 2-adic extension at any positive integer h.
  For odd positive u define A_h(u)=(9^(2^h*u)-1)/2^(h+3).
  This is an isometry on odd residues, so for every h,k>=1 there are arbitrarily
  large odd u whose packet exponent r=2^h*u-1 has post-packet word op o^(h+2) u o^k
  with the second odd run of exactly length k. For even h there is a unique even
  eta in Z_2 satisfying 3^(eta+3)L=-1. If k=v2(h-eta)!=h, the next odd-run
  length at u=1 is min(k,h); the equality case is not asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T19:45:13Z
updated: 2026-10-27T19:45:13Z
---

# theory/models_computation/L5835_nested_cofactor_precision

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5835_nested_cofactor_precision/_proof|_proof]]: Exact cofactor precision and arbitrary second runs; exact argument and limitations.

[[theory/models_computation/L5835_nested_cofactor_precision/evidence/_index|evidence/]]: Exact finite checks with explicit scope and optimization-safe failures.

***

Conventions: S has literal branches o(x)=(3x+1)/2 on odd x,
u(x)=3x/4 on x=0 mod4, and p(x)=(x-2)/4 on x=2 mod4.
Words act left to right. Its inverses are P(y)=4y+2, U(y)=4y/3
on 3|y, and V(y)=(2y-1)/3 on y=2 mod3. Every claimed capture
uses a nonnegative integer endpoint below one unchanged positive original.
Formal shadows certify only the guards explicitly transferred from them.

## Statement and scope

For h>=1 put A_h=(9^(2^h)-1)/2^(h+3) and Z_h=3^(h+2)A_h-1.
A_(h+1)=A_h+2^(h+2)A_h^2; the odd 2-adic limit L satisfies v2(L-A_h)=h+2.
If g>h, g-h is even and v2(g-h)!=h, then v2(Z_g-Z_h)=2+min(h,v2(g-h)).
In particular h -> Z_h has no continuous 2-adic extension at any positive integer h.
For odd positive u define A_h(u)=(9^(2^h*u)-1)/2^(h+3).
This is an isometry on odd residues, so for every h,k>=1 there are arbitrarily
large odd u whose packet exponent r=2^h*u-1 has post-packet word op o^(h+2) u o^k
with the second odd run of exactly length k. For even h there is a unique even
eta in Z_2 satisfying 3^(eta+3)L=-1. If k=v2(h-eta)!=h, the next odd-run
length at u=1 is min(k,h); the equality case is not asserted.

The [[research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/_index|exact-cofactor argument]] explains how this result enters original-preserving capture and which outer links remain open.

## Standing and verification

Author-recorded proof, tier 0; no independent or formal verification is claimed.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L5835_nested_cofactor_precision/evidence/main.py
```

## Roadmap

The local assertion is proved. Universal selection and outer termination remain open.
