---
name: theory/g1_tower/L3523_quadratic_prescribed_precision_bound
title: Quadratic control for prescribed precision
desc: A bounded-digit noninteger value forces a quadratic height price for every prescribed image, independently of polynomial degree.
tags: []
sources: []
id: L3523
statement: |
  Let eta be the unique odd 2-adic root of m(z)=z^2+z-4. It is not rational and has an expansion eta=sum_(i>=0) c_i(2/3)^i with c_0=1 and c_i in {0,1}, hence critical coefficient growth. For every integer polynomial V with V=z+1 modulo 2 and V(eta)=0 modulo 2^nu, one has W_3(V)^2>=2^nu, where W_3(V)=sum |V_i|3^i. Consequently no sequence of these images can have both W_3(V)<=3^L 2^o(L) and liminf nu/L>2 log2(3). This holds in every degree. No H1 run-gap realization is asserted for the bounded-digit series.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T16:40:00Z
updated: 2026-10-27T17:01:19Z
---

# Quadratic control for prescribed precision

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3523_quadratic_prescribed_precision_bound/_proof|_proof]]: A bounded-digit noninteger value forces a quadratic height price for every prescribed image, independently of polynomial degree.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent review or Lean verification is claimed.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/paid_linear_images|whole-target construction]] explains the remaining H1 root-separation obligation. The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/evidence/_index|portable evidence]] checks finite witnesses and controls, not an infinite parameter census.

## How to verify

Read the proof and its stated hypotheses. From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/evidence/main.py
```

## Roadmap

The stated result has no remaining proof gap at author-recorded standing. H1-specific integer-root escape remains open and is not part of this claim.
