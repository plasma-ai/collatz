---
name: theory/g1_tower/L3519_integer_target_coset_minimum
title: Exact target-coset minimum at an integer
desc: A linear representative attains the weighted evaluation lower bound, including the odd congruence.
tags: []
sources: []
id: L3519
statement: |
  Let a be a nonzero integer, M=|a|, h>=1 odd, n,D>=1, N an integer, and g=gcd(h,1-a). Assume g divides N, 2|N|<2^n and |N|>=M(h/g-1). Among E in Z[z] of degree at most D satisfying E(a)=-N modulo 2^n and E(1)=0 modulo h, the minimum of W_M(E)=sum |E_k|M^k is exactly |N|. A polynomial of degree at most one attains it. At any fixed b>=M the same construction has norm at most |N|+(h/g-1)(b-M).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T16:40:00Z
updated: 2026-10-27T17:01:19Z
---

# Exact target-coset minimum at an integer

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3519_integer_target_coset_minimum/_proof|_proof]]: A linear representative attains the weighted evaluation lower bound, including the odd congruence.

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
