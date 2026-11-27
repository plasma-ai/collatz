---
name: theory/models_computation/L5838_finite_equal_potential_siblings
desc: "A finite exact decision for equal-potential smooth siblings."
tags: []
sources: []
id: L5838
statement: |
  Suppose Y>=0 reaches 0 under S with terminal o/u count a and binary
  count b, and put Pi(Y)=b-2a and Y+3=2^tau 3^s w, gcd(w,6)=1.
  For c in {1,3}, the existence of a nonnegative integer y reaching 0 such that
  y+c=2^lambda 3^mu(Y+3), mu>=-s and
  Pi(y)=Pi(Y)+lambda+2mu, with 2lambda+3mu<0 when c=3,
  is decidable by a finite integer-bounded search with no convergence
  assumption about its candidates. The decision is negative at Y=41,137,169,708585.
  This does not exclude same-smooth-class capture: S^78(708585)=69=S^2(61),
  and 61<393213=12*8^5-3 has potential defect 29 relative to 708585.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T19:45:13Z
updated: 2026-10-27T19:45:13Z
---

# theory/models_computation/L5838_finite_equal_potential_siblings

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5838_finite_equal_potential_siblings/_proof|_proof]]: A finite exact decision for equal-potential smooth siblings; exact argument and limitations.

[[theory/models_computation/L5838_finite_equal_potential_siblings/evidence/_index|evidence/]]: Exact finite checks with explicit scope and optimization-safe failures.

***

Conventions: S has literal branches o(x)=(3x+1)/2 on odd x,
u(x)=3x/4 on x=0 mod4, and p(x)=(x-2)/4 on x=2 mod4.
Words act left to right. Its inverses are P(y)=4y+2, U(y)=4y/3
on 3|y, and V(y)=(2y-1)/3 on y=2 mod3. Every claimed capture
uses a nonnegative integer endpoint below one unchanged positive original.
Formal shadows certify only the guards explicitly transferred from them.

## Statement and scope

Suppose Y>=0 reaches 0 under S with terminal o/u count a and binary
count b, and put Pi(Y)=b-2a and Y+3=2^tau 3^s w, gcd(w,6)=1.
For c in {1,3}, the existence of a nonnegative integer y reaching 0 such that
y+c=2^lambda 3^mu(Y+3), mu>=-s and
Pi(y)=Pi(Y)+lambda+2mu, with 2lambda+3mu<0 when c=3,
is decidable by a finite integer-bounded search with no convergence
assumption about its candidates. The decision is negative at Y=41,137,169,708585.
This does not exclude same-smooth-class capture: S^78(708585)=69=S^2(61),
and 61<393213=12*8^5-3 has potential defect 29 relative to 708585.

The [[research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/_index|exact-cofactor argument]] explains how this result enters original-preserving capture and which outer links remain open.

## Standing and verification

Author-recorded proof, tier 0; no independent or formal verification is claimed.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L5838_finite_equal_potential_siblings/evidence/main.py
```

## Roadmap

The local assertion is proved. Universal selection and outer termination remain open.
