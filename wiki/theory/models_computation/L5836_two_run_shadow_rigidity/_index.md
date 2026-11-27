---
name: theory/models_computation/L5836_two_run_shadow_rigidity
desc: "The full two-run ray has no strictly paying cycle head."
tags: []
sources: []
id: L5836
statement: |
  In the coordinate v=-(z+1), with inverse maps V(v)=2v/3, U(v)=(4v+1)/3
  and P(v)=4v+1, with V allowed at v=0 mod3 and U at v=2 mod3
  (dyadic denominators are inverted modulo 3), let
  v=3^k(3^(t+1)-2^(t+1))/2^(t+k+3), t,k>=0.
  No guarded inverse word takes v to 0. The least charge of a guarded word
  taking v to 2 is 4-t-k, where V has charge -1, U charge 1 and P charge 4.
  The word V^k U V^t P V attains equality. Thus the forward shadow ray
  op o^t u o^k admits no strictly cheaper cycle head, for arbitrary t,k;
  this assertion does not exclude inverse words using the actual ternary unit beyond its reserve.
status: proved
tier: 0
depends_on: [L5835]
created: 2026-10-27T19:45:13Z
updated: 2026-10-27T19:45:13Z
---

# theory/models_computation/L5836_two_run_shadow_rigidity

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5836_two_run_shadow_rigidity/_proof|_proof]]: The full two-run ray has no strictly paying cycle head; exact argument and limitations.

[[theory/models_computation/L5836_two_run_shadow_rigidity/evidence/_index|evidence/]]: Exact finite checks with explicit scope and optimization-safe failures.

***

Conventions: S has literal branches o(x)=(3x+1)/2 on odd x,
u(x)=3x/4 on x=0 mod4, and p(x)=(x-2)/4 on x=2 mod4.
Words act left to right. Its inverses are P(y)=4y+2, U(y)=4y/3
on 3|y, and V(y)=(2y-1)/3 on y=2 mod3. Every claimed capture
uses a nonnegative integer endpoint below one unchanged positive original.
Formal shadows certify only the guards explicitly transferred from them.

## Statement and scope

In the coordinate v=-(z+1), with inverse maps V(v)=2v/3, U(v)=(4v+1)/3
and P(v)=4v+1 and their exact ternary divisibility guards, let
v=3^k(3^(t+1)-2^(t+1))/2^(t+k+3), t,k>=0.
No guarded inverse word takes v to 0. The least charge of a guarded word
taking v to 2 is 4-t-k, where V has charge -1, U charge 1 and P charge 4.
The word V^k U V^t P V attains equality. Thus the forward shadow ray
op o^t u o^k admits no strictly cheaper cycle head, for arbitrary t,k;
this assertion does not exclude inverse words using the actual ternary unit beyond its reserve.

The [[research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/_index|exact-cofactor argument]] explains how this result enters original-preserving capture and which outer links remain open.

The arbitrary-second-run consequence uses [[theory/models_computation/L5835_nested_cofactor_precision/_index|L5835 to realize arbitrarily long second runs at a fixed first valuation]].

## Standing and verification

Author-recorded proof, tier 0; no independent or formal verification is claimed.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L5836_two_run_shadow_rigidity/evidence/main.py
```

## Roadmap

The local assertion is proved. Universal selection and outer termination remain open.
