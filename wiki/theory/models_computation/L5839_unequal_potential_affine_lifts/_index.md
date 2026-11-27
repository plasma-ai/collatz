---
name: theory/models_computation/L5839_unequal_potential_affine_lifts
desc: "Guard-preserving lifts of finite captures and a fixed-suffix cutoff."
tags: []
sources: []
id: L5839
statement: |
  If literal forward words F,G of counts (a,b),(c,d) satisfy
  F(n0)=G(m0) for 0<=m0<n0, set M=2^b3^max(c-a,0), J=2^d3^max(a-c,0).
  For every t>=0 the same words are guarded at n0+Mt and m0+Jt and meet.
  If J<=M they are captures for all t. In particular the owner-61 certificate
  lifts to n=393213+2^125*t and m=61+8*3^69*t for all t>=0.
  For F=opooouoopoouuuoooupuouoooppooooooooouopoououooopopooopoppoopupooooupuupuoopoop and H=UV, HF(Y)=alpha(Y+3)-3+kappa
  with alpha=3^59/2^107 and kappa=(2^113-4*3^70)/2^107>0.
  This fixed suffix cannot pay q8^r-3 at Y=q9^r-3 for any q>0,r>=80.
  For q=12 its only paying positive packet exponent is r=5.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T19:45:13Z
updated: 2026-10-27T19:45:13Z
---

# theory/models_computation/L5839_unequal_potential_affine_lifts

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5839_unequal_potential_affine_lifts/_proof|_proof]]: Guard-preserving lifts of finite captures and a fixed-suffix cutoff; exact argument and limitations.

[[theory/models_computation/L5839_unequal_potential_affine_lifts/evidence/_index|evidence/]]: Exact finite checks with explicit scope and optimization-safe failures.

***

Conventions: S has literal branches o(x)=(3x+1)/2 on odd x,
u(x)=3x/4 on x=0 mod4, and p(x)=(x-2)/4 on x=2 mod4.
Words act left to right. Its inverses are P(y)=4y+2, U(y)=4y/3
on 3|y, and V(y)=(2y-1)/3 on y=2 mod3. Every claimed capture
uses a nonnegative integer endpoint below one unchanged positive original.
Formal shadows certify only the guards explicitly transferred from them.

## Statement and scope

If literal forward words F,G of counts (a,b),(c,d) satisfy
F(n0)=G(m0) for 0<=m0<n0, set M=2^b3^max(c-a,0), J=2^d3^max(a-c,0).
For every t>=0 the same words are guarded at n0+Mt and m0+Jt and meet.
If J<=M they are captures for all t. In particular the owner-61 certificate
lifts to n=393213+2^125*t and m=61+8*3^69*t for all t>=0.
For F=opooouoopoouuuoooupuouoooppooooooooouopoououooopopooopoppoopupooooupuupuoopoop and H=UV, HF(Y)=alpha(Y+3)-3+kappa
with alpha=3^59/2^107 and kappa=(2^113-4*3^70)/2^107>0.
This fixed suffix cannot pay q8^r-3 at Y=q9^r-3 for any q>0,r>=80.
For q=12 its only paying positive packet exponent is r=5.

The [[research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/_index|exact-cofactor argument]] explains how this result enters original-preserving capture and which outer links remain open.

## Standing and verification

Author-recorded proof, tier 0; no independent or formal verification is claimed.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L5839_unequal_potential_affine_lifts/evidence/main.py
```

## Roadmap

The local assertion is proved. Universal selection and outer termination remain open.
