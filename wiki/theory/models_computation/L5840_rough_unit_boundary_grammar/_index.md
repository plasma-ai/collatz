---
name: theory/models_computation/L5840_rough_unit_boundary_grammar
desc: "Exact rough-unit boundary productions and retained excursion offsets."
tags: []
sources: []
id: L5840
statement: |
  Write x+3=w2^L3^K with gcd(w,6)=1 and x>=0, and put W=2L+3K.
  The guarded inverse word (UV)^floor(K/2) gives M_w(L,K)=w2^(L+3floor(K/2))3^(K mod2)-3,
  which is strictly increasing with W at fixed w. Forward ou packets reduce L by 3
  and increase K by 2. At positive boundary inputs L in {0,1,2}, the four exact
  productions in the statement below give a total faithful boundary map.
  Its direct equal-unit transitions have inputs exactly 1,3,6,9,18.
  For any word f of counts (a,b), define D_f by f(x)+3=(3^a(x+3)+D_f)/2^b.
  A same-unit return of unit w requires w|D_f; D_f=0 exactly for pure ou packet words.
  For raw rows g,h and any intervening packet length t>=0,
  D_(g(ou)^t h)=3^(a_h+2t)D_g+D_h2^(b_g+3t).
  No global return existence or termination of boundary iteration is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T19:45:13Z
updated: 2026-10-27T19:45:13Z
---

# theory/models_computation/L5840_rough_unit_boundary_grammar

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5840_rough_unit_boundary_grammar/_proof|_proof]]: Exact rough-unit boundary productions and retained excursion offsets; exact argument and limitations.

[[theory/models_computation/L5840_rough_unit_boundary_grammar/evidence/_index|evidence/]]: Exact finite checks with explicit scope and optimization-safe failures.

***

Conventions: S has literal branches o(x)=(3x+1)/2 on odd x,
u(x)=3x/4 on x=0 mod4, and p(x)=(x-2)/4 on x=2 mod4.
Words act left to right. Its inverses are P(y)=4y+2, U(y)=4y/3
on 3|y, and V(y)=(2y-1)/3 on y=2 mod3. Every claimed capture
uses a nonnegative integer endpoint below one unchanged positive original.
Formal shadows certify only the guards explicitly transferred from them.

## Statement and scope

Write x+3=w2^L3^K with gcd(w,6)=1 and x>=0, and put W=2L+3K.
The guarded inverse word (UV)^floor(K/2) gives M_w(L,K)=w2^(L+3floor(K/2))3^(K mod2)-3,
which is strictly increasing with W at fixed w. Forward ou packets reduce L by 3
and increase K by 2. At positive boundary inputs L in {0,1,2}, the four exact
productions in the statement below give a total faithful boundary map.
Its direct equal-unit transitions have inputs exactly 1,3,6,9,18.
For any word f of counts (a,b), define D_f by f(x)+3=(3^a(x+3)+D_f)/2^b.
A same-unit return of unit w requires w|D_f; D_f=0 exactly for pure ou packet words.
For raw rows g,h and any intervening packet length t>=0,
D_(g(ou)^t h)=3^(a_h+2t)D_g+D_h2^(b_g+3t).
No global return existence or termination of boundary iteration is asserted.

For N=w3^K the raw boundary rows give y+3=3(N+1)/4 for L=0,N=3 mod4; (N+7)/4 for L=0,N=1 mod4; 3N-1 for L=1; and 3(N+1)/2 for L=2. Factor y+3=w'2^ell3^k and append (ou)^floor(ell/3), yielding (w',ell mod3,k+2floor(ell/3)).

The [[research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/_index|exact-cofactor argument]] explains how this result enters original-preserving capture and which outer links remain open.

## Standing and verification

Author-recorded proof, tier 0; no independent or formal verification is claimed.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L5840_rough_unit_boundary_grammar/evidence/main.py
```

## Roadmap

The local assertion is proved. Universal selection and outer termination remain open.
