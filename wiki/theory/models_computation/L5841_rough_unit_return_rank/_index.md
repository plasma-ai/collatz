---
name: theory/models_computation/L5841_rough_unit_return_rank
desc: "Open first-return descent after four finite exceptions."
tags: []
sources: []
id: L5841
statement: |
  For every positive boundary state x=w2^L3^K-3 with gcd(w,6)=1,
  L in {0,1,2}, K>=0 and x not in {3,7,15,51}, there is a least positive
  S time at which the rough unit w' of the current value plus 3 satisfies w'<=w.
  If w'=w at that time, its weight W'=2L'+3K' is strictly smaller than 2L+3K.
  Both the existence and the weight inequality are open.
status: open
depends_on: []
created: 2026-10-27T19:45:13Z
updated: 2026-10-27T19:45:13Z
---

# theory/models_computation/L5841_rough_unit_return_rank

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5841_rough_unit_return_rank/evidence/_index|evidence/]]: Exact finite checks with explicit scope and optimization-safe failures.

***

Conventions: S has literal branches o(x)=(3x+1)/2 on odd x,
u(x)=3x/4 on x=0 mod4, and p(x)=(x-2)/4 on x=2 mod4.
Words act left to right. Its inverses are P(y)=4y+2, U(y)=4y/3
on 3|y, and V(y)=(2y-1)/3 on y=2 mod3. Every claimed capture
uses a nonnegative integer endpoint below one unchanged positive original.
Formal shadows certify only the guards explicitly transferred from them.

## Statement and scope

For every positive boundary state x=w2^L3^K-3 with gcd(w,6)=1,
L in {0,1,2}, K>=0 and x not in {3,7,15,51}, there is a least positive
S time at which the rough unit w' of the current value plus 3 satisfies w'<=w.
If w'=w at that time, its weight W'=2L'+3K' is strictly smaller than 2L+3K.
Both the existence and the weight inequality are open.

The [[research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/_index|exact-cofactor argument]] explains how this result enters original-preserving capture and which outer links remain open.

## Standing and verification

Open. The executable evidence checks only the stated finite domains and the four explicit counterexamples to the version without exceptions.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L5841_rough_unit_return_rank/evidence/main.py
```

## Roadmap

Prove return existence and the return inequality separately, or give an additional counterexample. No strictly weaker keystone status is asserted.
