---
name: theory/models_computation/relational_induction/L8240_compound_refill_anchor_barrier
title: "A compound-refill residual excludes every nonpositive head anchor"
desc: "A compound-refill residual excludes every nonpositive head anchor."
id: L8240
statement: >-
  Let T be the shortcut 3x+1 map, V=OOOOEOOOEEE, B=EO V^5, r>=15, K=7r+1, w positive odd with 2^(11r+3)w=47 mod 9, n=(2^(11r+3)w-47)/3 and z=3^K w-17. Put A=3^36, D=2^57, C=70*3^35-17D, d0=A-D, M=d0*z+C. The word P_q=B^q EOE, q>=1, is native exactly when v2(M)=57q+2; every prefix from z stays above n. For r>=76, any incoming native word from a positive head h=C_h*w-a_h to T_(P_q)(z), with its coefficients derived in the original w and a_h<=0, has h>n, at arbitrary clocks and ternary crossing depth. This does not exclude positive head anchors.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:58:31Z
updated: 2026-10-27T22:06:56Z
---

# A compound-refill residual excludes every nonpositive head anchor

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8240_compound_refill_anchor_barrier/_proof|_proof]]: Author proof of L8240, including its exact arithmetic scope.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
verification or formalization is claimed.



**Scope.** Let T be the shortcut 3x+1 map, V=OOOOEOOOEEE, B=EO V^5, r>=15, K=7r+1, w positive odd with 2^(11r+3)w=47 mod 9, n=(2^(11r+3)w-47)/3 and z=3^K w-17. Put A=3^36, D=2^57, C=70*3^35-17D, d0=A-D, M=d0*z+C. The word P_q=B^q EOE, q>=1, is native exactly when v2(M)=57q+2; every prefix from z stays above n. For r>=76, any incoming native word from a positive head h=C_h*w-a_h to T_(P_q)(z), with its coefficients derived in the original w and a_h<=0, has h>n, at arbitrary clocks and ternary crossing depth. This does not exclude positive head anchors.

**Consumer.** [[research/models_computation/relational_induction/refill_calculus/_index|The refill calculus]] uses this result
at its displayed scope. Complete positive coverage and a decreasing trace
for relational induction remain open.

## Evidence

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/relational_induction/refill_calculus/evidence/main.py
```

[[research/models_computation/relational_induction/refill_calculus/evidence/_index|The exact evidence specification]] distinguishes
finite certificates, algorithm oracles and calibrations of universal prose
proofs. Its default run includes every declared computational obligation.

## Roadmap

The displayed proposition is complete at author standing. The linked
research identifies the additional coverage and trace obligations; none is
asserted here.
