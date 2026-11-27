---
name: theory/g1_tower/L3520_prescribed_image_root_division
title: Prescribed image isometry and paid root division
desc: The odd linear coefficient makes each prescribed image an isometry; division by a retained integer root loses all evaluated contact.
tags: []
sources: []
id: L3520
statement: |
  Let p>=3 be odd, L>=0, J>=1, B odd, and E in Z[z]. Put V=p^L z-B+2^J E. Then v2(V(x)-V(y))=v2(x-y) for distinct x,y in Z_2. If an integer a is a root, V=(z-a)Q with Q in Z[z] and Q=1 modulo 2, so Q has dyadic order zero at every 2-adic integer. If P in Z[x,z], deg_x P<=L, deg_z P<=D, satisfies p^L P(2/p,z)=V and |a|<=b with b>=1, then Qlit=(P(x,z)-P(x,a))/(z-a) is integral, has image p^L Qlit(2/p,z)=Q, and W_(L,b)(Qlit)<=D*W_(L,b)(P)/b. The specialization remainder P(x,a) is divisible by px-2 in Z[x]. This height bound does not preserve the original contact.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T16:40:00Z
updated: 2026-10-27T17:01:19Z
---

# Prescribed image isometry and paid root division

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3520_prescribed_image_root_division/_proof|_proof]]: The odd linear coefficient makes each prescribed image an isometry; division by a retained integer root loses all evaluated contact.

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
