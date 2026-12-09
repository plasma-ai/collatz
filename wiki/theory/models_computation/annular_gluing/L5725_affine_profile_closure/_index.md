---
name: theory/models_computation/annular_gluing/L5725_affine_profile_closure
title: "No affine local closure for exact integer run profiles"
desc: "An affine height and valuation-budget majorant, even with the current run length and any bounded phase correction, cannot close every literal run block with budget slope below nine."
tags: []
sources: []
id: L5725
statement: "For positive odd x set h(x)=v2(x+1)-1, H(x)=floor(log2(x^16)), u=(x+1)/2^(h+1), v=v2(3^(h+1)u-1), q=(3^(h+1)u-1)/2^v, a=h+1+v and g=9(h+1)-10v. No function S(x,B)=alpha log2(x)+beta B+gamma h(x)+f(x,B), with alpha>=0, beta<9, fixed real gamma and bounded f, satisfies S(x,B)>=g+S(q,B-a) at every integer B>=a for which B<=H(x) and B-a<=H(q)."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T13:01:28Z
updated: 2026-12-09T08:08:24Z
---

# No affine local closure for exact integer run profiles

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5725_affine_profile_closure/_proof|_proof]]: An affine height and valuation-budget majorant, even with the current run length and any bounded phase correction, cannot close every literal run block with budget slope below nine.

[[theory/models_computation/annular_gluing/L5725_affine_profile_closure/evidence/_index|evidence/]]: Deterministic exact replay of the declared finite inputs, without a uniform-coverage or independent-verification claim.

***

The [proof](_proof.md) gives the exact finite run-profile recurrence and
then two integer families defeating this particular local closure.
It also records a valid splice of a known endpoint profile into the
original windows.

**Standing.** Author-recorded proof, tier 0. The obstruction applies to
the displayed global affine majorant. It does not rule out nonlinear
profiles, adaptive lookahead, relations between unequal times, or the
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/critical|critical inverse source construction]].
The finite profile evaluator itself remains valid.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5725_affine_profile_closure/evidence/main.py
```

The [evidence specification](evidence/_index.md) distinguishes finite checks from the general argument.

## Roadmap

The stated obstruction to global affine height-and-valuation majorants with slope below nine is closed at author standing (tier 0; no independent review or Lean formalization). Developing nonlinear profiles, adaptive lookahead, or the [[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/critical|critical inverse source construction]] remains open.
